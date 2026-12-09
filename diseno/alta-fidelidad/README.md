# Landing Nativo MDE · alta fidelidad (v2 de textos, sin publicar)

> **Textos v2 (2026-12-09):** la copia se reescribió con el nuevo posicionamiento («posicionar la ciudad y anclar sus símbolos naturales»; ya no «proyecto de ilustración» ni «todo CC0»). El antes/después, sección por sección, y las decisiones abiertas están en [`../textos/borrador-posicionamiento-v2.md`](../textos/borrador-posicionamiento-v2.md). La v1 de textos (todo CC0) quedó reemplazada.

Prototipo estático (HTML + CSS + JS, sin frameworks ni dependencias externas) de la landing de Nativo MDE.
Mismas 8 secciones y reglas de contenido que los wireframes (`../nativo-mde-wireframes/`, intactos).
**No está publicado ni desplegado. No envía nada a nadie.**

## Cómo verlo
- Abre `index.html` directamente en el navegador (funciona con `file://`) o sirve la carpeta: `python3 -m http.server`.
- `index.html?ficha=barranquero` abre la ficha de esa especie al cargar (`titiribi`, `tigrilla`, `proxima`).
- Capturas: `landing-desktop.png` (1440 px, página completa), `landing-movil.png` (390 px, página completa),
  `ficha-desktop.png` (1440 × 900, panel lateral abierto), `ficha-movil.png` (390 × 844, hoja inferior abierta;
  es captura de pantalla visible y no de página completa porque una hoja fija no tiene sentido a página completa). Todas a 2×.

## Dirección visual
No había maqueta web previa; sí había una guía de estilo del proyecto (`/workspace/nativo-mde/guia-estilo/guia-estilo-v0.md`)
y las postales impresas. La landing las continúa: **lámina de guía de campo + cartel de bloques planos**.
- **Paleta:** papel cálido (`#F4EEDD`, `#EDE5D0`), verde bosque profundo (`#1F3B2D`) para la banda de propósito y el pie,
  verde hoja de acento, sol dorado (`#F0B429`), turquesa de la numeración. Contrastes comprobados ≥ AA para texto de cuerpo
  (tinta sobre papel y crema sobre bosque); el dorado se usa sobre verde oscuro, nunca como texto sobre papel claro.
- **Tipografía (autoalojada, licencia OFL, subconjunto latino en woff2 variable, ~225 KB en total):**
  Fraunces (títulos, con cursiva para el énfasis), Oswald (etiquetas en versalitas con tracking, como en el reverso de la postal),
  Inter (cuerpo). No se usa Google Fonts en ejecución. Se incluyen `OFL-fraunces.txt` y `OFL-oswald.txt`;
  falta copiar el archivo de licencia de Inter si se distribuye el paquete.
- **Ilustraciones:** las dos postales reales ya impresas (Barranquero andino, Titiribí pechirrojo), recortadas y comprimidas (`assets/img/`).
  La tigrilla **no** tiene ilustración aprobada: se muestra un marcador de posición rayado "Ilustración en preparación"
  (el boceto `noche-de-niebla-v3` no se usó porque no está aprobado).
- Iconos SVG en línea (trazo 1.75 px), motivo de curvas de nivel como textura de fondo muy tenue.

## UX y accesibilidad
- Jerarquía clara: un H1 por página, secciones numeradas 01–08 con etiqueta, mucho aire, ancho de lectura limitado.
- Nav fijo con sección activa (IntersectionObserver), menú desplegable en móvil, enlace "saltar al contenido".
- Foco visible en todo, orden de tabulación lógico, objetivos táctiles ≥ 44 px (verificado por script en 1440 y 390 px, sin desbordes horizontales).
- `prefers-reduced-motion`: sin animaciones de entrada, sin pulso, sin transiciones de panel.
- El estado nunca depende solo del color: anillo sólido = creado, discontinuo = en preparación / próxima; texto en cada chip.
- **Mapa:** leyenda, filtros por estado (`aria-pressed`, contador en región `aria-live`), marcadores como medallones con la ilustración,
  pulso suave del marcador al pasar el cursor/foco, estado vacío "Elige una especie" y ranura "Próxima especie" (estado siguiente).
