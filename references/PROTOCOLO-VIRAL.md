# Protocolo viral: qué carrusel se hace, cómo, cuándo y cómo se aprende

> Versión 1 · 3-dic-2026. Nace del análisis de 87 carruseles medidos de la cuenta del autor (oct-2025 a dic-2026,
> Graph API) y del benchmark de 22 días del radar de cuentas con alto engagement del nicho (§16). Este archivo dice
> **qué** se produce y con qué vara; `SKILL.md` dice **cómo** se renderiza. Si chocan: correcciones con fecha del
> usuario > este protocolo > `CALIDAD-Y-EVIDENCIA.md` (que sigue mandando en evidencia, fuentes y gasto) > lo demás.
> Cada regla tiene número para que no haya que interpretarla. Lo que no esté aquí se decide con el valor por omisión
> que da cada sección, no con criterio libre.

## 0. Resumen en diez líneas

1. El arquetipo decide el resultado más que el diseño: el recurso concreto de IA (A) guarda 3 veces más que la opinión.
2. Toda propuesta pasa por `scripts/puntaje-viral.py` antes de escribir una lámina: producir ≥ 70, corregir 55-69,
   descartar < 55 o con veto. El puntaje lo calcula el script, nunca el modelo.
3. Mezcla de 7 piezas por semana: 4 A, 1 B con consecuencia, 1 C y 1 de alcance (D o H). F y G: cero en el feed.
4. Ángulo antes que plantilla: «a quién le pasó qué y qué cambia para el lector». Portada con la herramienta o la
   persona que el lector conoce, el beneficio o el giro, 8 a 25 palabras en total, legible a 270 px.
5. Una unidad usable por lámina (link, paso, prompt, herramienta, dato), mismo molde, indicador de avance.
6. Cierre doble: guardar o compartir con destinatario + seguir, con la razón.
7. QA bloqueante (§10) y tablero de correcciones antes de programar; nada se publica sin la orden del usuario.
8. Publicación en el lugar fijo del día; si la frena un tope, se mueve sola al siguiente hueco (§11).
9. Medición automática los lunes (`scripts/analizar-desempeno.py`); las alertas cambian la mezcla de la semana.
10. Cada corrección del usuario entra a la skill en el mismo turno (SKILL.md §9).

## 1. Qué se mide y cuánto es bueno

Norte: **guardados y compartidos por alcance**. Los likes y el alcance son consecuencia; no deciden nada.

| Métrica (sobre alcance) | Piso (la pieza no cumplió) | Meta (pieza buena) | Excelente | Línea base de la cuenta del autor (mediana de 87) |
|---|---|---|---|---|
| Guardados | < 1.0 % | ≥ 2.0 % | ≥ 4.0 % | 0.87 % |
| Compartidos | < 0.25 % | ≥ 0.6 % | ≥ 1.5 % | 0.27 % |
| Seguidores por cada mil de alcance | 0 | ≥ 1 | ≥ 5 | 0 |

Las metas son la mediana del arquetipo A de la propia cuenta (2.54 % y 0.57 %). En otra cuenta, a los 8 carruseles
medidos se recalculan con `analizar-desempeno.py` y la mediana de su arquetipo A pasa a ser la meta.

## 2. Los ocho arquetipos (clasifica cada propuesta en uno, sin empates)

Regla de desempate: si una pieza cabe en dos, gana la letra que esté más arriba en esta tabla.

