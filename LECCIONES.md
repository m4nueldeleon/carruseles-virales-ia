# LECCIONES · Carruseles Virales IA

Bitácora de lo que se aprendió usando la skill: qué pasó → qué se aprendió → qué regla cambió y en qué
archivo. La más nueva arriba. Las correcciones del usuario se escriben en el momento en el archivo de
`references/` que corresponde (SKILL.md §9); aquí queda el registro de qué cambió y por qué.

## 3-dic-2026 (noche) · La fila programada también se planea con el protocolo
- **Qué pasó:** el usuario pidió acomodar las fechas «para que sea más viral». La fila de diciembre, armada pieza por
  pieza en noviembre, rompía el protocolo sin que nadie lo viera: temas repetidos a días de distancia, una serie de 2
  partes separada 4 días, un reel ocupando el lugar del carrusel, piezas «2026» que habrían salido en enero y 6 de
  opinión o meme en el feed.
- **Qué cambió:** PROTOCOLO-VIRAL §3: los 30 días se miden también contra lo programado, mismo gancho a 7 días,
  lo que caduca sale primero, series en días seguidos y los festivos son los primeros huecos. La fila se replaneó
  entera: E y F fuera del feed, noticias en su viernes, reels animados a su propia hora cada 2 días.

## 3-dic-2026 (tarde) · Rescate de piezas sin programar: copias de iCloud y fechas que caducan
- **Qué pasó:** en el tablero de correcciones, el usuario dejó las 20 piezas «Se queda» sin cambios. Al prepararlas
  salieron dos fallas que no eran de diseño: (1) una pieza «tenía 14 láminas» y eran 7, porque la sincronización de
  iCloud había duplicado cada archivo como `NN 2.png`; el programador copiaba `slides/[0-9]*.png` y la habría subido
  doble. (2) Piezas hechas para «esta semana» (`Alerta: salió…`, «esta semana salió…») seguían en fila tres semanas
  después.
- **Qué se aprendió:** una lámina es solo `NN.png`; cualquier otro nombre en `slides/` es basura de sincronización.
  Y lo que espera turno en la fila no puede llevar fechas relativas.
- **Qué cambió:** el programador de la casa del autor copia solo `NN.png` y limpia su carpeta antes; el tablero
  ignora las copias. Al rescatar una pieza vieja: fechas absolutas («en noviembre salió…») y sin «Alerta» en la
  portada. Lo que pasa de 10 láminas se parte en serie de 7 + 7 con «Parte 1 de 2» en la portada y «mañana van los
  otros» en el cierre (PROTOCOLO-VIRAL §6), no se recorta.

## 3-dic-2026 · Protocolo viral: el arquetipo decide, y ahora un script lo hace cumplir
- **Qué pasó:** Manuel pidió analizar a fondo todo lo publicado y compararlo con las cuentas de alto engagement. Se
  midieron 87 carruseles por la Graph API y 22 días del radar del agente diario. El recurso concreto de IA (A) guarda
  2.54 % de mediana; la opinión abstracta 0.87 %, la curiosidad fuera de nicho 0.20 % y lo personal 0.05 %. En
  noviembre solo 7 de 34 piezas fueron A (21 %, contra 44 % de mayo a julio) y la mediana de guardados bajó de
  1.40 % a 0.90 %. La auditoría de septiembre ya decía qué temas jalan y nada la hacía cumplir.
- **Qué se aprendió:** el radar que elige por likes ajenos trae opinión y curiosidad; una regla escrita que nadie
  verifica no cambia la mezcla. El criterio tiene que ser una puerta que calcula un script, no un juicio del modelo.
- **Reglas nuevas:** `references/PROTOCOLO-VIRAL.md` (arquetipos, puntaje, mezcla semanal 4 A + 1 B + 1 C + 1 de
  alcance, guion por arquetipo, portada, publicación, medición, modelos por paso, rutina) y
  `references/ESTUDIO-RADAR-2026-12.md` (benchmark). Scripts nuevos: `scripts/puntaje-viral.py` (vetos + 100 puntos,
  producir ≥ 70) y `scripts/analizar-desempeno.py` (toda la cuenta por la Graph API, por arquetipo, alertas,
  `historico.json`). `SKILL.md`: sección «Protocolo viral», fase 0 lee el protocolo, fase 3 con ficha y puntaje, fase 7
  con `arquetipo` y `puntaje_viral` en `metadata.json`, fase 8 con la medición de los lunes, pedido «analiza mis
  carruseles». `templates/metadata.ejemplo.json` con las dos claves nuevas.
