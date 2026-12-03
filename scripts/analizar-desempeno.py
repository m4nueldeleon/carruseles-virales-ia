#!/usr/bin/env python3
"""Mide TODOS los carruseles publicados de una cuenta y dice qué arquetipo funciona (fase 8 del PROTOCOLO-VIRAL).

Lee de la Graph API de Instagram cada carrusel e imagen del feed con sus insights (alcance, guardados, compartidos,
likes, comentarios, vistas, seguidores), calcula tasas sobre alcance, los cruza con las carpetas de la carpeta de
trabajo (por el caption) para tomar el `arquetipo` de su `metadata.json`, y escribe:

  <salida>/desempeno.json     una fila por pieza (con tasas, arquetipo y carpeta)
  <salida>/INFORME.md         medianas por arquetipo, últimos 30 días contra la línea base, 10 mejores y 10 peores,
                              y las alertas del PROTOCOLO-VIRAL §11 (arquetipo bajo el piso, mezcla fuera de cuota)

y, con --historico, actualiza `historico.json` de la carpeta de trabajo (una entrada por permalink).

Token: variable META_IG_TOKEN o el archivo que diga --env (por omisión ~/.meta-ig-cli/.env). Cuenta: --ig-id, o
--cuenta USUARIO con el caché de cuentas de --cuentas (por omisión ~/.meta-ig-cli/cuentas.json). El token nunca se
imprime ni se escribe.

Uso:
  python3 analizar-desempeno.py --cuenta manueldeleonmjr --carpeta ~/…/Carruseles --salida ~/…/Carruseles/_analisis/AAAA-MM-DD
  python3 analizar-desempeno.py … --desde 2026-05-01 --historico   (sin --desde: los últimos 400 días)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import statistics as st
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

GRAPH = f"https://graph.facebook.com/{os.environ.get('META_GRAPH_VERSION', 'v26.0')}"
METRICAS = "reach,saved,shares,likes,comments,total_interactions,views,follows,profile_visits"
METRICAS_MIN = "reach,saved,shares,likes,comments,total_interactions,views"

# Arquetipos del PROTOCOLO-VIRAL §2. La clasificación buena es la de metadata.json («arquetipo») o la de
# historico.json; estas reglas solo adivinan para piezas sin ficha y se marcan «auto». Se miran en el orden de
# desempate del §2 (A, C, H, B, D, E, F, G): F y G solo si nada más casó.
REGLAS_AUTO = [
    ("A", r"(\b\d+\s+(?:\w+\s+){0,2}(p[aá]ginas|herramientas|apps|skills|prompts|agentes|pasos|trucos|recursos|"
          r"habilidades)\b|\bgratis\b|\bconecta\b|\bpaso a paso\b|\bcon claude\b|\bprompts?\b|\bskills?\b|"
          r"\bc[oó]mo usar\b)"),
    ("C", r"\b(generaciones|tipos de|niveles|pir[aá]mide|etapas|cu[aá]l eres)\b"),
    ("H", r"\b(puse a|prob[eé]|mi prueba|compar[eé]|comparamos)\b"),
    ("B", r"(\bmillones?\b|\bmil millones\b|\bd[oó]lares\b|\bdespid|\bwall street\b|\bbolsa\b|\bcompr[oó]\b|"
          r"\blanz[oó]\b)"),
    ("F", r"(sin comprobar|nadie ha comprobado|no hay registro|\bcircula\b|\b[áa]rtico\b|coca-cola|pepsi|mcdonald|\buber\b)"),
    ("G", r"\b(gracias|honor|sold out|mariana y yo|golf|nominaci[oó]n|cumplea\w*|aniversario)\b"),
]
CUOTA_SEMANAL = {"A": 4, "B": 1, "C": 1}  # §3: de 7 piezas, 4 A + 1 B + 1 C + 1 libre (D o H). F y G: 0.
PISO_GUARDADOS = 1.0     # §1: por debajo, la pieza no cumplió
META_GUARDADOS = 2.0
META_COMPARTIDOS = 0.6


def leer_env(ruta: Path) -> dict:
    datos = {}
    if ruta.exists():
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            if "=" in linea and not linea.lstrip().startswith("#"):
                k, v = linea.split("=", 1)
                datos[k.strip()] = v.strip().strip('"').strip("'")
    return datos


class Graph:
    def __init__(self, token: str):
        self._token = token

    def get(self, ruta: str, params: dict, intentos: int = 4) -> dict:
        """GET con el token en la cabecera. Reintenta red caída, 429, 5xx y los límites de llamadas de Meta (códigos
        4, 17, 613) con espera creciente; un 400 de verdad (métrica no disponible) sale a la primera."""
        url = f"{GRAPH}/{ruta}?{urllib.parse.urlencode(params)}"
        peticion = urllib.request.Request(url, headers={"Authorization": f"Bearer {self._token}"})
        for intento in range(intentos):
            try:
                with urllib.request.urlopen(peticion, timeout=120) as r:
                    return json.loads(r.read().decode())
            except urllib.error.HTTPError as e:
                cuerpo = e.read().decode(errors="replace")[:300]
                compacto = cuerpo.replace(" ", "")
                pasajero = e.code == 429 or e.code >= 500 or any(f'"code":{c},' in compacto for c in (4, 17, 613))
                if not pasajero or intento == intentos - 1:
                    raise RuntimeError(f"Meta {e.code} en {ruta}: {cuerpo}") from None
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                if intento == intentos - 1:
                    raise RuntimeError(f"Sin red con Meta en {ruta}: {e}") from None
            time.sleep(15 * (intento + 1))
        raise RuntimeError(f"Meta no respondió en {ruta}")

def resolver_cuenta(args) -> str:
    if args.ig_id:
        return args.ig_id
    cuentas = json.loads(Path(args.cuentas).expanduser().read_text(encoding="utf-8"))
    for c in cuentas:
        if c.get("usuario") == args.cuenta:
            return c["ig_id"]
    sys.exit(f"✗ No encontré @{args.cuenta} en {args.cuentas}; pasa --ig-id.")


def bajar_medios(g: Graph, ig_id: str, desde: str | None, tope: int) -> list[dict]:
    campos = "id,timestamp,media_type,caption,permalink,like_count,comments_count,children{media_type}"
    r, medios = g.get(f"{ig_id}/media", {"fields": campos, "limit": 100}), []
    while True:
        lote = r.get("data", [])
        if not lote:
            break
        medios += lote
        viejo = lote and desde and lote[-1]["timestamp"][:10] < desde
        siguiente = r.get("paging", {}).get("cursors", {}).get("after")
        if viejo or not siguiente or not r.get("paging", {}).get("next") or len(medios) >= tope:
            break
        r = g.get(f"{ig_id}/media", {"fields": campos, "limit": 100, "after": siguiente})
    return [m for m in medios if m["media_type"] in ("CAROUSEL_ALBUM", "IMAGE")
            and (not desde or m["timestamp"][:10] >= desde)]


def insights(g: Graph, media_id: str, errores: list) -> dict:
    """Las métricas completas; si Meta rechaza alguna (piezas viejas), las básicas. Lo que falla se cuenta."""
    ultimo = None
    for metricas in (METRICAS, METRICAS_MIN):
        try:
            datos = g.get(f"{media_id}/insights", {"metric": metricas})["data"]
            return {d["name"]: d["values"][0]["value"] for d in datos}
        except RuntimeError as e:
            ultimo = e
    errores.append(f"{media_id}: {str(ultimo)[:120]}")
    return {}

def clave(texto: str | None) -> str:
    # 60 caracteres: con 30 chocaban las series (parte 1 / parte 2) y las variantes (f5 / f5b) del mismo caption
    return re.sub(r"\W+", " ", (texto or "").lower()).strip()[:60]


def indice_carpetas(carpeta: Path | None) -> dict:
    """caption → (carpeta, metadata) de cada carrusel local, para tomar el arquetipo de su ficha."""
    indice = {}
    if not carpeta:
        return indice
    for cap in sorted(carpeta.glob("20*/caption*.txt")):
        texto = cap.read_text(encoding="utf-8").split("\n---")[0]
        meta = cap.parent / "metadata.json"
        datos = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
        indice.setdefault(clave(texto), (cap.parent.name, datos))
    return indice


def arquetipo_auto(caption: str) -> str:
    texto = (caption or "").lower()
    for arq, patron in REGLAS_AUTO:
        if re.search(patron, texto):
            return arq
    return "E"


def arquetipos_historico(carpeta: Path | None) -> dict:
    """permalink → arquetipo ya decidido en historico.json (clasificación a mano o de una corrida anterior)."""
    ruta = carpeta / "historico.json" if carpeta else None
    if not ruta or not ruta.exists():
        return {}
    return {h["permalink"]: h["arquetipo"] for h in json.loads(ruta.read_text(encoding="utf-8"))
            if h.get("permalink") and h.get("arquetipo") and h.get("arquetipo_origen", "ficha") != "auto"}


def fila(m: dict, ins: dict, indice: dict, previos: dict, min_alcance: int) -> dict | None:
    alcance = ins.get("reach") or 0
    if alcance < min_alcance:  # las piezas viejas devuelven alcances de 20 y tasas de 2,000 %: no se comparan
        return None
    carpeta, meta = indice.get(clave(m.get("caption")), (None, {}))
    arq_ficha, arq_previo = meta.get("arquetipo"), previos.get(m["permalink"])
    arq = arq_ficha or arq_previo
    tasa = lambda v: round(100 * (v or 0) / alcance, 2)
    return {
        "id": m["id"], "fecha": m["timestamp"][:10], "tipo": m["media_type"], "permalink": m["permalink"],
        "laminas": len((m.get("children") or {}).get("data", [])) or 1,
        "gancho": (m.get("caption") or "").split("\n")[0][:140], "carpeta": carpeta,
        "arquetipo": arq or arquetipo_auto(m.get("caption")),
        "arquetipo_origen": "ficha" if arq_ficha else "historico" if arq_previo else "auto",
        "reach": alcance, "saves": ins.get("saved", 0), "shares": ins.get("shares", 0), "likes": ins.get("likes", 0),
        "comments": ins.get("comments", 0), "views": ins.get("views"), "follows": ins.get("follows"),
        "save_rate": tasa(ins.get("saved")), "share_rate": tasa(ins.get("shares")), "like_rate": tasa(ins.get("likes")),
        "follows_1k": round(1000 * (ins.get("follows") or 0) / alcance, 2),
    }


def mediana(filas: list[dict], campo: str) -> float:
    valores = [f[campo] for f in filas if f.get(campo) is not None]
    return round(st.median(valores), 2) if valores else 0.0


def celda(texto: str) -> str:
    return texto.replace("|", "/").replace("\n", " ")


def resumen(filas: list[dict]) -> str:
    return (f"{len(filas)} | {mediana(filas, 'reach'):,.0f} | {mediana(filas, 'save_rate')} % | "
            f"{mediana(filas, 'share_rate')} % | {mediana(filas, 'follows_1k')}")


def informe(filas: list[dict], hoy: datetime) -> str:
    carr = [f for f in filas if f["tipo"] == "CAROUSEL_ALBUM"]
    corte = (hoy - timedelta(days=30)).date().isoformat()
    recientes, base = [f for f in carr if f["fecha"] >= corte], [f for f in carr if f["fecha"] < corte]
    puntaje = lambda f: f["save_rate"] + 2 * f["share_rate"] + f["follows_1k"] / 2
    lineas = [f"# Desempeño de carruseles · {hoy.date().isoformat()}", "",
              "Tasas sobre alcance. Arquetipos del PROTOCOLO-VIRAL §2 («auto» = adivinado por el caption).", "",
              "| Grupo | Piezas | Alcance | Guardados | Compartidos | Seguidores/1k |", "|---|---|---|---|---|---|",
              f"| Todos | {resumen(carr)} |", f"| Últimos 30 días | {resumen(recientes)} |",
              f"| Antes (línea base) | {resumen(base)} |", "", "## Por arquetipo", "",
              "| Arquetipo | Piezas | Alcance | Guardados | Compartidos | Seguidores/1k |", "|---|---|---|---|---|---|"]
    for arq in sorted({f["arquetipo"] for f in carr}):
        lineas.append(f"| {arq} | {resumen([f for f in carr if f['arquetipo'] == arq])} |")
    alertas, maduro = [], (hoy - timedelta(days=3)).date().isoformat()  # < 72 h: los insights todavía crecen
    for arq in sorted({f["arquetipo"] for f in recientes}):
        grupo = [f for f in recientes if f["arquetipo"] == arq and f["fecha"] <= maduro]
        if len(grupo) >= 3 and mediana(grupo, "save_rate") < PISO_GUARDADOS / 2:
            alertas.append(f"- Arquetipo {arq}: {len(grupo)} piezas en 30 días con mediana de "
                           f"{mediana(grupo, 'save_rate')} % de guardados. §11: suspenderlo 30 días.")
    semanas = 30 / 7
    for arq, cuota in CUOTA_SEMANAL.items():
        real = sum(f["arquetipo"] == arq for f in recientes) / semanas
        if real < cuota * 0.75:
            alertas.append(f"- Arquetipo {arq}: {real:.1f} por semana en los últimos 30 días; la cuota es {cuota}.")
    prohibidos = [f for f in recientes if f["arquetipo"] in ("F", "G")]
    if prohibidos:
        alertas.append(f"- {len(prohibidos)} piezas F o G en el feed en 30 días (cuota 0): "
                       + "; ".join(celda(f["gancho"][:50]) for f in prohibidos[:5]))
    lineas += ["", "## Alertas", ""] + (alertas or ["- Ninguna."])
    for titulo, orden in (("10 mejores", True), ("10 peores", False)):
        lineas += ["", f"## {titulo} (guardados + 2 × compartidos + seguidores/1k ÷ 2)", "",
                   "| Fecha | Arq. | Láminas | Alcance | Guard. | Comp. | Seg./1k | Gancho |", "|---|---|---|---|---|---|---|---|"]
        for f in sorted(carr, key=puntaje, reverse=orden)[:10]:
            lineas.append(f"| {f['fecha']} | {f['arquetipo']} | {f['laminas']} | {f['reach']:,} | {f['save_rate']} % | "
                          f"{f['share_rate']} % | {f['follows_1k']} | [{celda(f['gancho'][:60])}]({f['permalink']}) |")
    return "\n".join(lineas) + "\n"


def actualizar_historico(carpeta: Path, filas: list[dict], hoy: str) -> int:
    """Una entrada por permalink. Las métricas se ponen al día; slug, gancho, fecha y una clasificación hecha a mano
    se conservan; un dato que Meta no devolvió (None) no borra el que ya había. Escritura atómica."""
    ruta = carpeta / "historico.json"
    historico = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else []
    por_link = {h.get("permalink"): i for i, h in enumerate(historico) if h.get("permalink")}
    cambios = 0
    for f in filas:
        if f["tipo"] != "CAROUSEL_ALBUM":
            continue
        previa = historico[por_link[f["permalink"]]] if f["permalink"] in por_link else {}
        metricas = {k: f[k] for k in ("reach", "saves", "shares", "comments", "follows", "save_rate", "share_rate")
                    if f[k] is not None}
        entrada = {"slug": f["carpeta"] or f"{f['fecha']}-{f['id']}", "fecha": f["fecha"], "hook": f["gancho"],
                   "permalink": f["permalink"], **previa, **metricas, "medido_en": hoy}
        if f["arquetipo_origen"] == "ficha" or not previa.get("arquetipo"):
            entrada.update(arquetipo=f["arquetipo"], arquetipo_origen=f["arquetipo_origen"])
        if f["permalink"] in por_link:
            historico[por_link[f["permalink"]]] = entrada
        else:
            historico.append(entrada)
            por_link[f["permalink"]] = len(historico) - 1
        cambios += 1
    temporal = ruta.with_suffix(".tmp")
    temporal.write_text(json.dumps(historico, ensure_ascii=False, indent=1), encoding="utf-8")
    temporal.replace(ruta)
    return cambios


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--cuenta", help="usuario de Instagram en el caché de cuentas")
    p.add_argument("--ig-id", help="id de la cuenta de Instagram (sin caché)")
    p.add_argument("--cuentas", default="~/.meta-ig-cli/cuentas.json")
    p.add_argument("--env", default="~/.meta-ig-cli/.env", help="archivo con META_IG_TOKEN")
    p.add_argument("--carpeta", help="carpeta de trabajo con las carpetas de carrusel y historico.json")
    p.add_argument("--salida", required=True)
    p.add_argument("--desde", help="AAAA-MM-DD (por omisión, los últimos 400 días)")
    p.add_argument("--min-alcance", type=int, default=500, help="ignora piezas con menos alcance (insights viejos rotos)")
    p.add_argument("--tope", type=int, default=2000, help="máximo de publicaciones a recorrer")
    p.add_argument("--historico", action="store_true", help="actualiza historico.json de --carpeta")
    args = p.parse_args()
    if not (args.cuenta or args.ig_id):
        p.error("falta --cuenta o --ig-id")
    token = os.environ.get("META_IG_TOKEN") or leer_env(Path(args.env).expanduser()).get("META_IG_TOKEN")
    if not token:
        sys.exit(f"✗ Falta META_IG_TOKEN (variable de entorno o {args.env}).")
    args.desde = args.desde or (datetime.now() - timedelta(days=400)).date().isoformat()
    try:
        datetime.strptime(args.desde, "%Y-%m-%d")
    except ValueError:
        p.error(f"--desde «{args.desde}» no es AAAA-MM-DD")
    g, carpeta = Graph(token), Path(args.carpeta).expanduser() if args.carpeta else None
    medios = bajar_medios(g, resolver_cuenta(args), args.desde, args.tope)
    indice = indice_carpetas(carpeta)
    previos, errores = arquetipos_historico(carpeta), []
    filas = [f for f in (fila(m, insights(g, m["id"], errores), indice, previos, args.min_alcance) for m in medios) if f]
    salida = Path(args.salida).expanduser()
    salida.mkdir(parents=True, exist_ok=True)
    hoy = datetime.now(timezone.utc).astimezone()
    (salida / "desempeno.json").write_text(json.dumps(filas, ensure_ascii=False, indent=1), encoding="utf-8")
    (salida / "INFORME.md").write_text(informe(filas, hoy), encoding="utf-8")
    print(f"✓ {len(filas)} piezas medidas → {salida / 'INFORME.md'}")
    if errores:
        (salida / "errores.txt").write_text("\n".join(errores) + "\n", encoding="utf-8")
        print(f"⚠ {len(errores)} piezas sin insights (Meta las rechazó o no hubo red): {salida / 'errores.txt'}")
    if args.historico and carpeta:
        print(f"✓ historico.json: {actualizar_historico(carpeta, filas, hoy.date().isoformat())} entradas al día")


if __name__ == "__main__":
    main()