| Letra | Arquetipo | Cómo se reconoce | Cifras propias (mediana) | Uso |
|---|---|---|---|---|
| **A** | Recurso o herramienta de IA concreta | Lista de herramientas, tutorial paso a paso, recurso gratis, truco o configuración de una IA con nombre | 2.54 % guard. · 0.57 % comp. · 77 % pasa 1.5 % | **Base: 4 por semana** |
| **C** | Marco o taxonomía donde el lector se reconoce | «5 generaciones», «6 niveles», «¿cuál eres?», etapas | 1.89 % · 0.54 % · 75 % | 1 por semana |
| **H** | Prueba o comparación propia | «Puse a X y a Y a hacer lo mismo», «lo probé 30 días» | 1.47 % · 0.40 % | Pieza de alcance |
| **B** | Noticia de dinero o poder | Cifras, empresas, personas con poder; solo vale con consecuencia concreta para el lector | 0.79 % · 0.23 % (con consecuencia y Claude: 4.20 % · 2.03 %) | 1 por semana, solo con §6-B |
| **D** | Historia o caso real | Una persona o empresa real, su antes y su después, con fotos o capturas reales; incluye el caso viral de IA contado con las capturas del chat (Gemini y KFC: 20.4x en el radar) | 0.57 % · 0.48 % (Antonelli: 105,729 cuentas) | Pieza de alcance; el caso de IA cierra con la lección para el negocio |
| **E** | Opinión o consejo abstracto | Frases, metáforas, consejos sin herramienta, paso ni dato | 0.87 % · 0.10 % · 10 % pasa 1.5 % | **No se produce como E**: se convierte en A (§5) o se descarta |
| **F** | Curiosidad fuera de nicho, «sin comprobar», marca ajena | El Ártico, Coca contra Pepsi, Gates contra Musk | 0.20 % · 0.09 % · 0 % | **Prohibido en el feed** |
| **G** | Personal, evento, agradecimiento | Golf, nominaciones, «gracias», viajes | 0.05 % · 0.04 % | **Historias**, nunca carrusel del feed |

## 3. Mezcla de la semana y calendario

- **7 piezas por semana, una al día**, en el lugar fijo del carrusel (en la casa del autor, 12:50). Cuota: 4 A,
  1 B, 1 C, 1 de alcance (D o H). Si falta una B o una C buena, ese lugar lo ocupa una A; nunca una E, F o G.
- **Orden dentro de la semana:** lunes A, martes A, miércoles C, jueves A, viernes B, sábado de alcance, domingo A.
  Una noticia que caduca (B del día) puede cambiar de lugar con la A de ese día; nada más se mueve sin razón escrita.
- **Series:** una A puede ser serie de 2 partes (parte 2 al día siguiente); la parte 2 cuenta como otra A.
- **Un tema no se repite antes de 30 días** en la misma cuenta (radar: «cuaderno negro» 3 veces en 6 días, 1.79x →
  1.25x → 0.52x). Una serie anunciada como tal no cuenta como repetición. La regla se aplica también **contra lo
  ya programado**, no solo contra lo publicado: al planear se revisa la fila entera junta (3-dic-2026: la fila de
  diciembre traía dos «8 habilidades», dos pirámides de herramientas, dos de skills de Claude y tres ganchos «se nota
  que es IA» en cuatro días). Un mismo gancho con otro tema se separa al menos 7 días.
- **Lo que caduca sale primero:** una pieza con año en el título («2026», «antes de 2027») sale antes de que cambie
  el año; una de temporada, antes de la fecha; una noticia (B), en su viernes más cercano. Las partes de una serie,
  en días seguidos. Los días festivos (24, 25 y 31-dic, 1-ene) son los primeros huecos que se dejan vacíos.
- **Fila de reserva:** siempre debe haber al menos 7 piezas aprobadas y programadas por delante. Si baja de 7, la
  producción del día es de reserva (A atemporales), no de noticia.
- **Tope técnico** de la cuenta: 3 publicaciones de feed en 24 h y 3 h entre una y otra (en la casa del autor lo
  vigila `ig`). Con el reel y la animación del día, el carrusel es la tercera pieza: no se agrega una cuarta.

## 4. De dónde salen los temas (en este orden)

1. **Lanzamientos y cambios de las IA que el lector usa** (Claude, ChatGPT, Gemini, Meta, Canva, WhatsApp) en las
   últimas 72 h, explicados como «qué cambia en tu negocio el lunes» → A o B.
