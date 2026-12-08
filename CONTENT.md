# Guía editorial y procedimiento semanal — Instagram @beenergy.es

Este archivo lo lee el agente cada semana antes de crear contenido. Si Gerardo corrige algo, se actualiza aquí.

## Quiénes somos
be-energy (be-energy.es) audita contratos de luz de **comunidades de propietarios y empresas**: analiza la curva de consumo cuarto-horaria, ajusta la potencia contratada (tarifas 2.0TD / 3.0TD) y compara ofertas del mercado para que el cliente pague menos.

## Público
1. Administradores de fincas (principal).
2. Presidentes y vecinos de comunidades de propietarios.
3. Dueños y gerentes de pymes (comercios, oficinas, naves, hostelería).

## Reglas que no se rompen
- be-energy **no es una comercializadora**. Nunca presentarla como tal ni como marca de una tarifa.
- **No ofrecer asistir a juntas de vecinos** (ni en persona ni por videollamada).
- **No inventar casos, clientes, testimonios ni cifras de ahorro.** Los casos reales solo si Gerardo los aporta (en `ideas.md`), y siempre anonimizados.
- Nada de precios concretos de €/kW o €/kWh salvo que estén verificados ese mismo día con fuente oficial (BOE/CNMC). Mejor explicar conceptos que dar precios que caducan.
- Datos regulatorios correctos: 2.0TD hasta 15 kW (2 periodos de potencia, 3 de energía); 3.0TD más de 15 kW en baja tensión (6 y 6); en 3.0TD hay penalización por excesos de potencia; en 3.0TD las potencias deben ir de P1 a P6 en orden no decreciente.
- Tono: cercano, claro, sin tecnicismos innecesarios, tuteando. Español de España.
- CTA siempre hacia el **estudio gratuito** en be-energy.es (enlace en la bio).

## Pilares de contenido (rotar)
1. **Errores en la factura/contrato**: potencia sobredimensionada, tarifa que no encaja, reactiva, excesos…
2. **Explicaciones sencillas**: qué es la potencia, periodos, 2.0TD vs 3.0TD, curva cuarto-horaria, cómo leer la factura, maxímetro, energía reactiva…
3. **Para administradores de fincas**: cómo presentar el ahorro en junta, qué documentación pedir, checklist anual del contrato, cómo detectar comunidades con margen.
4. **Para empresas**: horarios de consumo y periodos, picos de arranque, potencia por periodo.
5. **Datos y curiosidades** (post de una imagen tipo `stat`).
6. **Casos reales** (solo con datos de Gerardo, tipo `compare`).
7. **Libertad y tranquilidad**: dejar de pagar sin entender, recuperar el control de la factura, no depender de lo que diga la comercializadora, decidir con datos y con calma, quitarse un tema de encima ("nosotros lo miramos por ti").
8. **La economía de tu familia y de tu negocio**: lo que se paga de más en la comunidad sale de la cuota de cada vecino, es decir, del bolsillo de cada familia; en una pyme, es margen que no llega al negocio ni a quien está detrás. Hablar de qué significa ese dinero en la vida real, sin inventar cifras.
9. **El lado humano de be-energy**: por qué hacemos esto, cómo trabajamos (escuchar, analizar, explicar claro), el valor de tener a alguien de tu lado que no te vende luz. Sin testimonios inventados.

### Equilibrio de temas (indicación de Gerardo, 27/11/2026)
No centrarse solo en la potencia: quema a la audiencia. La consultoría ofrece mucho más.
- **Como máximo 1 pieza de feed a la semana sobre potencia** (contratada, excesos, curva, picos…). El reel y los posts de LinkedIn tampoco deben repetir ese mismo tema técnico.
- **Cada semana, al menos 1 post del feed y 1 de LinkedIn de los pilares 7, 8 o 9**, con un componente emocional: tranquilidad, control, libertad, cuidar la economía de la familia, tiempo que te ahorras.
- Lo emocional se cuenta con situaciones con las que el público se identifique ("¿te suena?"), en segunda persona, **nunca con historias, clientes o testimonios inventados**.
- Otros temas para rotar además de la potencia: cómo leer la factura, renovaciones automáticas y permanencias, comparar ofertas con criterio, por qué una consultora independiente y no una comercializadora, el cierre de año en la comunidad, qué documentos hacen falta para el estudio, qué pasa después del estudio.