- **Ficha:** en escritorio, panel lateral acoplado junto al mapa que se desliza al elegir; en móvil, hoja inferior
  (arrastrable con puntero hacia abajo para cerrar, fondo atenuado, foco atrapado, Esc cierra y devuelve el foco al marcador).
- **Galería:** tarjetas con filtro por estado; las mismas fichas se abren desde aquí; tarjeta "Próxima especie" con CTA "Sugerir una especie" → contacto.
- **Derechos (antes «CC0»):** tres tarjetas en lenguaje llano (Protegido: el núcleo · Libre: el relato · Cómo usar el relato), un recuadro
  **[DECISIÓN DE DARÍO]** con dos opciones de licencia para el relato (CC BY 4.0 vs CC0, con su contrapartida), una nota interna sobre el choque con las postales
  impresas (marcada «no va en la web pública») y enlaces externos a los textos de CC BY 4.0 y CC0 1.0. Es un borrador en llano, no asesoría legal.
- **Formulario:** validación en línea (nombre, correo, mensaje; `aria-invalid`, mensajes con `role=alert`, foco al primer error).

## Qué es simulado o ilustrativo (importante)
- **El formulario no envía nada.** Al validar muestra un mensaje de confirmación de prototipo. El correo `nativomde@atomika.co`
  (tomado del reverso impreso) aparece solo como enlace `mailto:`.
- **El mapa es un esquema.** No había un conjunto abierto de límites municipales disponible sin conexión, así que la silueta del valle y las
  10 divisiones se generan con un teselado de Voronoi ponderado (`tools/build_map.py`), sin escala ni límites reales. Hay una nota visible que lo dice.
  Orientación distinta en escritorio (diagonal) y móvil (vertical).
- **Posiciones de los marcadores: "ilustrativas"**, así rotuladas. Ambas especies activas se ubican dentro de la celda de Medellín (donde sus fuentes registran avistamientos); no son puntos de avistamiento.
- **Tigrilla lanuda andina:** nunca como punto. Solo una **zona generalizada** rayada sobre los municipios del sur
  (cerros de Envigado, Sabaneta, Caldas e Itagüí, según la ficha validada), con aviso de especie amenazada.
- **Números de pieza:** siempre "N.º [—]". No hay cifras inventadas; los datos de las fichas son los textos aprobados del reverso de las postales.
  Los contadores del hero (10 municipios, 3 especies en el mapa, 2 símbolos creados, «Fichas abiertas») salen de los propios datos del prototipo.
- Estados "En preparación" y "Próxima" y el filtrado son maquetas de comportamiento.

## Supuestos a confirmar
1. Que las dos postales impresas sirvan como imagen pública (derechos propios del proyecto; recuerda la nota de la guía de estilo sobre el arte generado con IA y el estado de su derecho de autor). **Además:** las postales impresas dicen hoy «CC0» para la ilustración, lo que choca con el marco de derechos nuevo (núcleo protegido); hay que decidirlo.
2. Que el correo del reverso sea el de contacto público.
3. Que la tigrilla quede como "En preparación" y sin imagen hasta que haya ilustración aprobada.
4. Que el texto de derechos (sección 07 y notas de las fichas) se revise legalmente antes de publicar, y que se decida la licencia del relato (CC BY 4.0 o CC0).
5. Que el texto opcional que nombra los estereotipos (ver el borrador) quede fuera salvo que Darío lo pida: no aparece en la landing.

## Estructura y reconstrucción
```
index.html  styles.css  app.js        ← entregable (index.html se genera, no lo edites a mano)
assets/fonts, assets/img              ← fuentes OFL y recortes de las postales
tools/content.py                      ← textos de las especies (fuente de las fichas)
tools/build_map.py                    ← genera los dos SVG del mapa (escritorio y móvil)
tools/template.html                   ← plantilla del HTML
tools/build.py                        ← python3 tools/build.py  (ensambla index.html)
tools/capturas.py                     ← python3 tools/capturas.py [desktop|movil|ficha]  (Playwright + Chrome)
```
Breakpoints: 1180, 1023 (la ficha pasa a hoja inferior) y 640 px.