2. **Recursos gratis de marcas reconocidas** (certificaciones, cursos, repositorios oficiales, plantillas) → A.
3. **Lo que el autor ya enseñó en video, clase o taller** (su YouTube, el Lunes, el podcast): se convierte en
   tutorial → A. Es la fuente más barata: el contenido ya está validado.
4. **El radar de cuentas con alto engagement** (§14): se toma la **estructura** de una referencia que gane por
   múltiplo sobre su cuenta, nunca solo por likes absolutos, y solo si su arquetipo es A, B, C, D o H.
5. **Preguntas reales** de comentarios, DM y alumnos («¿cómo hago X con IA?») → A.
6. **El tema de moda solo con segundo ángulo.** Cuando muchas cuentas publican lo mismo (en el radar: Jensen Huang,
   29 carruseles a 1.04x; GTA 6, 44 a 0.93x), la noticia plana rinde lo normal y gana el ángulo que nadie usó («la
   fortuna de los empleados de Anthropic», 6.06x, contra «sale a bolsa con valoración de…», 0.5-0.9x).

Lo que no es fuente: tendencias fuera de nicho, memes sin herramienta, chismes de marcas, noticias negativas sin
salida, «circula en redes».

## 5. La ficha y el puntaje (puerta 1: antes de escribir una sola lámina)

1. Por cada idea (máximo 3 por día, `CALIDAD-Y-EVIDENCIA.md`), llena `ficha.json` en la carpeta del carrusel con
   `python3 "<skill>/scripts/puntaje-viral.py" --plantilla > <carpeta>/ficha.json`. Cada campo es sí o no:

| Campo | Sí cuando… |
|---|---|
| `arquetipo` | Una letra de §2 |
| `objetivo` | `alcance` solo para la pieza de alcance de la semana; todo lo demás, `guardar` |
| `veto_fuera_de_nicho` | No puedes decir en una frase qué cambia en el negocio del lector |
| `veto_sin_comprobar` | La afirmación central no tiene dos fuentes o la pieza diría «sin comprobar» |
| `veto_negativa_sin_salida` | El tema asusta (despidos, quiebras) y no hay una acción concreta |
| `veto_persona_vetada` | Sale alguien de la lista de vetados de `MI-MARCA.md` |
| `veto_promesa_falsa` | La portada promete algo que las láminas no entregan |
| `angulo_propio` | Puedes decir en una frase «a quién le pasó qué y qué cambia para el lector», y no es el ángulo que ya publicaron todos |
| `portada_numero` | La portada lleva un número o cifra concreta (8 páginas, 3 pasos, 1,000 millones) |
| `portada_herramienta` | La portada nombra una herramienta, marca o persona que el lector ya conoce |
| `portada_corta` | Gancho principal de 14 palabras o menos y portada completa (con subtítulo) de 8 a 25 |
| `portada_beneficio` | Dice qué gana o deja de perder el lector, o trae un giro concreto (antes → después, cifra que sorprende) |
| `unidad_por_lamina` | Cada lámina interna entrega algo usable: link, paso, prompt, herramienta o dato |
| `lamina_guardable` | Hay una lámina que funciona sola como lista, pasos o plantilla |
| `fuentes_verificadas` | Cada cifra y hecho tiene dos fuentes anotadas en `referencia.md` |
| `prueba_visual` | Hay captura real, foto real o prueba propia que demuestra lo que se dice |
| `destinatario_envio` | El caption o la lámina guardable dice a quién mandárselo |
| `identidad` | El lector se reconoce o puede etiquetar a alguien |
| `indicador_avance` | Cada lámina dice dónde va («Paso 2», «3 de 8», «Desliza →») |
| `molde_constante` | Las láminas internas comparten el mismo molde |
| `legible_270` | La portada se lee a 270 px (se comprueba con `portada-270.jpg` después del render) |