## Formato y calendario semanal (Europe/Madrid)
- **Feed:** 3 posts, **lunes, miércoles y viernes a las 10:00**.
- **Reel animado:** 1, **jueves a las 10:00** (`kind: "reel"`, 20–35 s, 4–6 escenas cortas).
- **Historias:** el mismo día de cada post del feed a las 10:30, un aviso "Nuevo post" (`story` tipo `teaser`), y el **martes a las 13:00** un "Consejo rápido" (`story` tipo `slide`).
- Mezcla semanal recomendada: 2 carruseles (portada + 3–5 puntos + CTA) y 1 imagen suelta (`stat`) o un `compare`.
- Copy: gancho en la primera línea, 3–6 líneas con emojis moderados, CTA y 6–10 hashtags.
- Hashtags base: #ahorroenergetico #facturadelaluz #comunidaddepropietarios #administradordefincas #eficienciaenergetica #potenciacontratada #empresas

## Navidad (indicación de Gerardo, 08/12/2026): del 1 de diciembre al 6 de enero
- **Visual (automático por fecha):** guirnalda de luces y nieve en el feed y las historias; en los vídeos narrados, Chispa lleva gorro de Papá Noel, cae nieve y la guirnalda parpadea (`scripts/xmas.py`). Se puede forzar o quitar con `"theme": "navidad"` / `"theme": "normal"` en post.json.
- **Textos:** tono festivo y cercano donde encaje, sin forzarlo: cierre de año en la comunidad, cerrar el negocio por fiestas, propósitos de año nuevo ("empieza 2027 sabiendo lo que pagas"), tiempo en familia en vez de pelearse con facturas, la cuota de los vecinos en la cuesta de enero. 1 emoji navideño como mucho por caption (🎄 ✨ 🎁) y `#navidad` entre los hashtags. Chispa puede felicitar las fiestas en el reel ("¡Felices fiestas!") y la semana del 21 al 27 el post del miércoles o viernes puede ser una felicitación con mensaje útil.
- Mismas reglas: nada de sorteos, regalos ni promociones inventadas; el CTA sigue siendo el estudio gratuito.

## Formato narrado con la mascota Chispa (indicación de Gerardo, 08/12/2026)
El contenido era demasiado lineal: hay que hacerlo más visual, con un personaje que narre. Chispa es la mascota propia de be-energy (personaje verde con un rayo en la cabeza y un cable con enchufe; `scripts/mascot.py`). Habla con voz en off, la boca se mueve con la voz y lo que dice aparece en un bocadillo de subtítulos palabra a palabra.
- **Se usa en:** el reel de la semana y la historia "Consejo rápido" del martes (en vídeo). Los teasers "Nuevo post" siguen siendo imagen.
- **Voz de Chispa (decisión de Gerardo, 08/12/2026):** voz gratuita de mujer, expresiva y algo aguda (Piper `es_ES-sharvard-medium`, locutora F). Ajustes en `assets/voices/voz.json` (velocidad, expresividad, tono); no cambiarlos sin que Gerardo lo pida.
- **Requisito: voz.** Solo se usa si hay voz: un modelo de Piper en `assets/voices/*.onnx` (con `pip install --break-system-packages piper-tts`) o grabaciones reales en la carpeta de la pieza (`"audio": "voz_01.m4a"` en cada escena). Tras renderizar, comprobar que `post.json` queda con `"voice": true`. **Si sale `"voice": false`, no dejar el vídeo mudo en la cola:** usar el formato clásico (reel sin `narrator`, historia tipo `slide`) y avisar a Gerardo.
- **Reel narrado:** añadir `"narrator": "chispa"` al `post.json` del reel y en cada escena un campo `"say"` con lo que dice la mascota. `python scripts/render_reel.py queue/<carpeta>`.
- **Historia narrada:** `{"kind":"story","publish_at":"...","topic":"...","story":{"type":"narrated","scenes":[{"type":"point","n":1,"title":"...","body":"...","say":"..."},{"type":"cta","title":"...","button":"be-energy.es","say":"..."}]}}` (2–3 escenas, 10–15 s). `python scripts/render_story.py queue/<carpeta>` genera `story.mp4`.
- **Cómo escribir el "say":** frases cortas y habladas, tuteando, como si Chispa se lo contara a un vecino ("¡Hola! ¿Sabes qué es lo primero que miro en una factura?"). 1–2 frases por escena; el reel entero, 25–40 s. El texto en pantalla (title/body) es un titular corto; el "say" lo explica, no lo repite palabra por palabra. Para la web, escribir "be-energy punto es" en el "say" (los subtítulos muestran "be-energy.es"). La voz pronuncia be-energy como "bi, enerlly" (con pausa; validado por Gerardo) automáticamente (diccionario `SPOKEN` en `scripts/voice.py`; añadir ahí otras palabras que suenen mal).
- **Música de fondo (validada por Gerardo, 08/12/2026):** los vídeos narrados llevan una melodía suave propia (`scripts/music.py`, generada por código, sin derechos de terceros) que baja sola cuando habla Chispa; en Navidad añade campanillas y cascabeles. Se quita en una pieza con `"music": false`.
- Poses (opcional, `"pose"`): `wave` (saluda), `point` (señala el texto), `think` (pensativo), `rest`. Por defecto: saluda en portada y cierre, señala en los puntos.
- Revisión: extraer 6–8 fotogramas con ffmpeg y mirarlos (texto que no se corte, bocadillo legible, mascota entera) y comprobar la duración.
- Mismas reglas de siempre: Chispa no inventa casos, clientes ni cifras, no presenta a be-energy como comercializadora y no ofrece ir a juntas.

