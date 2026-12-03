# Estudio del radar (dic-2026): qué hacen los carruseles que ganan en el nicho

> Evidencia de `PROTOCOLO-VIRAL.md` §16. Datos públicos (likes y comentarios) de 28 cuentas de IA, negocio y
> tecnología que sigue el radar del agente diario del autor, del 11-nov al 2-dic-2026. Es correlación: guardados y
> compartidos ajenos no son públicos (§8).

Análisis de solo lectura de lo que ya había bajado el radar (sin gastar en el actor de Apify ni publicar nada).

**En una línea:** en este nicho cada cuenta usa siempre la misma plantilla, así que el diseño no separa al carrusel
de 20x del de 1x. Lo que lo separa es el **ángulo**: un recurso gratis de alguien conocido, un caso de IA contado con
capturas reales o una cifra con giro ganan; la noticia plana del tema de moda se queda en la mediana.

## 1. Datos y método

- **Entrada:** 14 `radar.json` (11-nov y 20-nov→2-dic; del 12 al 19-nov solo hay carpeta `entrega`), 8,554 lecturas crudas de 51 cuentas configuradas (40 de nicho + 11 gigantes). Deduplicado por `shortCode`, quedándose con la lectura de más likes: 1,824 posts únicos, de ellos 771 carruseles (`type = Sidecar`).
- **Ventana:** carruseles publicados desde el 1-oct-2026 y no fijados: 746. Con likes visibles: 502. Con ≥24 h de vida en la última lectura: 501.
- **Válidos para el múltiplo:** mediana de la cuenta calculada con ≥5 posts y ≥300 likes ajustados: **395 carruseles de 28 cuentas**. La mediana de cada cuenta es la de sus carruseles si tiene 3 o más; si no, la de todo lo que publicó (mismo criterio que `lib/radar.py`), con likes ajustados por edad.
- **Imágenes:** 16 del top 40 salen de `c*/_referencia` (portada, láminas 2-3 y la última, copiadas por rsync); 10 se bajaron de la URL del CDN de Instagram que trae la lectura del 2-dic y que seguía vigente (sin Apify); 14 no tienen imagen. De la mediana se vieron 35 portadas por la misma vía.
- **Codificación manual** (tipo de contenido, palabras y estilo de portada, cara, cierre): top 40, top 20 por likes y los 89 de la mediana. Idioma por palabras del caption y mayoría de la cuenta. Hora en CDMX (UTC−6).

**Cómo leer el múltiplo.** Likes del carrusel (ajustados por edad) ÷ mediana de likes de su propia cuenta en el radar.
1.0x = un carrusel normal de esa cuenta. No hay seguidores en los datos (el actor de Apify no los trae y el código
del radar no los guarda), así que no se calcula engagement por seguidor.

**Ajuste por edad.** Medido en el propio radar, con carruseles leídos varias veces y al menos 6 días de vida: a las
<24 h un post tiene el 59 % de sus likes finales; a 1 día el 78 %, a 2 el 85 %, a 3 el 89 %, a 4 el 92 %, a 6 el
96 % y a 13 el 99 %. Se dividieron los likes entre esa fracción y se excluyeron los leídos con menos de 24 h.
**Para medir los nuestros contra este benchmark, comparar a la misma edad (72 h y 7 días).**

**Grupo de contraste («la mediana»).** Los 89 carruseles válidos con múltiplo entre 0.80x y 1.25x. Contra ellos se
comparan los 40 mejores.

## 2. Los 40 mejores por múltiplo sobre la mediana de su cuenta

Filtros: likes visibles, ≥24 h de vida, ≥300 likes ajustados y mediana de cuenta calculada con ≥5 posts. 18 cuentas
distintas; concentración: projetomilhao 6, artificialmente.ia 5, ana.cosmica 5, tech.unicorn 4. «Tipo» es
codificación manual (portada, láminas y caption). c/l = comentarios ÷ likes.