2. Corre `python3 "<skill>/scripts/puntaje-viral.py" <carpeta>/ficha.json --escribir`. Los campos suman 70 (el
   que más pesa es `unidad_por_lamina`, 15) y el arquetipo vale 30 (A),
   22 (C), 20 (H), 15 (B) y 10 (D); E, F y G se descartan con veto. En `objetivo: alcance`, A, C, D y H valen 30,
   B 20, y la portada no necesita número, herramienta ni lámina guardable. Una ficha con una clave faltante o un valor
   que no sea `true`/`false` no se califica (el script sale con código 3): se corrige la ficha, no se adivina.
3. **Producir** (≥ 70, sin veto): sigue a §6. **Corregir** (55-69): arregla lo que lista «faltan» y vuelve a correr;
   máximo una vuelta. **Descartar** (< 55 o con veto): no se produce; se anota en `notas` por qué.
4. **Convertir una E en A** (la única salida de una opinión): agrégale la herramienta, los pasos o la plantilla que
   hacen real el consejo. «Tu cliente nota cuando le contestas con plantilla» → «Los 3 prompts para que Claude
   conteste tu WhatsApp como tú, con la captura de cada uno».
5. El campo `legible_270` se llena como «sí» provisional y se confirma en §10; si falla ahí, la pieza no se programa.

## 6. El guion por arquetipo (lámina por lámina)

Valores por omisión: **7 a 9 láminas** (con 7-8 la mediana de guardados de la cuenta es 1.91 %; con 2-4, 0.39 %),
4:5, una idea por lámina, ≤ 40 palabras por lámina (≤ 70 en la guardable). El tope del canal es 10 láminas: un
guion de más de 10 se parte en dos piezas («Parte 1», «Parte 2»), nunca se programa con 11 o más.

### A-lista (herramientas, recursos, páginas, prompts)

| # | Contenido |
|---|---|
| 1 | Portada (§7): «N [cosas] para [resultado] con [herramienta]» o «N [cosas] que el 99 % no conoce» + quién lo firma + «Desliza →» |
| 2…N-1 | Un elemento por lámina, con el molde fijo: número y «Página k de N» arriba · nombre y **logo real** · **URL visible** · qué hace en una frase · 3 viñetas concretas · recuadro «Por qué está en la lista» de una o dos líneas |
| N-1 o N | Lámina guardable si hay espacio: la lista completa con sus URL en una sola lámina |
| N | Cierre doble (§9) |

Modelo propio: «8 páginas para dominar Claude», 7.57 % de guardados, 12.5 seguidores por mil.

### A-tutorial (conecta, configura, haz)

| # | Contenido |
|---|---|
| 1 | Portada: «Conecta tu [X] a [IA] y deja de [dolor]» o «Haz [resultado] con [IA] en [tiempo real]» |
| 2 | Antes contra después en 3-4 filas (qué hacías / qué haces ahora) |
| 3…N-1 | «Paso k»: título con la acción literal, la captura real o el bloque para copiar (código, prompt) y una línea de qué pasa si sale bien |
| N | Cierre doble con «X pasos. Y minutos.» repetido |

Modelo propio: «Conecta tu Instagram a Claude», 55,067 cuentas, 5.58 % / 2.62 %.

### B con consecuencia (noticia de dinero o poder)

| # | Contenido |
|---|---|
| 1 | Portada: el hecho con cifra y nombre propio, con foto real del protagonista o del producto («Claude ya hace más dinero que todos en la bolsa») |
| 2 | Por qué importa, con la cifra que lo prueba y su fuente |
| 3…N-2 | Las piezas concretas: qué hace cada herramienta o persona (tarjeta con dato, foto real, fuente) |
| N-1 | Qué hace el lector con esto el lunes: la acción concreta |
| N | Cierre doble («si quieres aprender a usar esto, guarda este post») |

Sin la lámina N-1 la pieza es una B sin consecuencia y en la ficha lleva `veto_negativa_sin_salida` si asusta, o
pierde `unidad_por_lamina` si no.

### C (marco donde el lector se reconoce)

