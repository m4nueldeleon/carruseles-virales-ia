// anthropic.mjs: cliente mínimo de la API Messages de Anthropic, compartido por escribir.mjs y
// leer-imagen.mjs. Contrato: llave (variable o ~/.anthropic-cli/.env) → llamada con timeout →
// extraer JSON → un reintento solo-JSON → nunca confiar en la salida (quien llama valida la forma).
// Los modelos nuevos (Opus 5, Fable 5) rechazan temperature/top_p/top_k: no se mandan, y si aun así la
// API contesta 400 por un parámetro obsoleto, se repite la llamada sin él y queda constancia en stderr.
// Sin dependencias: usa fetch de Node 18+.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { costeDeUso, lineaDeUso, sumarUso, USO_VACIO } from './costes.mjs';

// El endpoint es conmutable: ANTHROPIC_BASE_URL permite hablar con un gateway compatible con la API
// Messages (OpenRouter sirve uno idéntico: mismas cabeceras, mismo cuerpo, misma respuesta). Sirve de
// respaldo cuando la cuenta directa se queda sin saldo, sin tocar una línea del resto del código.
export const API = process.env.ANTHROPIC_BASE_URL || 'https://api.anthropic.com/v1/messages';
export const VERSION_API = '2023-06-01';
// ── ÚNICO punto de la skill donde se fija un ID de modelo (verificado el 28-nov-2026: familia 5.5). ──
// escribir.mjs, leer-imagen.mjs y worker/lib/config.mjs leen de aquí; al cambiar de familia se cambian estas dos
// líneas y nada más. Las tablas de precios (lib/costes.mjs y worker/lib/costos.mjs) casan por prefijo de familia,
// así que una versión menor hereda el precio de su familia: al subir de familia, confirma ahí los precios.
export const ID_MODELO_ESCRITOR = 'claude-opus-5-5';
export const ID_MODELO_AUXILIAR = 'claude-sonnet-5-5';
// El Opus vigente escribe el carrusel; ANTHROPIC_MODEL lo sobreescribe sin tocar código.
export const MODELO_POR_OMISION = process.env.ANTHROPIC_MODEL || ID_MODELO_ESCRITOR;
// El modelo de las tareas auxiliares: elegir un formato de una lista de ocho y leer una captura de
// referencia. Ninguna de las dos escribe el carrusel, así que no hace falta el modelo caro. Sonnet 5 cuesta
// 2.5 veces menos y en las pruebas acertó el formato y devolvió la ficha de visión COMPLETA, que con Opus 5
// salía truncada. Haiku es aún más barato pero falló al clasificar una noticia: no se pone por omisión.
export const MODELO_AUXILIAR_POR_OMISION = process.env.ANTHROPIC_MODELO_AUXILIAR || ID_MODELO_AUXILIAR;
export const TIMEOUT_MS = 180_000;
// Red de seguridad, no ahorro: se cobra lo generado, no lo reservado, así que bajar el techo no ahorra un
// centavo. Solo sirve para cortar una respuesta desbocada… y para eso tiene que ir acorde a lo que la
// configuración puede producir. Medido: con esfuerzo «low» la salida ronda 2,500 tokens y nunca pasó de
// 2,700; con «high» una llamada se comió los 8,000 ENTEROS razonando y devolvió cero texto. Un techo fijo
// sirve para un esfuerzo y estrangula al siguiente, así que el techo sale del esfuerzo.
export const TECHO_POR_ESFUERZO = Object.freeze({ low: 8000, medium: 12000, high: 20000, xhigh: 24000, max: 32000 });
export const MAX_TOKENS_POR_OMISION = Number(process.env.ANTHROPIC_MAX_TOKENS) || TECHO_POR_ESFUERZO.low;
export const techoPara = esfuerzo => Number(process.env.ANTHROPIC_MAX_TOKENS)
  || TECHO_POR_ESFUERZO[esfuerzo] || MAX_TOKENS_POR_OMISION;

const REINTENTABLE = new Set([408, 409, 429, 500, 502, 503, 504, 529]);
const esperar = ms => new Promise(r => setTimeout(r, ms));