## LinkedIn (perfil personal de Beatriz Sanz)
- 2 posts por semana: **martes y jueves a las 9:00**. Carpeta `queue/AAAA-MM-DD-linkedin-tema` con `post.json`:
  `{"kind":"linkedin","publish_at":"...","topic":"...","approved":true,"text":"...","images":["01.jpg",...]}` (imágenes copiadas dentro de la carpeta: 1 imagen o varias diapositivas de un carrusel).
- Se escribe **en primera persona, con la voz de Beatriz** (consultora de estrategia energética en be-energy): profesional, cercana, con un gancho en la primera línea, párrafos cortos, una pregunta o invitación al final ("escríbeme") y 3–5 hashtags. 900–1.500 caracteres. Sin emojis o casi sin ellos.
- Público: administradores de fincas y gerentes de pymes. Puede reutilizar los temas e imágenes de Instagram de esa semana, pero con texto propio y más reflexivo.
- **Aprobación automática** (decisión de Gerardo del 19/11/2026, "hasta nueva orden"): los posts se crean con `"approved": true` y se publican solos. Si Gerardo vuelve a pedir revisión previa, volver a crearlos con `false`. Para frenar uno concreto: poner `false` o borrar su carpeta antes de la hora.
- Mismas reglas que para Instagram: nada de casos, clientes ni cifras inventadas; be-energy no es comercializadora; no ofrecer asistir a juntas.

## Procedimiento semanal (agente)
1. Leer este archivo, `ideas.md` (si tiene ideas pendientes, usarlas primero) y `published/LOG.md` + `queue/` para no repetir temas.
2. Crear las carpetas de la semana en `queue/` (3 posts de feed, 1 reel y 4 historias; en el ejemplo de abajo, los posts de feed) con nombre `AAAA-MM-DD-tema` para el lunes, miércoles y viernes siguientes, cada una con `post.json`:
   ```json
   {"publish_at": "2026-11-30T10:00:00+01:00", "topic": "...", "caption": "...",
    "slides": [{"type": "cover", "kicker": "...", "title": "... *resaltado* ...", "subtitle": "..."},
               {"type": "point", "n": 1, "title": "...", "body": "..."},
               {"type": "cta", "title": "¿Pagas de más en tu *luz?*", "body": "...", "button": "Estudio gratuito · be-energy.es"}]}
   ```
   Tipos de diapositiva de feed: `cover`, `point`, `stat` (value, label, note, kicker), `compare` (title, rows=[[concepto, antes, después]], note), `cta`. Las palabras entre `*asteriscos*` se resaltan. Para que dos palabras no se separen de línea, unirlas con espacio duro (U+00A0).
   Ojo con el horario: +01:00 en invierno, +02:00 entre el último domingo de marzo y el último de octubre.
   Reel (`kind: "reel"`): `{"kind":"reel","publish_at":"...","topic":"...","caption":"...","scenes":[cover, point…, cta]}`. Textos MUY cortos (títulos de 2–5 palabras, cuerpo de 1 frase); la duración se calcula sola.
   Historia: `{"kind":"story","publish_at":"...","topic":"...","story":{"type":"teaser","source":"<carpeta del post del feed>"}}` o `{"kind":"story",...,"story":{"type":"slide","label":"Consejo rápido","slide":{diapositiva point/stat}}}`. Las historias no llevan caption.
3. Renderizar: `python scripts/render.py queue/<carpeta>` (feed), `python scripts/render_reel.py queue/<carpeta>` (reel; con `--preview` saca solo fotogramas finales para revisar rápido) y `python scripts/render_story.py queue/<carpeta>` (historia; renderizar primero el post del feed al que apunta) y **revisar visualmente cada imagen** (texto cortado, líneas huérfanas, solapes). Corregir el texto y volver a renderizar si hace falta.
4. Commit y push a `main`. GitHub Actions publica solo a la hora indicada.
5. Enviar a Gerardo un resumen con las imágenes. Si quiere cambiar o cancelar un post, basta con editar o borrar su carpeta de `queue/` antes de la hora.