| # | Contenido |
|---|---|
| 1 | Portada: «N [tipos]. N formas de [resultado]» con los N personajes o íconos a la vista |
| 2…N+1 | Un tipo por lámina, mismo molde: nombre grande con su tipografía propia, rango o rasgo, frase clave, «qué los mueve» y «cómo venderles» en dos columnas |
| N+2 | Pregunta para comentar con su tipo («¿Tu cliente es de qué generación?») |

Modelo propio: «5 generaciones», 98,779 cuentas, 3.36 % / 1.18 %.

### D y H (la pieza de alcance)

- **D:** foto real del momento en cada lámina, texto grande de 1 o 2 líneas, el antes y el después de una persona
  real, la lección en la penúltima y una pregunta para etiquetar en la última («¿Quién es tu Max?»).
- **H:** la prueba propia con números («21 corridas, 8.44 contra 20.60 dólares»), una lámina por proyecto o criterio,
  el resultado que sorprende en la portada, la conclusión práctica en la penúltima.

### E: no existe como guion. Se convierte en A (§5.4) o no se hace.

## 7. La portada (10 reglas que se cuentan)

1. Una escena o promesa concreta con protagonista: una herramienta, marca o persona que el lector conoce y lo que
   le pasó o lo que le da («8 páginas para dominar Claude», «el creador de Claude Code publicó una clase gratis»).
   Nunca un tema suelto («La IA en los negocios»).
2. Gancho principal de 14 palabras o menos; portada completa (con subtítulo) de 8 a 25 palabras. Más de 25 está en
   el 23 % de las portadas normales del radar y en el 8 % de las ganadoras.
3. Número o cifra cuando el tema lo tiene. En la cuenta del autor los 5 mejores la llevan; en el radar no separa
   ganadoras de normales (48 % contra 61 %): ayuda, no salva.
4. Beneficio, pérdida o giro concretos (antes → después, cifra que sorprende).
5. Un acento de color con un solo trabajo: la cifra o el remate. Lo demás, en los dos colores del molde.
6. Imagen real (foto, fotograma o captura) o el personaje del estilo, ocupando del 55 al 100 % de la portada (11 de
   12 ganadoras del radar); logos reales, nunca dibujados por IA.
7. Texto centrado en la portada (19 de 25 ganadoras del radar); a la izquierda en las láminas internas de texto.
8. Texto que ocupa al menos un tercio del alto, legible en `portada-270.jpg`.
9. «Desliza →» o flecha visible y el @ de la marca.
10. Nada que la desmienta («sin comprobar», «imagen ilustrativa» como protagonista).

## 8. Diseño (lo que se cuenta en cada lámina)

- El **estilo** lo decide `SKILL.md` («Qué estilo manda»): réplica tal cual con referencia, pintarrón sin ella, los
  6 looks a pedido. Este protocolo no lo cambia; agrega lo que se mide en cualquier estilo:
- Molde idéntico en las láminas internas (misma retícula, mismos márgenes, misma posición del título).
- Indicador de avance en cada lámina interna («Paso 2», «Página 3 de 8», «04/09»).
- Una unidad de valor por lámina, con su prueba: logo real, URL visible, captura real o bloque para copiar.
- Personajes ilustrados con un solo mundo visual (las 5 generaciones; el pintarrón) o fotos reales reveladas; nunca
  mezclados en una pieza (`SKILL.md` §5).
- Contraste suficiente para leer cada línea en el celular; cuerpo de texto ≥ 28 px a 1080 de ancho.
- Nada de hilos de texto con foto ilustrativa (formato del Ártico: 0.20 % de guardados con 22,635 cuentas).

## 9. Caption, cierre y palabra clave

- **Línea 1** (≤ 125 caracteres): un segundo gancho distinto al de la portada, con la herramienta y el beneficio.
- **Líneas 2-4:** el destinatario del envío («Mándaselo a tu socio que sigue cotizando a mano»).
- **Cierre de la última lámina:** doble, con razón. «Guárdalo para cuando lo necesites» o «Compártelo con quien
  use Claude» + «Sígueme: IA aplicada a tu negocio cada semana».