// Parámetros de muestreo: los modelos anteriores los aceptan, los nuevos los rechazan con un 400.
export const PARAMETROS_MUESTREO = Object.freeze(['temperature', 'top_p', 'top_k']);
// Cuánto razona el modelo antes de escribir. Opus 5 ya no acepta el viejo thinking.type «enabled» con
// budget_tokens: los valores son «adaptive» o «disabled», y la profundidad se gradúa con output_config.effort
// (low, medium, high, xhigh, max). Sin mandar nada, el modelo razona con effort «high» sin que nadie lo pida:
// dos tercios de la salida —lo caro, $25 el millón— se van en pensamiento que nunca se ve.
export const PENSAMIENTOS = Object.freeze(['adaptive', 'disabled']);
export const ESFUERZOS = Object.freeze(['low', 'medium', 'high', 'xhigh', 'max']);
// Los que un gateway antiguo puede no conocer; se quitan y se repite la llamada, igual que el muestreo.
export const PARAMETROS_OPCIONALES = Object.freeze([...PARAMETROS_MUESTREO, 'thinking', 'output_config']);
// Familias que ya no admiten muestreo (la generación 5 entera: Opus 5, Sonnet 5 y Fable 5, con fecha o
// sufijo). El número va anclado: «opus-5», «opus-5-20260101» y «opus-5.1» sí; un futuro «opus-50» es otra
// familia y NO entra. Sonnet 5 entró en la lista al medirlo: rechazaba «temperature» con un 400 en cada
// llamada auxiliar y se perdía un viaje de ida y vuelta a la API para descubrirlo.
const SIN_MUESTREO = /(opus|sonnet|fable)-5(?!\d)/i;
const TEXTO_DE_RECHAZO = /deprecat|not supported|unsupported|no longer|not allowed|cannot be used|unexpected|must not|remove|extra input|not permitted|unrecogni[sz]ed|unknown (?:field|parameter)/i;

export const admiteMuestreo = modelo => !SIN_MUESTREO.test(String(modelo || ''));