- **Fuera de la skill (casa del autor):** el radar del agente diario descarta F y G y pondera por arquetipo; su
  recomendador llena `ficha.json` y el puntaje lo calcula `puntaje-viral.py`; el publicador reintenta fallas
  pasajeras, da por publicada una pieza que salió pese al timeout, mueve sola al siguiente hueco lo que frena el tope
  y deja pasar series que comparten portada; la medición corre sola los lunes a las 09:00.
- **Revisión independiente (agente revisor, solo lectura):** encontró que los vetos fallaban abiertos si la ficha
  traía "sí" en lugar de `true`, que una opinión (E) con todo en sí llegaba a 70 y salía «producir», que el histórico
  duplicaba y pisaba la clasificación a mano, y que una reprogramación fallida podía perder la pieza. Todo se arregló
  antes del commit: la ficha mal llenada sale con código 3, la E lleva veto, el histórico conserva lo manual y escribe
  atómico, el encolado valida la fecha y el plist viejo solo se borra si el nuevo quedó.
- **Benchmark del radar:** 395 carruseles de 28 cuentas. Confirma el orden (recurso y caso real arriba; noticia plana y
  dump de eventos abajo) y corrige dos reglas propias: la portada no tiene que ser de 4-7 palabras (8 a 25 en total,
  gancho ≤ 14) y la cifra en portada no separa en el nicho. Nuevo: la palabra clave única por carrusel multiplica los
  comentarios por 15 y repetir tema en 30 días lo desgasta.

## 28-nov-2026 · Revisión general de la skill: pintarrón escrito, mapa de motores y modelos en un punto
- **Qué pasó:** en la revisión de todas las skills salió que el estilo pintarrón del 24-nov solo vivía en la memoria
  de la laptop (el mini, la guardia y Codex no lo conocían), que el modo réplica depende de un render que está fuera
  del repo y sin puerta de calidad, y que los IDs de modelo estaban fijos en tres archivos y una familia atrás.
- **`SKILL.md`:** descripción nueva (4:5, pintarrón, fronteras con `clase-a-youtube` y `sinergeticos-ads-expert`; sale
  la versión con fecha del frontmatter); secciones nuevas «Qué estilo manda y con qué motor» (árbol de decisión y
  tabla de los siete motores con su estado), «Dónde corre» (dependencia de la capa privada `Carruseles/`, solo
  macOS) y «Mapa de `references/`»; §5 sin nombres fijos de Higgsfield; §6 con la puerta manual de réplica y
  pintarrón; §7 con el candado de publicación; tabla de pedidos corregida («§3b», «las 8 fases», «3 portadas»).
- **`references/`:** `DIRECCION-DE-ARTE.md` §«Pintarrón», `AVATARES.md` §«Avatar de pintarrón», `REFERENCIAS-ENTRADA.md`
  (dependencia del render y referencia de puras letras → pintarrón), `IMAGENES.md` §«Modelos de Higgsfield».
- **Modelos de la API:** el ID se fija solo en `scripts/lib/anthropic.mjs` (familia 5.5, 28-nov-2026);
  `worker/lib/config.mjs` lo importa y `worker/.env.ejemplo` va vacío. Sin probar con una llamada real.
- **Pendiente:** traer el render de HTML por lámina y un generador de pintarrón a `scripts/` con su QA (hoy es capa
  privada), y que el agente diario use pintarrón cuando la referencia es de puras letras.

## 24-nov-2026 · Pintarrón: el estilo propio cuando no hay referencia ilustrada
- **Qué pasó:** Manuel vio una réplica de solo texto («5 pedidos de tu negocio a la IA») y dijo: «mi estilo es que
  sean monitos dibujados, así como si fueran en un pintarrón, pero que tengan el avatar de Manuel».
- **Qué se aprendió:** el carrusel de puras letras no tiene personalidad; su marca es el monito suyo. El primer
  avatar, descrito «calvo y con barba», salió otra persona: es pelo corto, oscuro y rizado, sin barba. El fondo del
  dibujo se blanquea antes de componer o deja caja.