- **«Comenta PALABRA»** solo si el recurso ya existe y el flujo de DM ya responde (`palabra_clave_conectada: true`),
  como máximo 4 en 7 días en la cuenta, y el valor prometido también va en el carrusel: el DM amplía, no retiene.
  **La palabra es única de ese carrusel y nombra su entregable** (radar: 0.38 comentarios por like con palabra propia
  contra 0.025 con la palabra fija de la cuenta, igual que sin palabra). Meta: 0.15 comentarios por like.
- El largo del caption, los emojis y los hashtags no movieron nada en el radar: no se gasta tiempo en ellos.
- 3 a 5 hashtags de nicho; `alt` por lámina.

## 10. Puerta de calidad final (bloquea la programación)

1. Render sin «⚠ desborda» y, con el motor JSON, `qa.mjs` LISTO (≥ 80).
2. Revisión con visión de `preview.jpg`, `portada-270.jpg` y **cada** PNG (`SKILL.md` §6), contando las reglas de §7
   y §8: si una falla, se corrige antes de seguir.
3. `ficha.json` vuelve a correr por `puntaje-viral.py` con `legible_270` real: debe seguir ≥ 70 y sin veto.
4. Máximo 10 láminas; formato y tamaño uniformes.
5. **Tablero de correcciones:** la pieza entra al tablero del usuario (en la casa del autor,
   `Carruseles/_referencias-manuel/_harness/tablero/servidor.py`, un catálogo por lote, «Mandar a Claude» escribe
   `ronda-N.json`). Las correcciones que llegan se aplican y, si son de criterio, se escriben en la skill (§9 de
   SKILL.md) en el mismo turno.
6. `metadata.json` con `arquetipo` y `puntaje_viral` (la salida del script, que trae el objetivo de la ficha)
   además de las claves de siempre. `analizar-desempeno.py` toma el arquetipo de ahí.

## 11. Programar y publicar

- Solo con la orden del usuario que nombre la pieza (aprobar en el tablero con «Programar tal cual» cuenta como esa
  orden para esa pieza) y la fecha o «al siguiente hueco».
- En la casa del autor lo hace el programador del comando `ig` (`programar.sh CARPETA AAAA-MM-DD HH MM`; el siguiente
  hueco libre lo da `siguiente-hueco.py HH`). Criterios del publicador (3-dic-2026):
  1. Falla pasajera (red, timeout, 408 o 5xx): reintenta cada 30 min, 8 veces.
  2. Si tras un timeout el filtro dice «mismo texto hace 0 días», la pieza sí salió: se da por publicada.
  3. Si al final la frena el tope de 3 en 24 h o el espaciado, se mueve sola al siguiente hueco libre a la misma
     hora (máximo 2 veces) y avisa.
  4. Lo que frena por contenido (CTA de «comenta», más de 10 láminas, repetido, texto) no se reintenta: avisa.
  5. Una serie (parte 1 y parte 2) que comparte portada o cierre no cuenta como repetida: solo frena si se repite la
     mitad o más de las láminas.
- Antes de programar: palabra clave conectada (si la hay), §10 completo, y que no haya otra pieza en ese lugar.

## 12. Medir y aprender

| Cuándo | Qué | Cómo |
|---|---|---|
| A las 48 h y a los 7 días de cada pieza | Alcance, guardados, compartidos, seguidores | `scripts/medir.py` (Windsor) o, en la casa del autor, la medición semanal ya lo cubre |
| **Cada lunes** | Todas las piezas, por arquetipo, últimos 30 días contra la línea base, 10 mejores y 10 peores, alertas | `scripts/analizar-desempeno.py --cuenta … --carpeta … --salida _analisis/AAAA-MM-DD --historico` (en la casa del autor corre solo: launchd `com.manu.carruseles-medicion`, lunes 09:00) |
| Cada mes (primer lunes) | Recalcular las metas de §1 con la mediana del arquetipo A de los últimos 90 días | A mano, con el informe |

