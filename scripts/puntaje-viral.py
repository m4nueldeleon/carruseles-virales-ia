#!/usr/bin/env python3
"""Puntaje viral de una propuesta de carrusel (PROTOCOLO-VIRAL §5): vetos + 100 puntos, sin interpretación.

Entrada: un `ficha.json` con las respuestas sí/no del §5 (quien propone llena la ficha; el puntaje lo calcula este
script, nunca el modelo). Salida: el puntaje, el veredicto (producir ≥ 70 · corregir 55-69 · descartar < 55 o con
veto) y la lista de lo que falta, en texto o en JSON (--json). Con --escribir guarda el resultado en la ficha.

  python3 puntaje-viral.py <carpeta-del-carrusel>/ficha.json [--json] [--escribir]
  python3 puntaje-viral.py --plantilla      imprime una ficha vacía para llenar

Salida: código 0 si el veredicto es «producir», 1 si es «corregir», 2 si es «descartar» y 3 si la ficha está mal
(falta una clave, un valor no es true/false, arquetipo u objetivo inválidos, JSON roto). Una ficha mal llenada
nunca se califica: así un veto escrito como "sí" no pasa como si fuera falso.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ARQUETIPOS = {"A": 30, "C": 22, "H": 20, "B": 15, "D": 10, "E": 0, "F": 0, "G": 0}
# La pieza de alcance de la semana (§3, el lugar libre) se juzga por compartidos, no por guardados: ahí la historia
# real (D), la prueba propia (H) y el marco donde el lector se reconoce (C) valen lo mismo que un recurso, y la
# portada no necesita número ni herramienta (Antonelli: 105,729 cuentas y 2 % de compartidos sin ninguno de los dos).
ARQUETIPOS_ALCANCE = {"A": 30, "C": 30, "D": 30, "H": 30, "B": 20, "E": 0, "F": 0, "G": 0}
NO_EXIGIDOS_EN_ALCANCE = {"portada_numero", "portada_herramienta", "lamina_guardable"}

VETOS = {
    "veto_fuera_de_nicho": "No conecta con IA aplicada al negocio del lector en una frase",
    "veto_sin_comprobar": "La afirmación central no se puede verificar (o la pieza dice «sin comprobar»)",
    "veto_negativa_sin_salida": "Noticia o tema que asusta sin una acción concreta para el lector",
    "veto_persona_vetada": "Aparece una persona o cuenta de la lista de vetados de MI-MARCA.md",
    "veto_promesa_falsa": "La portada promete algo que las láminas no entregan",
}

PUNTOS = {  # campo: (puntos, qué falta si es falso). Suman 70; el arquetipo pone los otros 30.
    "angulo_propio": (5, "Sin ángulo: no dice en una frase a quién le pasó qué y qué cambia para el lector, "
                         "o es el mismo ángulo que ya publicaron todos del tema de moda"),
    "portada_numero": (3, "Portada sin número o cifra concreta (8 páginas, 3 pasos, 1,000 millones)"),
    "portada_herramienta": (4, "Portada sin nombrar la herramienta, marca o persona que el lector conoce"),
    "portada_corta": (4, "Gancho principal de más de 14 palabras o portada completa fuera de 8 a 25 palabras"),
    "portada_beneficio": (5, "Portada sin beneficio, pérdida o giro concretos para el lector"),
    "unidad_por_lamina": (15, "Alguna lámina interna no entrega una unidad usable (link, paso, prompt, herramienta, dato)"),
    "lamina_guardable": (5, "Falta la lámina guardable (lista, pasos o plantilla autocontenida)"),
    "fuentes_verificadas": (5, "Cifras o hechos sin dos fuentes anotadas"),
    "prueba_visual": (5, "Sin captura real, foto real o prueba propia que demuestre lo que se dice"),
    "destinatario_envio": (4, "Sin destinatario para compartir («mándaselo a tu socio que…»)"),
    "identidad": (4, "El lector no se reconoce ni puede etiquetar a nadie (pregunta, tipo, generación…)"),
    "indicador_avance": (3, "Sin indicador de avance en cada lámina («Paso 2», «3 de 8», «Desliza →»)"),
    "molde_constante": (3, "Las láminas internas no comparten molde"),
    "legible_270": (5, "La portada no se lee a 270 px (cuadrícula del perfil)"),
}
assert sum(p for p, _ in PUNTOS.values()) == 70


def plantilla() -> dict:
    return {"titulo": "", "arquetipo": "A|B|C|D|E|F|G|H", "objetivo": "guardar|alcance", **{v: False for v in VETOS},
            **{k: False for k in PUNTOS}, "notas": ""}


def validar(ficha: dict) -> None:
    if not isinstance(ficha, dict):
        raise ValueError("la ficha no es un objeto JSON")
    arq = ficha.get("arquetipo")
    if not (isinstance(arq, str) and arq.strip().upper() in ARQUETIPOS and len(arq.strip()) == 1):
        raise ValueError(f"arquetipo «{arq}»: debe ser una sola letra de A a H")
    if ficha.get("objetivo", "guardar") not in ("guardar", "alcance"):
        raise ValueError(f"objetivo «{ficha.get('objetivo')}»: debe ser guardar o alcance")
    malas = [k for k in (*VETOS, *PUNTOS) if not isinstance(ficha.get(k), bool)]
    if malas:
        raise ValueError("estas claves faltan o no son true/false: " + ", ".join(malas))


def calificar(ficha: dict) -> dict:
    validar(ficha)
    arq = ficha["arquetipo"].strip().upper()
    alcance = ficha.get("objetivo", "guardar") == "alcance"
    tabla = ARQUETIPOS_ALCANCE if alcance else ARQUETIPOS
    cumple = lambda campo: ficha.get(campo) is True or (alcance and campo in NO_EXIGIDOS_EN_ALCANCE)
    vetos = [texto for campo, texto in VETOS.items() if ficha.get(campo) is True]
    if arq in ("F", "G"):
        vetos.append(f"Arquetipo {arq}: no va al feed como carrusel (F curiosidad fuera de nicho, G personal → historias)")
    if arq == "E":
        vetos.append("Arquetipo E (opinión abstracta): no se produce como E; conviértelo en A con una herramienta, "
                     "un paso o una plantilla y vuelve a llenar la ficha")
    faltan = [texto for campo, (_, texto) in PUNTOS.items() if not cumple(campo)]
    puntaje = tabla[arq] + sum(p for campo, (p, _) in PUNTOS.items() if cumple(campo))
    veredicto = "descartar" if vetos or puntaje < 55 else "corregir" if puntaje < 70 else "producir"
    return {"puntaje": puntaje, "veredicto": veredicto, "vetos": vetos, "faltan": faltan, "arquetipo": arq,
            "objetivo": "alcance" if alcance else "guardar"}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("ficha", nargs="?")
    p.add_argument("--json", action="store_true")
    p.add_argument("--escribir", action="store_true", help="guarda «puntaje_viral» dentro de la ficha")
    p.add_argument("--plantilla", action="store_true")
    a = p.parse_args()
    if a.plantilla:
        print(json.dumps(plantilla(), ensure_ascii=False, indent=1))
        return
    if not a.ficha:
        p.error("falta la ficha")
    ruta = Path(a.ficha)
    try:
        ficha = json.loads(ruta.read_text(encoding="utf-8"))
        r = calificar(ficha)
    except (OSError, json.JSONDecodeError, ValueError) as e:
        print(f"✗ {ruta}: {e}", file=sys.stderr)
        sys.exit(3)
    if a.escribir:
        ruta.write_text(json.dumps({**ficha, "puntaje_viral": r}, ensure_ascii=False, indent=1), encoding="utf-8")
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(f"{r['veredicto'].upper()} · {r['puntaje']}/100 · arquetipo {r['arquetipo']}")
        for v in r["vetos"]:
            print(f"  ⛔ {v}")
        for f in r["faltan"]:
            print(f"  · {f}")
    sys.exit({"producir": 0, "corregir": 1, "descartar": 2}[r["veredicto"]])


if __name__ == "__main__":
    main()