- **Regla nueva:** sin referencia ilustrada que replicar, el estilo por omisión es pintarrón (avatar en plumón de la
  cintura para arriba, pegado al borde de abajo; Permanent Marker + Kalam; HTML por lámina). Con referencia sigue
  mandando la réplica tal cual del 22-nov.
- **Archivos:** se escribió en la skill hasta el 28-nov-2026: `SKILL.md` «Qué estilo manda», `references/DIRECCION-DE-ARTE.md`
  §«Pintarrón», `references/AVATARES.md` §«Avatar de pintarrón». Primer ejemplo y generador:
  `Carruseles/replica-carruseles/carruseles/2026-11-24-pedidos-ia-negocio/pintarron/`.

## 2026-11-22 · Replicar el estilo creativo de cada referencia, tal cual
- **Qué pasó:** los 3 carruseles del agente del 22-nov (reseñas falsas, novedades de Claude, Ártico) salieron con la
  misma plantilla oscura y el avatar Pixar, aunque sus referencias eran muy distintas (crónica rosa a sangre de Valor
  Diário, «What's new» hueso y serif de @claudeai, noticia negra con foto redondeada de @ingenia.ai). Manuel: «no me
  gusta que los tres no tengan personalidad. Quiero que identifiques más el estilo creativo de cada uno y que lo
  repliques tal cual… solo para que tengan nuestro branding, o bueno, mi imagen… y esto guárdalo como aprendizaje».
- **Regla nueva:** el estilo creativo de la referencia (retícula, tipografía, paleta, tratamiento de foto, número de
  láminas y ritmo) se replica tal cual con HTML propio por lámina; cambian el texto, las fotos y la firma (nombre, @,
  perfil y fotos reales de Manuel). Se sigue sin tomar su texto ni sus fotos.
- **Archivos:** `SKILL.md` §1, `references/REFERENCIAS-ENTRADA.md` §«Réplica de estilo» y tabla, `references/REMIX-VIRAL.md`,
  y en el agente `agente-carruseles/prompts/versionista.md` (corrección del 22-nov).
- **Carruseles rehechos:** `Carruseles/2026-11-22-*-estilo-*`.
- **Agente diario:** ese mismo día se construyó su «modo réplica» (por omisión): HTML por lámina, render con red
  cerrada que mide desbordes y cortes, y una vuelta de ajuste con la referencia al lado (`agente-carruseles/lib/replica.py`).

## 12-nov-2026 · Las escenas generadas con IA tampoco enseñan el pantalón
- **Qué pasó:** al revisar los 24 carruseles programados, «Las 5 etapas para construir un negocio» (sale el 2-dic) traía
  dos escenas realistas generadas con IA con Manuel de cuerpo entero: sentado en el Eames con la laptop en la pierna y en
  el avión con el celular en el regazo. No eran fotos de la sesión, pero el pantalón se veía igual. Manuel: «hay que
  rehacerlo».
- **Qué se aprendió:** la regla no es de la carpeta de fotos, es de lo que se ve: de la cintura para arriba también
  cuando la imagen es generada. Con el encuadre a la cintura la cara sale al doble de tamaño (420 px contra 179) y el
  parecido medido no empeora (0.41–0.42, igual que sus fotos reales entre sí).
- **Qué cambió:** láminas 01 y 04 rehechas (las anteriores en `_antes-2026-11-12-con-pantalon/` del carrusel);
  `DIRECCION-DE-ARTE.md` § «Fotos de estudio», punto de escenas generadas; prompt del agente diario.

## 11-nov-2026 · De la sesión de estudio solo el recorte sin pantalón (el agente lo enseñaba)
- **Qué pasó:** Manuel: «siempre que vayas a utilizar esas fotos, solo permite que des las fotos después del recorte para
  que no se vean los pantalones». Al revisar, el agente diario cortaba sus 23 recortes «a la cintura» desde
  `03-recortes-png/` (sentado, el pantalón gris asoma arriba de esa línea) y su contexto llevaba las 19 JPG del ciclorama
  como «fondos y momentos». El banco de la skill tenía esas JPG y recortes de cuerpo completo.
- **Qué se aprendió:** la regla del 4-nov estaba escrita en `DIRECCION-DE-ARTE.md`, pero los scripts que arman el banco
  seguían usando la carpeta vieja: una regla que solo vive en la prosa no frena a un pipeline.
- **Qué cambió:** `banco_curado.py` toma `05-sin-pantalon/` (sin la 248, que corta arriba de la barbilla);
  `instalar-mini.sh` ya no copia las JPG de estudio y limpia las viejas; `al_banco_carruseles.py` solo escribe el
  recorte sin pantalón; las 19 JPG y los recortes viejos quedaron en `Carruseles/assets/fotos/_solo-para-recorte-no-usar/`;
  prompts `versionista.md` y `ajuste.md` («tela gris o beige debajo de la camiseta = pantalón: no pasa»);
  `DIRECCION-DE-ARTE.md` § «Fotos de estudio»; candado global `~/.claude/scripts/hooks/fotos-solo-recorte.js`.

## 5-nov-2026 · Cuerpo con diagramas y portada amarillista
- **Qué pasó:** el agente diario entregó el carrusel de Anthropic con tres comparativas de chats seguidas y el de
  noticias con una portada tibia. Manuel pidió las láminas 2-5 «más creativas, con mejor enfoque explicativo, diagramas»
  y el gancho «más amarillista y llamativo».
- **Qué se aprendió:** una comparativa dice qué hacer; un diagrama explica por qué. Y leer la fuente completa evita
  errores: el blog de Anthropic desaconseja dar ejemplos en el manual, así que el cierre dejó de decir «un ejemplo real»
  y pasó a «lo que ya te funcionó» (referencias ricas sí, ejemplos en el prompt no).
- **Qué cambió:** `DIRECCION-DE-ARTE.md` § «Láminas que explican y portadas que frenan»; prompt del agente diario.

## 4-nov-2026 (noche, 3) · Tweets: Pixar con mundos distintos gana a pizarrón
- **Qué pasó:** Manuel pidió las dos versiones del carrusel de tweets (escenas Pixar y Manuel dibujado con pizarrón) y
  que yo eligiera la más cool. Elegí Pixar: cada lámina es otro mundo (calle, carrera en el cielo, fábrica, oficina,
  tienda); el pizarrón repite la misma pared y el mismo pizarrón en las 5, y ya lo usa el de reacciones.
- **Regla:** el pizarrón sirve cuando la idea se dibuja (excusas, conceptos); cuando la frase es una situación, gana
  la escena que la actúa en su propio lugar.

## 4-nov-2026 (noche, 2) · Le encantaron las animaciones; tuits con escena; piel con color
- **Qué pasó:** Manuel: «el primero me encantó de las animaciones» (Manuel dibujado con pizarrón), «lo que pasó la
  última semana igual» (Pixar al mando de logos reales), Canva «más color a la piel», tuits «hay que ver algo cool».
- **Qué cambió:** `DIRECCION-DE-ARTE.md` § «Lo que Manuel corrigió…» puntos 8–10; `componer-recorte.sh` con piel
  cálida; tuits rehechos con una escena Pixar por frase.

## 4-nov-2026 (noche) · Sin glow; Manuel dibujado con pizarrón; logos reales con Manuel al mando
- **Qué pasó:** Manuel: el halo de los recortes «se ve muy chafa, como hecho con Canva»; el de reacciones «más como
  muñequito de Manuel dibujado con pizarrón»; en el de IA «los íconos y marcas reales y cómo Manuel controla eso».
  Le gustó Canva. Programó pastelería (5-nov), WhatsApp (6-nov) e IA (7-nov) a las 17:00.
- **Qué cambió:** `scripts/componer-recorte.sh` (light wrap, sombra, color igualado, sin glow) y
  `DIRECCION-DE-ARTE.md` § «Lo que Manuel corrigió…» puntos 6–7 y § «Fotos de estudio».

## 4-nov-2026 (tarde, 3) · Revisión de los 6 de prueba: punch, fondos, imagen que nombra el tema
- **Qué pasó:** Manuel revisó los 6 (reacciones, pastelería, WhatsApp, IA de la semana, tuits, Canva): reacciones con
  mucho texto y fondos genéricos; WhatsApp sin nada de WhatsApp; Canva poco parecido al original; pastelería sí, con
  más pares y más variedad. «Aprende de todo eso».
- **Qué cambió:** `DIRECCION-DE-ARTE.md` § «Lo que Manuel corrigió al ver 6 carruseles de prueba»; scripts nuevos
  `scripts/integrar-recorte.sh` y `scripts/circulo.sh`; prompt del agente diario.

## 4-nov-2026 (tarde, 2) · Ciclorama nunca; recortes que nacen de algún lado
- **Qué pasó:** los carruseles de prueba usaron fotos de la sesión de estudio con la cortina blanca a sangre (tuits y
  una escena) y recortes que flotaban con el banco y las piernas a la vista. Manuel: «No quiero que NUNCA se vean las
  fotos del ciclorama blanco, solo eran para el recorte» y «que mis fotos entiendas de dónde nace el recorte… edítalas,
  ponles efectos».
- **Qué cambió:** `DIRECCION-DE-ARTE.md` § «Fotos de estudio: solo recortes, y bien integrados»; prompt del agente
  diario; memoria del banco de fotos.

## 4-nov-2026 (tarde) · «Que no todos sean iguales todos los slides»
- **Qué pasó:** de 6 carruseles de prueba (uno por formato del estudio 30k), en 4 todas las láminas tenían la misma
  composición (mismo fondo, mismo recorte en el mismo lugar, misma tarjeta). Manuel: «que no todos sean iguales todos
  los slides, si no es el formato, eso desconecta».
- **Qué se aprendió:** «plantilla fija» es el hilo, no la composición. Se repite solo lo que el formato exige.
- **Qué cambió:** `DIRECCION-DE-ARTE.md` § «Que no todas las láminas se vean iguales», regla 7 en
  `ESTUDIO-30K-VIRALES.md` §9 y el prompt del agente diario (`agente-carruseles/prompts/versionista.md`).

## 4-nov-2026 · Estudio de 50 carruseles de más de 30,000 likes
- **Qué pasó:** Manuel pidió 50 carruseles >30k divididos por formato y temática, y saber dónde usan animación, fotos
  reales, efectos y qué colores y por qué, «para que te autoentrenes». Se barrieron ~170 cuentas con Apify (4.47 USD
  las 68 nuevas), se eligieron 50 (18 del nicho, 32 de cualquier tema) y cinco agentes con visión los fichó con un
  esquema cerrado; los conteos los hace `contar.py`.
- **Qué se aprendió:** arriba de 30k manda la fama (fotos sin texto de NASA, Nike, F1); en el nicho la portada lleva
  gancho escrito (~15 palabras) y texto a la izquierda. El video nunca es adorno: prueba cercanía, escala, reacción o
  voz, casi siempre desde la lámina 2. Los efectos señalan, no adornan (31 de 50 sin efectos). 3D tipo Pixar: 1 de 50;
  el avatar sirve como personaje fijo, la prueba va real. El cambio de paleta marca el giro o la venta.
- **Qué cambió:** `references/ESTUDIO-30K-VIRALES.md` (nuevo), lectura obligada en SKILL.md paso 3, y moldes nuevos en
  el prompt del agente diario (`agente-carruseles/prompts/versionista.md`). Datos en
  `Carruseles/_entrenamiento/estudio-2026-11-04-30k/`. Trampa: hosts viejos del CDN de IG (`*.fna.fbcdn.net`) a veces
  no resuelven; cambiar el host por `scontent.cdninstagram.com` con la misma ruta funciona.

## 3-nov-2026 (noche) · El agente diario pide y recibe recursos reales (plantilla v2)
- **Qué pasó:** el agente de carruseles seguía haciendo texto sobre fotos desenfocadas. Se le dio el mismo
  repertorio que los dos carruseles hechos a mano del día (Gates contra Musk en mundo Pixar con capturas reales;
  «dueño peligroso» con fotos reales y comparativas con chat). Ensayo en el mini: 6 láminas en mundo Pixar
  (escena fija de una panadería de noche, 3 comparativas con chat de ejemplo, lista con el avatar, cierre con el
  avatar), 2 ilustraciones (5.5 créditos), pasó la revisión a la primera; 11 min, 1.77 USD de Claude.
- **Qué se aprendió:** el modelo pide y el pipeline hace: con `recursos.json` el versionista no necesita navegar ni
  generar (sin WebFetch, sin llaves), y la segunda llamada corta («ajuste», ~0.5 USD) que mira recursos y render
  preliminar es la que acomoda posiciones. Lo que no se puede medir no se le deja al gusto del modelo: «ninguna
  lámina de puro texto» y «un solo estilo de Manuel» ahora son reglas de la revisión automática (el fondo
  desenfocado no cuenta como recurso). Un personaje cortado a las rodillas que flota se ve roto: va pegado abajo.
  Un tema de contenido no pide capturas; las capturas entran cuando el tema es noticia o herramienta.
- **Qué cambió:** `agente-carruseles/`: `lib/recursos.py` y `lib/capturar.mjs` (nuevos: URL solo públicas, capturas
  a 2x, Higgsfield cuenta creator con tope de 12 imágenes y 40 créditos al día y caché de prompts),
  `lib/version.py` (layouts v2, revisión nueva, recursos + ajuste), `lib/entrega.py` (empaca capturas, elementos,
  retratos y comparativas), `prompts/versionista.md` (plantilla v2, reglas del 3-nov y formatos del estudio),
  `prompts/ajuste.md` (nuevo), `banco_curado.py` (23 recortes de estudio a la cintura + avatar Pixar al banco del
  mini), `config.json` «recursos», pruebas y README.

## 3-nov-2026 (tarde) · Estudio de 50 carruseles de más de 10,000 likes
- **Qué pasó:** Manuel pidió investigar ~50 carruseles de más de 10k likes para entender por qué pide capturas, muñecos,
  avatares, comparativas y consistencia. Se bajaron 558 carruseles de 105 cuentas grandes (Apify, 4.29 USD), se eligieron
  50 variados de 24 cuentas y cinco agentes con visión llenaron un `analisis.json` por post.
- **Qué se aprendió:** el patrón más fuerte es la plantilla fija donde cambia una sola cosa (eso es la consistencia que
  pide); la prueba es real (fotos, capturas de apps y tuits); portada de una idea visual con ≤ 15 palabras; comparar
  dispara comentarios; el detalle se señala; el cierre entrega algo. Texto a la izquierda en 27 de 50. En 3:4 las
  cuentas grandes rinden igual o mejor que en 4:5.
- **Qué cambió:** `references/ESTUDIO-50-VIRALES.md` (nuevo), plantilla con layout `tuit` (sus frases como tuits sobre
  su foto) y `circulos`, `CAMPOS.md`, `SKILL.md` fase 0, `DIRECCION-DE-ARTE.md` §7 corregido; agente diario:
  `contexto/PLANTILLA.md` y `prompts/versionista.md`.

## 3-nov-2026 · Carruseles con contexto visual, 4:5 y texto alineado
- **Qué pasó:** Manuel revisó los 3 del agente diario: le gustó el tema Gates contra Musk pero no la ejecución
  («textos desalineados», «mal orden de textos» en el cierre, «no me gusta la estética», «los tamaños no son los
  correctos»); la lámina 3 del de «dueño peligroso» con «mucho texto» pedía comparativas, antes/después y ejemplos; y
  exigió capturas reales de internet, muñecos 3D/Pixar, avatar suyo y fotos nuevas «para que la gente tenga contexto».
  Pidió además estudiar ~50 carruseles de más de 10,000 likes y autoentrenar la skill.
- **Qué se aprendió:** en el radar del nicho, 80 % de los carruseles y los 8 que pasaron 10k son 4:5; en 558 carruseles de
  cuentas grandes el 3:4 rinde igual o mejor (DIRECCION-DE-ARTE §7): el tamaño no es causal. Manuel pidió consistencia:
  el carrusel en mundo Pixar no cierra con su foto real, y el sello girado se lee desacomodado. La
  lámina de texto sobre fondo desenfocado es la que Manuel llama «la mitad»: cada lámina necesita un recurso que dé
  contexto. Una escena con un personaje que engaña no debe llevar las referencias del avatar de Manuel.
- **Qué cambió:** plantilla `templates/tematico-fotos/` v2 (4:5, layouts `escena`, `capturas`, `comparativa` con chat
  de ejemplo, `cierre` nuevo, `elementos` y `capturas` en cualquier lámina; la v1 en `_v1-3x4/`), `CAMPOS.md`,
  `references/DIRECCION-DE-ARTE.md` §«Carrusel con contexto visual» y §7, `SKILL.md` (formato 4:5, capturas reales con
  fuente, par avatar + persona real). Agente diario: `agente-carruseles/contexto/PLANTILLA.md`.

## 2-nov-2026 · Remix de un post viral ajeno (Antonelli campeón)
- **Qué pasó:** Manuel mandó dos posts de @f1 (Antonelli de niño con Max y con Lewis; el podio en el que los dos lo
  cargan; 2018 junto a un Mercedes y 2026 encima del suyo) y pidió un carrusel «con las fotos reales» sobre «todo gran
  logro empieza porque alguien te inspiró», con un cierre para etiquetar a quien te inspira. Lo aprobó y se publicó el
  mismo día. Después pidió que la skill sepa «inspirarse de otros carruseles», en una sola skill.
- **Qué se aprendió:** el pasado en foto impresa y el presente a sangre cuentan la historia sin texto; el segundo post
  dio la mejor lámina (antes y después); el sello del podio tapaba la cara del campeón (se bajó junto al titular);
  «ayer» caduca: «el domingo» aguanta la semana; las fotos ajenas van con crédito y con aviso de derechos;
  `referencia.py` con `APIFY_TOKEN` baja el post completo (dueño, likes, láminas) sin abrir navegador.
- **Qué cambió:** `references/REMIX-VIRAL.md` (nuevo), `templates/tematico-fotos/` (plantilla, `render.mjs` y
  `ejemplo.json`; reproduce las láminas publicadas), `SKILL.md` (descripción con disparadores nuevos, §1 y tabla de
  pedidos, versión 1.2).

## 1-nov-2026 (cierre) · Aprobado: el carrusel temático
- **Qué pasó:** la v3 temática (mundo Frankenstein, cuadros del video, miniatura en el cierre, sin plantilla) fue la
  primera que Manuel aprobó: «estos carruseles sí me gustaron», y pidió entender por qué conviene para futuros videos.
- **Qué se aprendió:** un QA de 95 no predijo nada: le gustó la versión que el motor no puede calificar. Lo que le
  gustó es metáfora + identidad + prueba real + hueco hacia el video, sin señales de IA.
- **Qué cambió:** `references/FORMATOS.md` § «Carrusel que lleva a un video: temático (APROBADO)», que remite a
  `clase-a-youtube/references/CARRUSEL-TEMATICO.md`.

## 1-nov-2026 (tarde) · «¿Por qué hacemos carruseles tan feos?»
- **Qué pasó:** Manuel rechazó los colores y el esqueleto del motor (serie, números, paginador, frases al pie: «delatan
  que está hecho con IA»), pidió la lámina del vuelo «mucho más gráfica» con cuadros del video, su cara bien en el
  cierre («el secreto está dentro del video de YouTube») y una portada temática más completa.
- **Qué se aprendió:** sus ilustraciones le gustan; el esqueleto de plantilla no. Para piezas temáticas, plantilla
  propia a sangre (`clase-a-youtube/lanzamiento/carrusel.html`: portada, texto, cuadros, pantallas, video).
- **Qué cambió:** `MI-MARCA.md` §8 (Carruseles), `references/DIRECCION-DE-ARTE.md` § «Lo que delata la plantilla».

## 1-nov-2026 · Carrusel radical que lleva al video de YouTube
- **Qué pasó:** la primera versión (guía de 6 piezas, 10 láminas, QA 95) no le gustó a Manuel: «hazlo más radical y
  viral» y dictó la estructura de 5 láminas; luego pidió el tema «logo de ChatGPT con vida tipo Frankenstein y su
  computadora». Se mandó a Salma por WhatsApp como archivos con el caption.
- **Qué se aprendió:** para llevar a un video gana la noticia en primera persona (asombro → qué es → lo usé → en mi
  negocio → tutorial). El QA bajó a 75 por fórmulas de gancho y la palabra «secreto», pero manda lo que dicta Manuel. El
  marcador `==…==` en un cuerpo que se parte en dos renglones se lee como tachado: usar `**…**`. Un logo negro sobre un
  look oscuro desaparece: invertirlo. Gemini (nano-banana) llegó a su tope gratis: Higgsfield `gpt_image_2_5` en la
  cuenta creator.
- **Qué cambió:** `references/FORMATOS.md` § «Carrusel que lleva a un video». Carrusel en
  `Carruseles/2026-11-01-primer-empleado-ia/` (la v1 en `_v1-guia/`).

## 21-oct-2026 · Actualización general de skills

- Revisión contra el estándar de skills (descripción, tamaño, referencias, portabilidad): la skill ya
  cumplía. En SKILL.md solo cambió §9: cada corrección también se registra aquí.
- `references/AVATARES.md`: matiz al «3D tipo Pixar no funciona». Ese fallo fue con `nano_banana_pro`; el
  19-oct-2026 un personaje 3D estilo animación hecho con `gpt_image_2` (calidad `high`, tres fotos reales
  nítidas como referencia) sí conservó el parecido y quedó aprobado. `gpt_image_2_5` sale con la cara ancha.
- Verificado que `assets/fotos/reales/catalogo.json`, `assets/fotos/soul/` y `assets/img/NN-*.png` son
  rutas de la carpeta de trabajo del usuario o del carrusel (salidas), no archivos que falten en el repo.
- Se crea este archivo para que el ciclo de aprendizaje tenga un registro fijo.

## 2026-11-06 · Réplicas literales y hora de publicar
- Manuel, al mandar 18 links: «generes literal que lo repliques igual pero con los textos en español, con los avatar de mi marca y con mis @». Cuando él manda una referencia y dice «igual» o «literal», se conservan objetos, composición y texto (traducido); no se cambia el tema. Mi primer intento cambió los juguetes por objetos «más de negocio»: no era lo pedido. Con `--image-references` el original y `gpt_image_2_5` sale casi idéntico por 2.75 créditos. Sin marca ajena; cifras viejas se corrigen (arnés y brief en `Carruseles/_referencias-manuel/`).
- Un carrusel programado a las 17:00 lo frenó el espaciado de 180 min: Repurpose sube reels a las 16:10–16:53 y otro a las 17:37. La hora de carrusel de @manueldeleonmjr es 12:50, uno por día. `programar.sh` ya reintenta cada 30 min y avisa si no salió.

## 2026-11-06 · Tablero de revisión de réplicas
Manuel pidió marcar en una sola pantalla qué se queda, qué se revisa y qué cambia. Quedó en `Carruseles/_referencias-manuel/_harness/tablero/` (`python3 servidor.py`, http://127.0.0.1:8742): lee `catalogo.json`, guarda en `datos/estado.json` y cada «Mandar a Claude» escribe `datos/ronda-N.json` y `datos/senal`. Al aplicar una ronda: poner en `estado.json` el texto `corregido` de cada pieza y volver a dejarla sin marcar, para que se revise otra vez.

## 2026-11-06 · Correcciones de Manuel a las réplicas (ronda 1)
- **Recorte (otra vez):** en la pirámide se le veía el pantalón porque el recorte siguió de largo. Antes de usar una foto del banco, leer su corte en `catalogo/encuadres.json` (`planos`, `lineas_png`, y si `ok` es falso no se corta ahí) y cortar en una línea válida, con el borde escondido en el borde de la lámina. Nada de cadera, piernas ni banco.
- **Captura real:** un cierre de «sígueme» lleva captura real del perfil de Instagram, no tarjeta dibujada. Se saca con Playwright en vista de iPhone, sin sesión (`instagram.com/manueldeleonmjr`), recortada al encabezado.
- **Arroba siempre:** aunque el original no lo traiga, toda pieza lleva @manueldeleonmjr, en pequeño si es meme o lámina única.
- **Ícono con el nombre:** si una lámina nombra una app, va su logo real al lado.
- **CTA por palabra:** carrusel que recomienda recursos o sistemas cierra con palabra clave (SEIS, PLAYLIST) y no con «sígueme». Sin automatización conectada no se programa.
- **Una sola lámina:** `ig carrusel` exige 2; una pieza de 1 imagen se publica con `ig post`.
- **Generar con Manuel de molde (r14, 6-nov):** `gpt_image_2_5` le ensancha la quijada y lo envejece. Una segunda pasada que pida solo adelgazar la cara lo corrige; los ojos siguen saliendo algo más chicos. Medir parecido contra fotos reales y que Manuel lo vea.