Reglas de decisión (las aplica quien planea la semana, sin discusión):

1. Un arquetipo con 3 o más piezas en 30 días y mediana de guardados < 0.5 % se suspende 30 días.
2. Si la cuota A de la semana no se cumplió dos semanas seguidas, la producción de la semana siguiente es solo A
   hasta reponer la fila de reserva.
3. Una pieza con ≥ 4 % de guardados o ≥ 1.5 % de compartidos se convierte en serie: parte 2 o la misma estructura
   con otra herramienta en las dos semanas siguientes.
4. Una pieza bajo el piso no se repite como estructura; su arquetipo no se castiga por una sola.
5. Toda conclusión que cambie una regla de este archivo se escribe aquí con fecha y cifra.

**Experimentos abiertos** (dueño: el usuario; corte: 3-ene-2027; veredicto escrito aquí al llegar el corte):

| Experimento | Cómo | Se adopta si |
|---|---|---|
| Cierre con tarjeta de perfil («Nunca volverás a ver esta página a menos que me sigas») contra el cierre doble | Alternar por semana en las A | Seguidores por mil ≥ 1.5 veces el del cierre doble con ≥ 6 piezas por brazo |
| Franja de 15:00 a 17:00 contra las 12:50 (radar: 1.26x contra 0.96x, confianza baja) | Solo los días sin reel en esa franja, para no romper el tope de 3 en 24 h | Mediana de guardados + compartidos ≥ 1.2 veces con ≥ 6 piezas por brazo |
| Comparar a la misma edad | Medir las piezas propias a las 72 h y a los 7 días (curva del radar: a las 24 h hay 59 % de los likes finales, a los 3 días 89 %) | Siempre: es método, no prueba |

## 13. Qué modelo hace cada paso (alias; IDs en `protocolo-skills/references/MODELOS.md`)

| Paso | Modelo | Por qué |
|---|---|---|
| Barrer el radar y clasificar cientos de posts por arquetipo | `sonnet` (o Codex rápido en lote) | Mecánico y barato |
| Investigar un lanzamiento con fuentes | La sesión con búsqueda web; segunda opinión con Gemini (`gemini-consulta`) | Fuentes frescas, dos fuentes por hecho |
| Llenar la ficha y proponer las 3 ideas | `opus` | Criterio editorial |
| Calcular el puntaje | `scripts/puntaje-viral.py` | Determinista: el modelo no se califica a sí mismo |
| Escribir el guion y el caption | `opus` (mejor redacción en español del ranking de la casa) | Copy |
| Generar ilustraciones u objetos sin la cara del autor | El mejor de `motor-para imagen_generar` (hoy `imagen-gpt`); Higgsfield de respaldo | Ranking de la casa |
| Cualquier imagen con la cara o el avatar del autor | Higgsfield con su personaje y sus avatares (`AVATARES.md`) | Consistencia del rostro |
| Revisión visual de cada PNG | La sesión (visión); segunda opinión opcional con el mejor de `motor-para vision` | Doble ojo en la portada |
| Recomendar cuál publicar | `opus` con este protocolo y el puntaje ya calculado | Decide por datos, no por gusto |
| Medición semanal | `scripts/analizar-desempeno.py` | Determinista |

## 14. Cómo encaja en el ecosistema (y dónde estaban los cuellos de botella)

Flujo completo en la casa del autor:

```
06:00 radar (agente diario en la guardia) ── clasifica por arquetipo, descarta F/G/E sin conversión
        │                                     y elige por múltiplo sobre su cuenta, no por likes
        ▼
10:00 3 versiones + ficha.json + puntaje-viral.py ──► recomendación (opus) en Claude Code / WhatsApp
        ▼
Manuel elige ──► tablero de correcciones (servidor.py, «Mandar a Claude» → ronda-N.json)
        ▼
v2 con correcciones ──► QA §10 ──► programar.sh al siguiente hueco libre de las 12:50
        ▼
publicar.sh (reintentos, siguiente hueco si frena el tope) ──► Instagram ──► ManyChat si hay palabra
        ▼
lunes 09:00 analizar-desempeno.py ──► INFORME.md + historico.json + alertas
        ▼
MI-MARCA.md §6b y este protocolo se ajustan ──► el radar y el puntaje de la semana siguiente ya lo saben
```