// De «`temperature` is deprecated for this model.» saca «temperature»; null si el 400 fue por otra cosa.
export function parametroRechazado(mensaje) {
  const texto = String(mensaje || '');
  if (!TEXTO_DE_RECHAZO.test(texto)) return null;
  const citado = (texto.match(/[`'\"]([a-z_]{2,24})[`'\"]/i) || [])[1];
  if (citado && PARAMETROS_OPCIONALES.includes(citado)) return citado;
  return PARAMETROS_OPCIONALES.find(p => new RegExp(`\\b${p}\\b`).test(texto)) || null;
}

// Copia sin esa clave: nunca se muta el cuerpo que ya se mandó.
const sinClave = (objeto, clave) => Object.fromEntries(Object.entries(objeto).filter(([k]) => k !== clave));
// El aviso va siempre a stderr, lo lea o no quien llama (el worker lo recoge en su log).
const constancia = texto => { try { process.stderr.write(`${texto}\n`); } catch {} };
const maxTokensDe = cuerpo => (cuerpo && cuerpo.max_tokens) || '?';

// Las líneas comentadas del .env no cuentan (suele quedar ahí la llave vieja) y, como en la terminal,
// si hay varias asignaciones manda la última.
// Lee la última asignación con valor de una variable en un .env del usuario (las comentadas no cuentan).
function deArchivo(carpeta, variable) {
  const archivo = path.join(os.homedir(), carpeta, '.env');
  if (!fs.existsSync(archivo)) return null;
  const lineas = fs.readFileSync(archivo, 'utf8').split('\n').map(l => l.trim()).filter(l => l && !l.startsWith('#'));
  for (const linea of lineas.reverse()) {
    const m = linea.match(new RegExp(`^(?:export\\s+)?${variable}\\s*=\\s*["']?([^"'\\s]+)`));
    if (m) return m[1];
  }
  return null;
}

// La llave, por orden: la de Anthropic (variable o ~/.anthropic-cli/.env) y, si no hay, la de OpenRouter
// (variable o ~/.openrouter-cli/.env), que sirve el mismo endpoint. Quien use la de OpenRouter tiene que
// apuntar ANTHROPIC_BASE_URL a su gateway; el modelo se nombra con prefijo («anthropic/» + el ID).
export function leerLlave() {
  if (process.env.ANTHROPIC_API_KEY) return process.env.ANTHROPIC_API_KEY.trim();
  const anthropic = deArchivo('.anthropic-cli', 'ANTHROPIC_API_KEY');
  if (anthropic) return anthropic;
  if (process.env.OPENROUTER_API_KEY) return process.env.OPENROUTER_API_KEY.trim();
  return deArchivo('.openrouter-cli', 'OPENROUTER_API_KEY');
}

// Saca el primer objeto JSON de una respuesta que puede venir con ```json o con texto alrededor.
export function extraerJson(texto) {
  const limpio = String(texto ?? '').replace(/^```(?:json)?\s*/i, '').replace(/```\s*$/, '').trim();
  try { return JSON.parse(limpio); } catch {}
  const i = limpio.indexOf('{'), j = limpio.lastIndexOf('}');
  if (i >= 0 && j > i) { try { return JSON.parse(limpio.slice(i, j + 1)); } catch {} }
  return null;
}

// `muestreo` decide si se mandan temperature/top_p/top_k. Por omisión se deduce del modelo; se puede
// forzar (true/false) para probar el respaldo o para un modelo nuevo que la lista todavía no conoce.
export function crearCliente({ llave, modelo = MODELO_POR_OMISION, timeoutMs = TIMEOUT_MS, log = () => {}, muestreo = null, ttlCache = '5m', pensamiento = null, esfuerzo = null } = {}) {
  if (!llave) throw new Error('Falta ANTHROPIC_API_KEY (exporta la variable o guárdala en ~/.anthropic-cli/.env como ANTHROPIC_API_KEY=...).');
  const mandarMuestreo = muestreo === null ? admiteMuestreo(modelo) : Boolean(muestreo);
  const yaRechazados = new Set(); // lo que este modelo rechazó en esta corrida no se vuelve a mandar
  const techo = pensamiento === 'disabled' ? MAX_TOKENS_POR_OMISION : techoPara(esfuerzo);
  // Lo que lleva gastado esta corrida. Es lo único mutable del cliente y solo lo escribe `llamar`.
  let uso = USO_VACIO;

  async function llamarUnaVez(cuerpo, signal) {
    const r = await fetch(API, {
      method: 'POST', signal,
      headers: { 'x-api-key': llave, 'anthropic-version': VERSION_API, 'content-type': 'application/json' },
      body: JSON.stringify(cuerpo),
    });
    if (!r.ok) {
      const detalle = await r.text().catch(() => '');
      const e = new Error(`Anthropic ${r.status}: ${detalle.slice(0, 300)}`);
      e.status = r.status;
      throw e;
    }
    return r.json();
  }

  // El cuerpo de la petición: los parámetros de muestreo solo si este modelo los admite y no los ha rechazado.
  function armarCuerpo(mensajes, { system, maxTokens, temperature, topP, topK, pensamiento: p, esfuerzo: e }) {
    const base = { model: modelo, max_tokens: maxTokens, messages: mensajes };
    if (system) base.system = system;
    // El razonamiento se fija UNA vez y no se toca entre llamadas: cambiarlo invalida el caché de prompts.
    const comoPiensa = p === undefined ? pensamiento : p;
    const cuantoPiensa = e === undefined ? esfuerzo : e;
    if (comoPiensa && !yaRechazados.has('thinking')) base.thinking = { type: comoPiensa };
    if (cuantoPiensa && comoPiensa !== 'disabled' && !yaRechazados.has('output_config')) base.output_config = { effort: cuantoPiensa };
    if (!mandarMuestreo) return base;
    const opcionales = Object.entries({ temperature, top_p: topP, top_k: topK })
      .filter(([clave, valor]) => valor !== null && valor !== undefined && !yaRechazados.has(clave));
    return { ...base, ...Object.fromEntries(opcionales) };
  }

  // Devuelve { texto, usage, stop }. `system` puede ser texto o un arreglo de bloques (para cache_control).
  // Tres respaldos: quitar el parámetro que la API declare obsoleto, un reintento ante sobrecarga o red
  // caída, y el timeout que corta cada intento por separado.
  async function llamar(mensajes, { system, maxTokens = techo, temperature = 0.4, topP = null, topK = null, pensamiento: p, esfuerzo: e } = {}) {
    let cuerpo = armarCuerpo(mensajes, { system, maxTokens, temperature, topP, topK, pensamiento: p, esfuerzo: e });
    let reintentosRed = 0;
    let parametrosQuitados = 0;
    while (true) {
      const ctrl = new AbortController();
      const t = setTimeout(() => ctrl.abort(), timeoutMs);
      try {
        const j = await llamarUnaVez(cuerpo, ctrl.signal);
        const texto = (j.content || []).filter(b => b.type === 'text').map(b => b.text).join('');
        const coste = costeDeUso(j.usage, modelo, ttlCache);
        if (j.usage) {
          uso = sumarUso(uso, j.usage, coste);
          log(lineaDeUso(modelo, j.usage, coste, j.stop_reason));
        }
        // Sin bloque de texto la respuesta no sirve para nada, y con `max_tokens` la culpa es del techo,
        // no del modelo: hay que decirlo aquí o quien llama solo ve «no devolvió JSON» y repite la llamada.
        if (!texto && j.stop_reason === 'max_tokens') {
          constancia(`  · ${modelo} agotó max_tokens (${maxTokensDe(cuerpo)}) sin escribir texto: sube el techo o baja el esfuerzo de razonamiento`);
        }
        return { texto, usage: j.usage || null, stop: j.stop_reason || null, coste };
      } catch (e) {
        const sobra = e.status === 400 ? parametroRechazado(e.message) : null;
        if (sobra && sobra in cuerpo && parametrosQuitados < PARAMETROS_OPCIONALES.length) {
          parametrosQuitados += 1;
          yaRechazados.add(sobra);
          cuerpo = sinClave(cuerpo, sobra);
          constancia(`  · el modelo ${modelo} ya no acepta «${sobra}»; repito la llamada sin ese parámetro`);
          continue;
        }
        const transitorio = REINTENTABLE.has(e.status) || e.name === 'AbortError' || /fetch failed|ECONN|ETIMEDOUT|EAI_AGAIN/i.test(String(e.message));
        if (reintentosRed >= 1 || !transitorio) throw e;
        reintentosRed += 1;
        log(`  · la API falló (${e.status || e.name || e.message}); reintento en 8 s`);
        await esperar(8000);
      } finally {
        clearTimeout(t);
      }
    }
  }

  // Pide un objeto JSON. Si la respuesta no es JSON válido, insiste una vez pidiendo solo el objeto.
  // Devuelve { json: objeto | null, texto, usage }: el null lo decide quien llama.
  async function pedirJson(mensajes, opciones = {}) {
    const primera = await llamar(mensajes, opciones);
    const json1 = extraerJson(primera.texto);
    if (json1) return { json: json1, texto: primera.texto, usage: primera.usage };
    // Respuesta vacía por techo agotado: repetir el mismo encargo pidiendo «solo el objeto» se volvería a
    // cortar en el mismo sitio y se pagaría el prompt entero para nada. Lo que falta es sitio para escribir.
    if (!primera.texto && primera.stop === 'max_tokens') {
      const holgado = Math.min(2 * (opciones.maxTokens || techo), 32000);
      log(`  · la respuesta se cortó sin escribir texto; repito con max_tokens ${holgado}`);
      const holgada = await llamar(mensajes, { ...opciones, maxTokens: holgado });
      return { json: extraerJson(holgada.texto), texto: holgada.texto, usage: holgada.usage };
    }
    log('  · la respuesta no fue JSON; pido solo el objeto');
    const segunda = await llamar([
      ...mensajes,
      { role: 'assistant', content: primera.texto || '(vacío)' },
      { role: 'user', content: 'Tu respuesta no fue JSON válido. Responde SOLO el objeto JSON del contrato, sin markdown ni texto alrededor.' },
    ], opciones);
    return { json: extraerJson(segunda.texto), texto: segunda.texto, usage: segunda.usage };
  }

  return { llamar, pedirJson, modelo, uso: () => uso };
}