| # | Cuenta | Múltiplo | Likes | Coment. | c/l | Lám. | Idioma | Fecha | Tipo | Link | Primera línea del caption |
|---:|---|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | hechoconia | **21.1x** | 1,408 | 398 | 0.283 | 8 | ES | 2026-11-17 | recurso gratuito * | [post](https://www.instagram.com/p/Df0vVb3Drxb/) | Gta6 |
| 2 | artificialmente.ia | **20.9x** | 25,147 | 1,385 | 0.055 | 3 | ES | 2026-11-22 | recurso gratuito | [post](https://www.instagram.com/p/DgDyujQGMa7/) | 🤖 El creador de Claude Code comparte gratis sus conocimientos para aprovechar mejor la int |
| 3 | artificialmente.ia | **20.4x** | 25,691 | 1,384 | 0.054 | 15 | ES | 2026-11-23 | historia/caso | [post](https://www.instagram.com/p/DgGYHpAGBNk/) | 😭 Un hombre decidió poner a prueba la paciencia de Gemini haciéndole una pregunta aparente |
| 4 | awakpenn | **14.2x** | 927 | 419 | 0.452 | 11 | EN | 2026-11-17 | lista de herramientas | [post](https://www.instagram.com/p/Df2EYlCiDx8/) | Comment ‘Guide’ and I’ll send the my full list of AI businesses you can start in 2027 |
| 5 | ana.cosmica | **13.0x** | 2,653 | 59 | 0.022 | 8 | ES | 2026-12-01 | historia/caso | [post](https://www.instagram.com/p/Dgao1WtkrVB/) | Mi segunda maestría😍. La que me hizo recordar que el mundo es mucho más que el Derecho y q |
| 6 | tech.unicorn | **12.8x** | 9,387 | 108 | 0.011 | 7 | EN | 2026-10-30 | meme/humor * | [post](https://www.instagram.com/p/DfHuJzxm9uf/) | #5 lol😭 which one are you? Follow @tech.unicorn 🦄 👇I’m the last one ofc… but made the firs |
| 7 | ana.cosmica | **11.0x** | 3,575 | 614 | 0.172 | 11 | ES | 2026-11-26 | tutorial paso a paso | [post](https://www.instagram.com/p/DgN_kPIEgWc/) | Comenta CARTA y te mando la checklist + el prompt para revisar tu carta de motivación 💌 |
| 8 | theartificialintelligence | **8.9x** | 8,088 | 393 | 0.049 | 2 | EN | 2026-11-27 | noticia | [post](https://www.instagram.com/p/DgQVjy6DcbM/) | Imagine what he could do if they stopped fighting him on every permit. |
| 9 | ana.cosmica | **7.9x** | 2,636 | 919 | 0.349 | 8 | ES | 2026-11-04 | recurso gratuito * | [post](https://www.instagram.com/p/DfUcM2KoKBL/) | Comenta BECAS y te mando las fichas en BecaRuta, o comenta RETO si no sabes por dónde empe |
| 10 | projetomilhao | **7.8x** | 48,988 | 6,068 | 0.124 | 13 | PT | 2026-12-01 | historia/caso | [post](https://www.instagram.com/p/DgbJzFmEWV0/) | Depois de 34 anos de casamento, minha mãe foi embora. Não levou móveis, não pediu nada e d |
| 11 | theartificialintelligence | **7.3x** | 5,870 | 253 | 0.043 | 3 | EN | 2026-12-01 | noticia | [post](https://www.instagram.com/p/DgZFaUIDdqa/) | Philipp Emanuel Weidmann, the German developer known as p-e-w and the creator of the open- |
| 12 | sergioprompts | **6.4x** | 4,588 | 118 | 0.026 | 7 | ES | 2026-11-19 | noticia | [post](https://www.instagram.com/p/Df8S-Tqmvl2/) | Ashton Kutcher podría haber hecho una de las inversiones en inteligencia artificial más ex |
| 13 | sergioprompts | **6.1x** | 4,219 | 37 | 0.009 | 10 | ES | 2026-11-19 | noticia * | [post](https://www.instagram.com/p/Df7kHh1GsVX/) | Anthropic, la empresa que creó Claude, ha salido hoy a bolsa en el Nasdaq con el símbolo A |
| 14 | tech.unicorn | **5.8x** | 3,444 | 93 | 0.027 | 9 | EN | 2026-12-01 | meme/humor | [post](https://www.instagram.com/p/DgYwhEYkTj-/) | how long was yours? 👀 I used my CS degree to do math on your situationship. you’re welcome |
| 15 | jonhernandezia | **5.6x** | 991 | 20 | 0.020 | 2 | ES | 2026-10-28 | opinión | [post](https://www.instagram.com/p/DfCwVU6DLMu/) | Como ya os comenté ayer, estuve en Infobae hablando con Opy Morales sobre inteligencia art |
| 16 | julih_strategy | **5.5x** | 664 | 7 | 0.011 | 6 | ES | 2026-11-07 | noticia | [post](https://www.instagram.com/p/DfdX3n-HY0U/) | Hoy TODO lo hecho por personas es el nuevo lujo, y Prada lo entendió. Así que lanzó su cam |
| 17 | hechoconia | **5.0x** | 327 | 18 | 0.055 | 18 | PT | 2026-11-25 | recurso gratuito | [post](https://www.instagram.com/p/DgKxwksEcgQ/) |  |
| 18 | titanesempresarios | **4.7x** | 9,915 | 183 | 0.018 | 8 | ES | 2026-11-14 | cita/reflexión * | [post](https://www.instagram.com/p/DfvYUJpleuS/) | La vida te va enseñando lecciones que ningún examen podría evaluar. Aprendes que estar rod |
| 19 | projetomilhao | **4.7x** | 38,901 | 3,408 | 0.088 | 13 | PT | 2026-11-20 | historia/caso * | [post](https://www.instagram.com/p/Df9jD8rkS8x/) | Cássia Eller não viveu para seguir padrões. Sua trajetória foi movida por uma intensidade  |
| 20 | titanesempresarios | **4.7x** | 8,026 | 1,564 | 0.195 | 12 | ES | 2026-11-30 | tutorial paso a paso | [post](https://www.instagram.com/p/DgYn_QqlVQe/) | Imagina mirar una fotografía de tu pasado y darte cuenta de que ya no reconoces a la perso |
| 21 | sineadbovell | **4.5x** | 8,593 | 752 | 0.087 | 7 | EN | 2026-10-26 | opinión | [post](https://www.instagram.com/p/De-JavDlDXy/) | We are entering an era that will reward systems thinking. |
| 22 | sergioprompts | **4.5x** | 2,741 | 21 | 0.008 | 14 | ES | 2026-11-09 | noticia | [post](https://www.instagram.com/p/DfhbUkzgsU2/) | Desliza ⬅️ para ponerte al día con lo más importante de la IA esta semana. |
| 23 | claudeai | **4.4x** | 39,182 | 481 | 0.012 | 6 | EN | 2026-11-10 | comparación | [post](https://www.instagram.com/p/DfkQCmCoH68/) | Here’s how to choose between the available Claude models. |
| 24 | tech.unicorn | **4.3x** | 3,149 | 43 | 0.014 | 6 | EN | 2026-11-04 | meme/humor * | [post](https://www.instagram.com/p/DfU0w8yDMas/) | This is the bedtime story I’ll read my kids 💀 |
| 25 | projetomilhao | **4.1x** | 34,313 | 4,165 | 0.121 | 9 | PT | 2026-11-22 | recurso gratuito | [post](https://www.instagram.com/p/DgDwdYWmjMk/) | A maioria das pessoas passa horas consumindo informação todos os dias, mas reserva pouquís |
| 26 | cerebrodigital.ia | **4.0x** | 531 | 3 | 0.006 | 11 | ES | 2026-10-28 | lista de herramientas | [post](https://www.instagram.com/p/DfDBpx1DIeN/) | 9 IA chinas que puedes probar gratis. Guárdalo para probarlas con calma. |
| 27 | titanesempresarios | **3.9x** | 7,740 | 359 | 0.046 | 10 | ES | 2026-11-25 | cita/reflexión | [post](https://www.instagram.com/p/DgLwJaJlT4b/) | No permitas que todo lo que ocurre en el exterior encuentre espacio dentro de ti. |
| 28 | odanilogato | **3.8x** | 1,516 | 691 | 0.456 | 10 | PT | 2026-11-06 | tutorial paso a paso * | [post](https://www.instagram.com/p/DfZy65claeM/) | Hackearam o sistema que ele fez com IA. E bastaram três perguntas pra eu descobrir o motiv |
| 29 | artificialmente.ia | **3.8x** | 4,132 | 139 | 0.034 | 7 | ES | 2026-11-18 | historia/caso | [post](https://www.instagram.com/p/Df5lU4bmJz8/) | 🤖😭 Claude se negó a contar hasta 100,000, pero cambió de opinión cuando un usuario amenazó |
| 30 | anshmehra.in | **3.6x** | 2,031 | 15 | 0.007 | 7 | EN | 2026-11-03 | opinión * | [post](https://www.instagram.com/p/DfRSnuviTTq/) | Thoughts on how new education policies should integrate AI in the syllabus of school and c |
| 31 | ingenia.ai | **3.6x** | 23,118 | 1,515 | 0.066 | 16 | ES | 2026-11-24 | historia/caso | [post](https://www.instagram.com/p/DgH-FOwIaFM/) | 🤖 Gemini se burla de un usuario por preguntarle una suma básica |
| 32 | ana.cosmica | **3.6x** | 1,068 | 419 | 0.392 | 8 | ES | 2026-11-09 | recurso gratuito * | [post](https://www.instagram.com/p/DfgANzBm8aZ/) | ¿Y si estudiar afuera no tuviera que significar dejar de trabajar? 💼✈️ |
| 33 | projetomilhao | **3.6x** | 22,462 | 1,338 | 0.060 | 12 | PT | 2026-11-20 | cita/reflexión * | [post](https://www.instagram.com/p/Df97OdIEQ1n/) | 🌿 O que é ser saudável para você? Pode ser que a primeira resposta seja comer bem ou fazer |
| 34 | projetomilhao | **3.5x** | 29,526 | 2,672 | 0.090 | 17 | PT | 2026-11-27 | cita/reflexión | [post](https://www.instagram.com/p/DgQgFHfD9gj/) | 14 imagens que podem mudar a forma como você enxerga a vida. |
| 35 | ana.cosmica | **3.3x** | 1,077 | 72 | 0.067 | 6 | ES | 2026-11-05 | opinión * | [post](https://www.instagram.com/p/DfXEXvAIGQq/) | Por cierto, se puede hacer las dos cosas🫶 |
| 36 | artificialmente.ia | **3.3x** | 3,623 | 112 | 0.031 | 9 | ES | 2026-11-19 | comparación | [post](https://www.instagram.com/p/Df7R8gVlWXn/) | 🎮🔥 ¿Qué tanto cambia GTA VI dependiendo de la consola? Desliza ⬅️ para descubrir las difer |
| 37 | projetomilhao | **3.2x** | 26,714 | 9,102 | 0.341 | 12 | PT | 2026-11-24 | tutorial paso a paso | [post](https://www.instagram.com/p/DgIF9g9keHo/) | 🧠 A confusão entre a Psicologia e a Psiquiatria frequentemente atrasa a busca pelo suporte |
| 38 | artificialmente.ia | **3.2x** | 3,977 | 49 | 0.012 | 19 | ES | 2026-11-24 | meme/humor | [post](https://www.instagram.com/p/DgIa_6TFXBl/) | Desliza ⬅️ para ver las mejores reacciones de internet a uno de los regresos más inesperad |
| 39 | tech.unicorn | **3.1x** | 2,185 | 97 | 0.044 | 8 | EN | 2026-11-05 | historia/caso * | [post](https://www.instagram.com/p/DfXslDSDDvJ/) | Before Google hired me, I was a professional clown. At 17 I built a clown business. Everyo |
| 40 | marketingmaverick.in | **3.0x** | 4,631 | 421 | 0.091 | 3 | EN | 2026-11-09 | noticia * | [post](https://www.instagram.com/p/DfhCeMCo_hy/) | Reliance Expands Independence Biscuits with 28 New SKUs. |

\* Sin imagen (URL del CDN vencida y fuera de `_referencia`): tipo inferido por el caption y el alt automático de Instagram.

## 3. Los 20 con más likes absolutos

Sin filtro de múltiplo. El tamaño de la cuenta manda: 13 de 20 son de projetomilhao (portugués, mediana de 10,488
likes) y 4 de claudeai. En español solo entran artificialmente.ia (2) e ingenia.ai (1), los tres casos de IA o
recurso gratis. 9 de 20 son historias (emocionales, biografías o casos de IA).

| # | Cuenta | Likes | Coment. | c/l | Lám. | Idioma | Fecha | Múltiplo | Tipo | Link | Primera línea del caption |
|---:|---|---:|---:|---:|---:|---|---|---:|---|---|---|
| 1 | projetomilhao | **48,988** | 6,068 | 0.124 | 13 | PT | 2026-12-01 | 7.8x | historia/caso | [post](https://www.instagram.com/p/DgbJzFmEWV0/) | Depois de 34 anos de casamento, minha mãe foi embora. Não levou móveis, não pediu nada e d |
| 2 | claudeai | **39,182** | 481 | 0.012 | 6 | EN | 2026-11-10 | 4.4x | comparación | [post](https://www.instagram.com/p/DfkQCmCoH68/) | Here’s how to choose between the available Claude models. |
| 3 | projetomilhao | **38,901** | 3,408 | 0.088 | 13 | PT | 2026-11-20 | 4.7x | historia/caso | [post](https://www.instagram.com/p/Df9jD8rkS8x/) | Cássia Eller não viveu para seguir padrões. Sua trajetória foi movida por uma intensidade  |
| 4 | projetomilhao | **34,313** | 4,165 | 0.121 | 9 | PT | 2026-11-22 | 4.1x | recurso gratuito | [post](https://www.instagram.com/p/DgDwdYWmjMk/) | A maioria das pessoas passa horas consumindo informação todos os dias, mas reserva pouquís |
| 5 | projetomilhao | **29,526** | 2,672 | 0.090 | 17 | PT | 2026-11-27 | 3.5x | cita/reflexión | [post](https://www.instagram.com/p/DgQgFHfD9gj/) | 14 imagens que podem mudar a forma como você enxerga a vida. |
| 6 | projetomilhao | **26,714** | 9,102 | 0.341 | 12 | PT | 2026-11-24 | 3.2x | tutorial paso a paso | [post](https://www.instagram.com/p/DgIF9g9keHo/) | 🧠 A confusão entre a Psicologia e a Psiquiatria frequentemente atrasa a busca pelo suporte |
| 7 | artificialmente.ia | **25,691** | 1,384 | 0.054 | 15 | ES | 2026-11-23 | 20.4x | historia/caso | [post](https://www.instagram.com/p/DgGYHpAGBNk/) | 😭 Un hombre decidió poner a prueba la paciencia de Gemini haciéndole una pregunta aparente |
| 8 | projetomilhao | **25,494** | 1,297 | 0.051 | 12 | PT | 2026-11-21 | 2.8x | tutorial paso a paso | [post](https://www.instagram.com/p/DgAInkpkToR/) | Há indivíduos que, embora respirem e interajam normalmente, carregam a convicção plena de  |
| 9 | artificialmente.ia | **25,147** | 1,385 | 0.055 | 3 | ES | 2026-11-22 | 20.9x | recurso gratuito | [post](https://www.instagram.com/p/DgDyujQGMa7/) | 🤖 El creador de Claude Code comparte gratis sus conocimientos para aprovechar mejor la int |
| 10 | ingenia.ai | **23,118** | 1,515 | 0.066 | 16 | ES | 2026-11-24 | 3.6x | historia/caso | [post](https://www.instagram.com/p/DgH-FOwIaFM/) | 🤖 Gemini se burla de un usuario por preguntarle una suma básica |
| 11 | projetomilhao | **22,462** | 1,338 | 0.060 | 12 | PT | 2026-11-20 | 3.6x | cita/reflexión | [post](https://www.instagram.com/p/Df97OdIEQ1n/) | 🌿 O que é ser saudável para você? Pode ser que a primeira resposta seja comer bem ou fazer |
| 12 | projetomilhao | **21,952** | 1,025 | 0.047 | 18 | PT | 2026-11-21 | 2.6x | historia/caso | [post](https://www.instagram.com/p/DgAqy6Kms6q/) | Durante três anos, Dona Brandt estava lá às três da tarde. Vinte e seis anos depois, chego |
| 13 | projetomilhao | **21,641** | 1,923 | 0.089 | 12 | PT | 2026-11-22 | 2.6x | historia/caso | [post](https://www.instagram.com/p/DgBfy1EkZHz/) | Samara Felippo descreveu a dor de encontrar a filha refazendo um trabalho depois que coleg |
| 14 | projetomilhao | **21,231** | 220 | 0.010 | 16 | PT | 2026-11-19 | 2.5x | historia/caso | [post](https://www.instagram.com/p/Df7eb9TEcPk/) | Dez minutos pareciam pouco para quem estava observando. Para aquele pai, eram mais uma opo |
| 15 | projetomilhao | **20,070** | 1,618 | 0.081 | 12 | PT | 2026-11-20 | 2.4x | historia/caso | [post](https://www.instagram.com/p/Df-pVzkmqbi/) | Quando a porta do quarto de hotel se abriu, Bless chamou Títi pelo nome: “Chissomo!”. |
| 16 | projetomilhao | **17,616** | 1,444 | 0.082 | 13 | PT | 2026-11-22 | 2.1x | cita/reflexión | [post](https://www.instagram.com/p/DgC_8JSkf3v/) | O mundo não te trata apenas pelo que você é. Ele também te trata pelo que você transmite. |
| 17 | claudeai | **17,168** | 200 | 0.012 | 10 | EN | 2026-11-09 | 1.9x | noticia | [post](https://www.instagram.com/p/DfiP3EooCmv/) | Building a 3D cell from code, monitoring solar power on an off-grid farm, and working out  |
| 18 | claudeai | **16,865** | 189 | 0.011 | 2 | EN | 2026-11-04 | 1.9x | noticia | [post](https://www.instagram.com/p/DfVIxvCEbm3/) | We removed over 80% of Claude Code’s system prompt for more advanced models, with no measu |
| 19 | projetomilhao | **16,666** | 1,020 | 0.061 | 18 | PT | 2026-11-28 | 2.0x | historia/caso | [post](https://www.instagram.com/p/DgTaDwBEQdB/) | Ela descobriu que tinha ficado de fora de uma viagem do mesmo jeito que qualquer desconhec |
| 20 | claudeai | **15,982** | 330 | 0.021 | 13 | EN | 2026-11-17 | 1.8x | noticia | [post](https://www.instagram.com/p/Df2PO99ICGy/) | A new Fable model, a new way to work with Claude, and the answers to your next personal fi |

## 4. Patrones con conteos

Top 40 contra los 89 de la mediana y contra el universo de 395 válidos. Las filas marcadas «vista» salen de las
portadas que se pudieron abrir: 26 del top 40 y 35 de la mediana.

| Rasgo | Top 40 | Mediana (89) | Universo (395) |
|---|---:|---:|---:|
| **Tipo de contenido** (manual) | | | |
| — noticia | 7 (18 %) | 45 (51 %) | — |
| — historia/caso | 7 (18 %) | 7 (8 %) | — |
| — recurso gratuito | 6 (15 %) | 5 (6 %) | — |
| — lista de herramientas | 2 (5 %) | 0 (0 %) | — |
| — tutorial paso a paso | 4 (10 %) | 10 (11 %) | — |
| — comparación | 2 (5 %) | 1 (1 %) | — |
| — opinión | 4 (10 %) | 1 (1 %) | — |
| — meme/humor | 4 (10 %) | 5 (6 %) | — |
| — cita/reflexión | 4 (10 %) | 7 (8 %) | — |
| — foto-dump de evento | 0 (0 %) | 7 (8 %) | — |
| — promoción | 0 (0 %) | 1 (1 %) | — |
| — de ellos, caso viral de IA con capturas de chat | 3 (8 %) | 0 (0 %) | — |
| **Láminas** | | | |
| — 2 a 3 | 5 (12 %) | 12 (13 %) | 56 (14 %) |
| — 4 a 6 | 4 (10 %) | 17 (19 %) | 79 (20 %) |
| — 7 a 9 | 14 (35 %) | 28 (31 %) | 91 (23 %) |
| — 10 a 12 | 9 (22 %) | 19 (21 %) | 84 (21 %) |
| — 13 a 20 | 8 (20 %) | 13 (15 %) | 85 (22 %) |
| — mediana | 8.5 | 8 | 9 |
| **Idioma** | | | |
| — ES | 21 (52 %) | 33 (37 %) | 138 (35 %) |
| — EN | 11 (28 %) | 41 (46 %) | 158 (40 %) |
| — PT | 8 (20 %) | 15 (17 %) | 99 (25 %) |
| **Palabras en portada** (vista; con texto) | 25 | 31 | — |
| — mediana | 16 | 16 | — |
| — 9 o menos | 5 (20 %) | 1 (3 %) | — |
| — 10 a 20 | 13 (52 %) | 20 (65 %) | — |
| — 21 a 25 | 5 (20 %) | 3 (10 %) | — |
| — más de 25 | 2 (8 %) | 7 (23 %) | — |
| Cifra en la portada (vista; con texto) | 12 (48 %) | 19 (61 %) | — |
| Cara o persona en la portada (vista) | 21 (81 %) | 26 (74 %) | — |
| Persona en portada según el alt de Instagram | 8 (20 %) | 19 (21 %) | 107 (27 %) |
| **Estilo visual de portada** (vista) | 26 | 35 | — |
| — noticia (foto + negro + titular condensado) | 16 (62 %) | 22 (63 %) | — |
| — foto sin texto | 1 (4 %) | 4 (11 %) | — |
| — foto del creador + texto | 2 (8 %) | 1 (3 %) | — |
| — plantilla diseñada / infografía editorial | 2 (8 %) | 3 (9 %) | — |
| — texto puro | 1 (4 %) | 2 (6 %) | — |
| — captura de prensa | 1 (4 %) | 0 (0 %) | — |
| — ilustración / cómic | 1 (4 %) | 1 (3 %) | — |
| — foto o fotograma + texto o cita | 2 (8 %) | 1 (3 %) | — |
| — collage | 0 (0 %) | 1 (3 %) | — |
| Captura de tuit en portada (alt de Instagram) | 3 (8 %) | 5 (6 %) | 27 (7 %) |
| Portada en video | 5 (12 %) | 26 (29 %) | 81 (21 %) |
| Alguna lámina en video | 6 (15 %) | 31 (35 %) | 113 (29 %) |
| **CTA del caption** | | | |
| — «comenta PALABRA» | 11 (28 %) | 15 (17 %) | 53 (13 %) |
| — pide comentar (cualquier forma) | 13 (32 %) | 15 (17 %) | 56 (14 %) |
| — guarda | 4 (10 %) | 5 (6 %) | 29 (7 %) |
| — comparte / envía / etiqueta | 4 (10 %) | 3 (3 %) | 21 (5 %) |
| — sigue | 14 (35 %) | 28 (31 %) | 149 (38 %) |
| — link en bio | 1 (2 %) | 1 (1 %) | 4 (1 %) |
| — DM / mensaje | 7 (18 %) | 15 (17 %) | 98 (25 %) |
| — ningún CTA en el caption | 16 (40 %) | 52 (58 %) | 193 (49 %) |
| **Caption** | | | |
| — largo mediano (caracteres) | 867 | 882 | 883 |
| — más de 1,000 caracteres | 16 (40 %) | 33 (37 %) | 154 (39 %) |
| — menos de 150 caracteres | 5 (12 %) | 8 (9 %) | 44 (11 %) |
| — primera línea con pregunta | 6 (15 %) | 7 (8 %) | 31 (8 %) |
| — sin hashtags | 21 (52 %) | 58 (65 %) | 265 (67 %) |
| — comentarios/likes (mediana) | 0.051 | 0.026 | 0.028 |
| — comentarios/likes ≥ 0.10 | 10 (25 %) | 14 (16 %) | 75 (19 %) |
| **Publicación (hora de CDMX)** | | | |
| — 00-08 h | 14 (35 %) | 34 (38 %) | 160 (41 %) |
| — 09-14 h | 11 (28 %) | 36 (40 %) | 130 (33 %) |
| — 15-17 h | 11 (28 %) | 10 (11 %) | 66 (17 %) |
| — 18-23 h | 4 (10 %) | 9 (10 %) | 39 (10 %) |
| — lunes | 8 (20 %) | 20 (22 %) | 72 (18 %) |
| — martes | 8 (20 %) | 15 (17 %) | 73 (18 %) |
| — miércoles | 7 (18 %) | 14 (16 %) | 65 (16 %) |
| — jueves | 6 (15 %) | 15 (17 %) | 58 (15 %) |
| — viernes | 6 (15 %) | 10 (11 %) | 50 (13 %) |
| — sábado | 2 (5 %) | 8 (9 %) | 40 (10 %) |
| — domingo | 3 (8 %) | 7 (8 %) | 37 (9 %) |

**Lectura rápida:**

- El top se reparte en tipos; la mediana es **noticia** (51 %). Lo que más se sobrerrepresenta arriba: recurso
  gratuito + lista de herramientas (20 % contra 6 %), historia/caso (18 % contra 8 %), opinión (10 % contra 1 %).
- **Mismo diseño arriba y en medio:** la plantilla «noticia» está en el 62 % de las portadas ganadoras y en el 63 % de
  la mediana; la cara, en 81 % contra 74 %; la cifra, en 48 % contra 61 %.
- **Largo de portada:** la mediana es 16 palabras en los dos grupos. Lo que cambia son los extremos.
- **Comentarios:** el top tiene más comentarios por like (0.051 contra 0.026), y casi todo eso viene de la palabra
  clave específica (§6, hallazgo 6).
- **CTA dentro de la lámina:** projetomilhao y titanesempresarios piden la palabra clave en la última lámina («Comenta
  CAMBIO / MAPA / PROGRESSO»), no en el caption. El conteo por caption de la tabla no los ve.
- **CTA del caption:** el top lleva más llamados a comentar (32 % contra 17 %) y menos captions sin CTA (40 % contra
  58 %), pero 5 de los 11 «comenta PALABRA» del top son el «Comenta IA» fijo de artificialmente.ia, y el múltiplo
  mediano con palabra clave es 1.0x: es efecto de cuenta más que del CTA.
- **Hora:** 15-17 h de CDMX concentra el 28 % del top contra el 11 % de la mediana (hallazgo 15).
- **Idioma:** en el universo, el español tiene más carruseles de ≥2x (28 % de 137) que el inglés (18 % de 160) y el
  portugués (15 % de 98). Las cuentas en español son más chicas y más irregulares.

## 5. Análisis visual: las 12 mejores portadas con imagen y sus láminas internas

Son los 12 primeros del top 40 que tienen imagen (se saltan el #1 hechoconia, el #6 tech.unicorn y el #9 ana.cosmica,
porque sus URL del CDN ya vencieron). Las medidas son aproximadas, tomadas de la imagen a 1080 px de ancho.

| # | Post | Portada: tipografía, jerarquía y texto | Color y foto | «Desliza» | Láminas internas y ritmo | Cierre |
|---|---|---|---|---|---|---|
| 2 | artificialmente.ia · 20.9x · 3 lám. | Condensada negra en mayúsculas tipo Bebas Neue, blanca, centrada, 4 líneas de ~70 px; **21 palabras**; avatar de la cuenta sobre un filete gris como firma | Foto real del creador (Boris Cherny) en el escenario, a sangre en los 2/3 de arriba y fundida a negro; logo de Claude en círculo naranja | «DESLIZA PARA VER MÁS →» gris, pequeño | L2: muro de texto Arial blanco (~110 palabras) con lista en «>» + link + fotograma del video en marco redondeado | Tarjeta de perfil «Nunca volverás a ver esta página a menos que nos sigas» con 3 manitas 👆 |
| 3 | artificialmente.ia · 20.4x · 15 lám. | La misma plantilla; **23 palabras** que narran una escena («…hasta que la IA pierde la paciencia») | Cara-meme (gesto de rabia) al centro + logos de Gemini y KFC en círculos blancos | Igual | 14 capturas reales del chat de Gemini, una pregunta por lámina; cero diseño propio; el absurdo crece | Capturas hasta el final (cierre no descargado) |
| 4 | awakpenn · 14.2x · 11 lám. | Geométrica extra bold morada a ~180 px («9 AI Businesses»), subtítulo regular negro con «forever» subrayado a mano; **8 palabras**; folio «01» y @ arriba | Fondo blanco con retícula fina; estatua 3D con lentes de dólar sobre billetes y un círculo morado | No (el folio «01» anuncia serie) | Molde fijo: folio, título morado, 4 íconos 2×2 con descripción, captura real (YouTube, copy.ai) en marco morado | «Love this? Comment Guide…» + personaje 3D señalando + «Follow for more» |
| 5 | ana.cosmica · 13.0x · 8 lám. | Sin texto (**0 palabras**) | Fotos reales de su graduación, la última en blanco y negro | No | Foto-dump de un logro; la historia va en el caption (gratitud, Latinoamérica) | Foto |
| 7 | ana.cosmica · 11.0x · 11 lám. | Mezcla de manuscrita blanca y condensada de contorno («CERO», «BECA» en rojo); **15 palabras** en 3 bloques | Foto suya de cuerpo entero frente a una ciudad; asterisco rojo como acento | No | Fondo azul gris plano con etiqueta tipo sticker «LO QUE VEO CADA AÑO», 2 tarjetas blancas (carta de todos contra carta que gana), foto en podio «+5 AÑOS / +10.000 personas» | «TU CARTA es tu HISTORIA» + caja de texto; palabra CARTA en el caption |
| 8 | theartificialintelligence · 8.9x · 2 lám. | Condensada negra en mayúsculas, verde lima con el remate en rojo («83 DAYS APART»); **12 palabras** | Dos fotos aéreas en split con píldoras de fecha «SEP 4 / NOV 26» | No | L2: texto blanco sobre negro (~70 palabras) con comparaciones (Empire State: 410 días) + las mismas fotos | El dato y las fotos |
| 10 | projetomilhao · 7.8x · 13 lám. · 48,988 likes | Geométrica bold en mayúsculas blanca, 6 líneas + subtítulo regular de 3; **42 palabras** con *open loop* («lo que dejó sobre la mesa hizo llorar a mi padre…») | Selfie + foto en blanco y negro de una pareja arriba; sello «SABEDORIA» | No | Blanco puro, sans regular negra a la izquierda, 3 a 6 frases cortas por lámina (25-45 palabras), @ del autor original abajo: formato carta | Texto-reflexión |
| 11 | theartificialintelligence · 7.3x · 3 lám. | Plantilla de la #8, remate en rojo («FOUND DEAD AT HOME IN INDIA»); **13 palabras** | Foto de la escena con **círculo rojo y flecha roja** que señalan el detalle | No | Blanco, título bold «What police have said» + texto + retrato; L3 «His work» + tarjeta de GitHub como prueba | Tarjeta de GitHub |
| 12 | sergioprompts · 6.4x · 7 lám. | Condensada en mayúsculas blanca con las cifras en celeste («435 MILLONES», «7.000 MILLONES»); **20 palabras**; avatar como firma | Foto del protagonista (Ashton Kutcher) a sangre | «-DESLIZA PARA VER MÁS-» | L2: tabla-cronología editorial en serif sobre papel claro («De Skype a Anthropic»); L3: captura de tuit con captura de Polymarket | Tarjeta de perfil «…a menos que me sigas» |
| 14 | tech.unicorn · 5.8x · 9 lám. | Serif tipo Computer Modern (LaTeX) blanca, alineada a la izquierda; **26 palabras** en 4 bloques; «swipe for the graph» con flecha larga | Foto suya sonriendo en la oficina, degradado negro abajo | Sí, con flecha | Sátira de artículo académico: papel crema, «Abstract», gráfica de decaimiento, numeración y pie «satire, the data is fake» | «Follow @tech.unicorn for more research nobody asked for» + «Save this paper» |
| 15 | jonhernandezia · 5.6x · 2 lám. | Captura de una nota de Infobae: titular serif negro de **~20 palabras** + bajada | Su foto dentro de la nota | No | L2: foto con el periodista | Foto (autoridad prestada por la prensa) |
| 16 | julih_strategy · 5.5x · 6 lám. | Serif itálica blanca centrada, **20 palabras**, subrayado rojo a mano bajo «a mano» | Fotograma de la campaña dibujada | No | Bloques de texto en caja crema + fotogramas; etiquetas serif en cajitas tipo recorte («Por eso…», «Y ojo») | Pregunta: «¿Ya la viste? ¿te gustó? los leo» |

**Lo que tienen en común las que ganan:**

1. **Una escena concreta con protagonista y giro**, no un tema: «el creador de Claude Code publicó…», «este hombre no
   deja de preguntarle a Gemini… hasta que…», «la inversión de 435 millones ahora vale 7.000 millones», «dos fotos con
   83 días de diferencia». 9 de las 12 nombran a una persona, marca u objeto concreto.
2. **Imagen real (foto, fotograma o captura) que ocupa del 55 al 100 % de la portada** (11 de 12; la excepción es la plantilla ilustrada de awakpenn).
3. **Texto centrado en la portada** (19 de 25 ganadoras con texto); la alineación a la izquierda vive en las
   láminas internas de texto.
4. **Un acento de color con un solo trabajo**: la cifra o el remate (verde y rojo en theartificialintelligence,
   celeste en sergioprompts, rojo en ana.cosmica, morado en awakpenn). Fuera de eso, blanco y negro.
5. **Prueba real adentro, sin rediseñar**: capturas del chat, tabla con fuentes, tuit, nota de prensa, fotos
   fechadas, tarjeta de GitHub. Lo ajeno se muestra tal cual, en un marco.
6. **El ritmo depende del formato**: noticia = golpe → prueba → cierre (2-7 láminas); caso de chat = 1 intercambio por
   lámina hasta el remate (9-16); carta = 3-6 frases por lámina con suspenso al final de cada una (12-13).
7. **Cierre que pide una sola cosa**: palabra clave con entregable, seguir (tarjeta de perfil) o guardar (resumen).

**Lo que tienen las que se quedan en la mediana** (35 portadas vistas): la misma plantilla y el mismo tipo de letra,
pero (a) titulares que **informan sin giro** («Jensen Huang reinstated as Nvidia CEO», «40% of Lenskart's revenue now
comes from outside India», «Fallece el legendario inversionista Warren Buffett a los 96 años»); (b) **portadas
recargadas** de más de 25 palabras con dos o tres ideas (Kahneman y sus 7 lecciones con 34 palabras; Reid Hoffman con 47);
(c) **dumps de eventos** sin historia (Microsoft Ignite, GitHub Universe, F1); (d) el **resumen semanal genérico**
(«¿Qué rayos ha pasado en el mundo en las últimas 48 horas?», 1.11x) frente al que ganó, que vendía la sensación de
haberse quedado atrás («¿Te das cuenta de lo que acaba de pasar en la IA en los últimos 7 días?», 4.49x).

**Tipografía, en resumen:** la condensada negra en mayúsculas (familia Bebas Neue / Oswald / Anton) es el idioma
visual de la noticia en español (artificialmente.ia, ingenia.ai, sergioprompts, cerebrodigital.ia,
theartificialintelligence); la geométrica bold en mayúsculas (tipo Montserrat) es la de projetomilhao y
titanesempresarios; la serif editorial distingue a claudeai, sineadbovell y tech.unicorn. Ninguna de esas familias
aparece más arriba que en la mediana, porque cada cuenta usa la suya en todo.

## 6. Los 15 hallazgos accionables

**1. La plantilla no explica el múltiplo; el ángulo sí.** Confianza: alta.
- Evidencia: 16 de 26 portadas ganadoras vistas y 22 de 35 de la mediana usan la misma plantilla «noticia» (foto arriba, negro abajo, titular condensado en mayúsculas): 62 % contra 63 %. Cada cuenta usa un solo molde para todo; entre su carrusel de 20x y el de 1x cambia la historia, no el diseño.
- Regla: Antes de diseñar, el carrusel pasa la prueba del ángulo en una frase: «a quién le pasó qué y qué cambia para el lector». Sin giro (sorpresa, antes→después con cifra o consecuencia), no se produce aunque el diseño esté listo.

**2. El tema de moda por sí solo da la mediana.** Confianza: alta.
- Evidencia: Regreso de Jensen Huang: 29 carruseles en 9 cuentas, mediana 1.04x. GTA 6: 44 en 10 cuentas, mediana 0.93x. Salida a bolsa de Anthropic: 18 en 8 cuentas, mediana 0.93x. Dentro de cada tema rompió el segundo ángulo: reacciones de internet (3.16x), comparación entre consolas (3.29x), «la fortuna de los empleados» (6.06x) contra «sale a bolsa con valoración de…» (0.50x y 0.93x).
- Regla: En noticia de moda se publica solo el ángulo de segunda capa (reacción, comparación, consecuencia en personas o dinero), nunca el titular que ya sacaron todos.

**3. La noticia plana es la mediana.** Confianza: alta.
- Evidencia: Noticia = 45 de 89 carruseles de la mediana (51 %) y 7 de 40 del top (18 %). Las 7 noticias ganadoras llevan en portada una cifra con giro o una consecuencia: «435 millones → 7.000 millones» (6.4x), «dos fotos con 83 días de diferencia» (8.9x), la fortuna de los empleados en la IPO (6.1x), Prada dibujada a mano en plena era de la IA (5.5x).
- Regla: Una noticia entra solo si la portada trae (a) antes→después con cifra o (b) la consecuencia para personas, dinero o tiempo. Máximo 1 de cada 3 carruseles es noticia.

**4. Lo gratis y útil aparece 3.6 veces más entre los ganadores.** Confianza: media-alta.
- Evidencia: Recurso gratuito + lista de herramientas: 8 de 40 en el top (20 %) contra 5 de 89 en la mediana (6 %). Extremos: «El creador de Claude Code publicó una clase magistral gratuita de 28 minutos…» 20.9x y 25,147 likes con 3 láminas; «9 AI Businesses that can pay you forever» 14.2x; «9 IA chinas que puedes probar gratis» 4.0x.
- Regla: Al menos 1 de cada 3 carruseles es un recurso gratuito con autor o marca conocida y una cifra concreta en la portada (minutos, número de herramientas, fecha de cierre).

**5. El caso viral de IA con capturas reales es el formato que más multiplica en español.** Confianza: media.
- Evidencia: 3 en el top 40 (20.4x, 3.8x y 3.6x) y 0 de 89 en la mediana; dos están entre los 10 carruseles con más likes absolutos (25,691 y 23,118). El mismo caso (Gemini y KFC) ganó en dos cuentas distintas. Interior: 7 a 15 capturas del chat sin rediseñar, un intercambio por lámina, remate al final.
- Regla: Formato «Le pidieron X a la IA y pasó Y»: portada con expresión o cara + logos + titular de 14 a 23 palabras; interior solo capturas reales; máximo 1 de cada 5 carruseles y la última lámina aterriza la lección para el negocio (alcance prestado: trae likes, no necesariamente guardados).

**6. Palabra clave única: 15 veces más comentarios, cero likes extra.** Confianza: alta (comentarios); los likes no cambian.
- Evidencia: Con palabra específica que nombra el entregable («Comenta CARTA y te mando la checklist + el prompt»): comentarios/likes mediana 0.38 (39 posts, 10 cuentas). Con palabra fija de la cuenta («IA», «RETO»; 43 posts): 0.025, igual que sin palabra (0.026; 420 posts). El múltiplo de likes es 1.0 en ambos casos, y c/l ≥ 0.10 tampoco sube likes (0.95x).
- Regla: Una palabra distinta por carrusel, ligada al entregable de ese carrusel, en el caption y en la última lámina. Meta: c/l ≥ 0.15. Nunca una palabra fija de la cuenta.

**7. Portada de 8 a 20 palabras; arriba de 25 se queda en la mediana.** Confianza: media.
- Evidencia: Mediana de 16 palabras en ganadoras y 16 en la mediana: el promedio no separa. Los extremos sí: ≤9 palabras en 5 de 25 ganadoras (20 %) contra 1 de 31 (3 %); más de 25 en 2 de 25 (8 %) contra 7 de 31 (23 %). Los dos 20x tienen 21 y 23 palabras porque narran una escena.
- Regla: Portada de 8 a 20 palabras, tope duro 25. Si pasa de 15, es una escena con protagonista + acción + giro, no una suma de datos.

**8. Ni la cifra ni la cara en portada distinguen a las que ganan.** Confianza: media.
- Evidencia: Cifra en portada: 12 de 25 ganadoras (48 %) contra 19 de 31 de la mediana (61 %). Cara: 21 de 26 (81 %) contra 26 de 35 (74 %). Con el alt de Instagram en los 395 válidos: 21 % llega a ≥2x con persona en portada y 20 % sin persona.
- Regla: La cifra va solo si es el giro (de X a Y, antes→después); la cara, solo si es el protagonista o la emoción del gancho. Una portada no suma puntos por «tener número» o «tener cara».

**9. El cierre de las cuentas grandes: palabra clave en lámina o tarjeta de perfil.** Confianza: baja.
- Evidencia: De las 26 ganadoras vistas, 5 cierran con palabra clave en la lámina («Comenta MAPA / CAMBIO / PROGRESSO / Guide», o la anuncian), 4 con la tarjeta de perfil «Nunca volverás a ver esta página a menos que nos sigas» con manitas (artificialmente.ia y sergioprompts), 1 con resumen guardable (claudeai, 39,182 likes). Cada cuenta usa siempre el mismo cierre, así que el múltiplo no se le puede atribuir.
- Regla: Prueba A/B de 4 semanas: entregable + palabra única contra tarjeta de perfil. La palabra clave va en la última lámina además del caption.

**10. El número de láminas no es palanca; 7 a 9 es lo seguro.** Confianza: baja-media.
- Evidencia: Correlación láminas–múltiplo −0.05 (n=395). Dentro de cada cuenta: 7-9 láminas rinden 1.09x de su mediana (5 de 8 cuentas arriba de 1), 4-6 láminas 0.85x (1 de 7), 10-12 0.90x. Top 40: mediana 8.5 y 23 de 40 entre 7 y 12. Los dos 20x tienen 3 y 15.
- Regla: 7-9 láminas por defecto; 2-3 solo si una prueba visual carga todo (antes/después, recurso gratis); 13 o más solo si cada lámina es una captura distinta; evitar 4-6.

**11. El video dentro del carrusel ni suma ni resta.** Confianza: media.
- Evidencia: En agregado, con video llega a ≥2x el 13 % (n=113) contra 23 % sin video (n=282), pero dentro de cada cuenta la razón es 1.04 (ingenia 1.61, marketingmaverick 0.63): es efecto de cuenta. Portada en video: 5 de 40 en el top contra 26 de 89 en la mediana.
- Regla: Imagen fija por defecto y portada siempre fija; video solo como prueba de la lámina 2 en adelante.

**12. El foto-dump de evento cae en la mediana; el logro personal con historia, no.** Confianza: media.
- Evidencia: 7 de 89 de la mediana son dumps de eventos (Microsoft Ignite, GitHub Universe, F1, Web Summit, Tampa) y ninguno del top 40. La única portada sin texto que ganó (ana.cosmica, 13.0x) es un logro, su segunda maestría, con caption de gratitud y orgullo latinoamericano.
- Regla: No publicar dumps de evento como carrusel. Un hito personal lleva caption de historia: qué costó, a quién agradece, qué significa para el lector.

**13. Repetir el tema en la misma cuenta lo desgasta.** Confianza: baja.
- Evidencia: projetomilhao publicó «la regla del cuaderno negro» 3 veces en 6 días: 1.79x → 1.25x → 0.52x. titanesempresarios la publicó una vez: 4.65x. En projetomilhao, «mi madre dejó a mi padre tras 34 años» dio 7.76x y «mi padre dejó a mi madre» 1.10x: mismo molde, otro gancho (el primero promete un objeto misterioso sobre la mesa).
- Regla: Un tema no se repite en la cuenta antes de 30 días. Si un tema ganó, la siguiente versión cambia de ángulo y de gancho, no solo de texto.

**14. El caption no es palanca: largo, emojis y hashtags no mueven el múltiplo.** Confianza: media-alta.
- Evidencia: Correlación con el múltiplo: largo −0.07, hashtags +0.02; emojis −0.17 en agregado pero 0.98 dentro de cuenta. Por tercio de largo dentro de cada cuenta: 1.00, 1.00 y 1.00. Mediana de 867 caracteres en el top 40 y 882 en la mediana; 67 % de los carruseles va sin hashtags.
- Regla: El caption se escribe para quien ya deslizó (contexto, fuente, palabra clave); no se gastan pruebas en largo, emojis ni hashtags.

**15. Hora: evitar la madrugada; probar 15-17 h de CDMX.** Confianza: baja.
- Evidencia: Dentro de cada cuenta, lo publicado entre 0 y 8 h de CDMX rinde 0.96x de su mediana (projetomilhao 0.59x con 46 posts) y lo de 15-17 h 1.26x (7 cuentas, 4 arriba de 1). Miércoles 0.73x, domingo 1.34x. Las cuentas están en husos distintos (India, Brasil, España, EE. UU.).
- Regla: Publicar entre 9 y 18 h de CDMX; probar 15-17 h durante 4 semanas contra el propio histórico.

## 7. Contra lo que ya teníamos

**Confirma:**

- `ESTUDIO-30K-VIRALES.md` §2: en el nicho la portada lleva gancho escrito de ≈15 palabras → aquí la mediana es 16.
- `ESTUDIO-50-VIRALES.md` patrones 1 y 2 (molde fijo, prueba real): capturas de chat, tablas, tuits y fotos fechadas
  en 11 de las 26 ganadoras vistas.
- `ESTUDIO-30K-VIRALES.md` regla 1 (video solo de la lámina 2 en adelante): el video no suma (hallazgo 11).
- `HOOKS-ES.md` fórmula 7 (recurso gratis con marca conocida): es el 20.9x más grande del periodo (hallazgo 4).
- `PSICOLOGIA-VIRALIDAD.md` §8 (los hashtags no distribuyen) y §7 (el humor y el chisme traen alcance prestado): los
  casos virales de IA son los que más likes multiplican, justo el tipo de alcance que ese documento advierte.

**Contradice o matiza:**

- `HOOKS-ES.md` regla 1 («4 a 7 palabras, máximo 9»): solo 5 de 25 portadas ganadoras tienen ≤9 palabras y los dos 20x
  tienen 21 y 23. En el radar, la portada larga que narra una escena funciona; la regla corta puede seguir valiendo para
  la cuenta de Manuel, pero no sale de estos datos.
- `ESTUDIO-50-VIRALES.md` regla 4 y `ESTUDIO-30K-VIRALES.md` regla 6 («texto a la izquierda»): en la portada, 19 de 25
  ganadoras centran el texto. La izquierda sí domina en las láminas internas.
- `ESTUDIO-50-VIRALES.md` regla 6 («nunca una lámina de puro sígueme»): las dos cuentas grandes de noticias de IA en
  español cierran siempre con tarjeta de perfil. No se puede medir su efecto (es constante), pero es lo que hacen las
  que más crecen.
- `PSICOLOGIA-VIRALIDAD.md` §5 (rostro, +38 % de likes) y `HOOKS-ES.md` («el número va en el tipo más grande»): en el
  nicho cara y cifra son la norma y no separan (hallazgo 8).
- `ESTUDIO-50-VIRALES.md` §1 (las de más likes usan 12 palabras y las de menos 20): aquí la mediana es igual (16 y 16);
  solo los extremos separan (hallazgo 7).

**Nuevo:**

- El múltiplo lo pone el ángulo, no la plantilla (hallazgos 1 a 3), con el experimento natural de los temas de moda
  publicados por varias cuentas a la vez.
- Palabra clave específica contra genérica: 0.38 contra 0.025 comentarios por like (hallazgo 6).
- Desgaste por repetir el tema en la misma cuenta (hallazgo 13).
- La curva de madurez de los likes (§1), para comparar los nuestros a la misma edad.
- projetomilhao (y al parecer titanesempresarios, con el mismo cierre «Prometiste que este año sería diferente…
  Comenta CAMBIO») reciclan contenido de cuentas chicas con su logo (@sabedoriaexponencial_, @thehooddreameer,
  @intrafocun): son curadores, no autores.
- El mismo contenido patrocinado (Higgsfield regala 1 millón en GTA VI; «Jensen está de vuelta y ahora puedes alquilar
  GPU…») salió con el mismo texto en 4-5 cuentas el mismo día (parece pauta o colaboración pagada). Donde se ven los likes
  rindió 0.17x (Higgsfield) y 0.88x (GPU).

## 8. Lo que estos datos no pueden decir

- **Guardados, compartidos, alcance, impresiones, seguidores ganados y tiempo en el post** de cuentas ajenas no son
  públicos. Todo aquí es likes y comentarios; un carrusel que se guarda mucho y tiene pocos likes queda subestimado.
- **Seguidores de cada cuenta:** no vienen en el `radar.json` ni en el código del radar, así que no hay engagement por
  seguidor; el múltiplo es contra la mediana de la propia cuenta.
- **Pauta:** no se sabe qué carruseles fueron promocionados. `paidPartnership` solo marca contenido de marca (1 caso).
- **Comentarios inflados:** con ManyChat y palabra clave, el comentario es un pedido de DM, no conversación.
- **Likes ocultos:** businessbulls.in (111 carruseles) y theaipage (54) esconden likes y quedan fuera, igual que otros
  79 sueltos de otras 13 cuentas: 244 de 746 carruseles en total.
- **Cobertura del periodo:** hay `radar.json` en 14 de los 22 días (11-nov y 20-nov→2-dic); del 12 al 19-nov solo hay
  entrega. El radar baja 12 posts por cuenta y día, así que lo de esos días entra a medias por la lectura del 20-nov.
- **Imágenes:** 14 del top 40 no se pudieron ver (no estaban en `_referencia` y la URL del CDN ya venció). Se
  clasificaron por caption y por el alt automático de Instagram; las palabras de portada y el estilo de esas 14 quedan
  sin dato. De la mediana se vieron 35 portadas de 89 y ninguna lámina interna.
- **Causalidad:** con 395 carruseles de 28 cuentas, todo es correlación. Dos cuentas (projetomilhao, 97 carruseles, y
  marketingmaverick.in, 59) pesan mucho en los agregados; por eso los efectos se revisaron también dentro de cada cuenta.
- **Época:** noviembre trajo tres noticias enormes (GTA 6, la salida a bolsa de Anthropic, el regreso de Jensen Huang)
  y cierre de año («Prometiste que este año sería diferente»). Los tipos de contenido pueden pesar distinto en otro mes.
- **Edad de los likes:** el ajuste usa una curva mediana; un post que se viraliza tarde (o temprano) queda mal estimado.
- **Idioma de hechoconia:** la cuenta no escribe captions; se tomó como español por sus textos sueltos («Prompts estilo
  GTA»), aunque una de sus ganadoras tiene las láminas en portugués.

## 9. Archivos

Los números completos (método, medianas por cuenta, top 40, top 20 por likes, grupo de contraste codificado a
mano y los 15 hallazgos) viven en la carpeta de trabajo privada del autor (`_analisis-2026-12-03/benchmark-radar.json`);
este repo guarda solo el estudio.