| Cuello de botella encontrado (3-dic-2026) | Arreglo |
|---|---|
| El radar elegía referencias por likes ajenos: trajo opinión y curiosidad (21 % de A en noviembre contra 44 % en mayo-julio) | Arquetipo y puntaje antes de producir (§5); cuota semanal (§3) |
| La auditoría de septiembre ya decía qué temas jalan y nada la hacía cumplir | `puntaje-viral.py` como puerta y alertas semanales |
| 13 piezas aprobadas no salieron (tope de 24 h, red, 12 láminas, «comenta» de más) y nadie las reprogramó | Criterios nuevos del publicador (§11) |
| 18 piezas hechas nunca se programaron | Fila de reserva de 7 (§3) y tablero de correcciones como lista de pendientes |
| La medición dependía de pedirla | Medición automática cada lunes (§12) |
| Correcciones de Manuel por WhatsApp o en el chat, sin rastro | Tablero con nota por pieza y por lámina; lo que es criterio va a la skill |

## 15. La rutina

| Cuándo | Quién | Qué |
|---|---|---|
| Diario 06:00 | Agente diario | Radar, 3 versiones con ficha y puntaje, recomendación |
| Diario 10:00 | Manuel + Claude | Elegir, corregir en el tablero, aprobar; Claude aplica la v2 y la QA |
| Diario 12:50 | `publicar.sh` | Publica la pieza del día; si frena, se mueve sola |
| Lunes 09:00 | `analizar-desempeno.py` | Informe y alertas |
| Lunes, después del informe | Claude | Plan de la semana con la cuota §3 y las reglas §12; repone la fila de reserva a 7 |
| Primer lunes del mes | Claude | Recalcula metas §1 y anota en este archivo lo que cambió |

## 16. Lo que hacen las cuentas con alto engagement del nicho (benchmark del radar)

Evidencia completa en `references/ESTUDIO-RADAR-2026-12.md`: 395 carruseles válidos de 28 cuentas (14 lecturas del
radar entre el 11-nov y el 2-dic-2026), múltiplo sobre la mediana de cada cuenta con likes corregidos por edad, 40
mejores contra 89 normales. Lo que entró a este protocolo:

| Hallazgo del radar | Dónde quedó |
|---|---|
| Cada cuenta usa siempre su plantilla: el diseño no separa al 20x del 1x; lo separa el ángulo | §0.4, §5 `angulo_propio`, §7.1 |
| El tema de moda plano rinde lo normal; gana el segundo ángulo | §4.6 |
| Recurso gratis o lista de herramientas: 20 % de las ganadoras contra 6 % de las normales | Arquetipo A como base (§2, §3) |
| El caso viral de IA con capturas reales es lo que más multiplica en español | Arquetipo D (§2) |
| Noticia sin giro: 18 % de las ganadoras contra 51 % de las normales | B solo con consecuencia (§6-B) |
| Portada de 8 a 25 palabras; más de 25 castiga | §7.2 |
| Cara y cifra en portada no separan en el nicho | §7.3 |
| Texto centrado en portada; imagen real del 55 al 100 % | §7.6, §7.7 |
| Palabra clave única por carrusel: 15 veces más comentarios | §9 |
| 7 a 9 láminas por omisión; el video dentro no suma ni resta | §6 |
| Repetir tema en la misma cuenta lo desgasta | §3 |
| Caption, emojis y hashtags no son palanca | §9 |
| Franja de 15 a 17 h y cierre con tarjeta de perfil | Experimentos de §12 |

Coincidencia que da confianza: la cuenta del autor y el radar llegan por caminos distintos al mismo orden (recurso
concreto y caso real arriba; noticia plana, opinión y dump de eventos abajo).
