# Titiribí pechirrojo · frente vectorial · notas
Nativo MDE (CC0) · 2 dic 2026 (hora de Bogotá). Borrador para revisión de Darío; nada publicado ni enviado.

## Archivos (carpeta `vector/`)
- `titiribi-frente.svg`: frente 10×15 cm vertical (viewBox 1200×1800), dibujo propio en código (`make_titiribi_frente.py`), sin trazado automático ni fotos; solo formas, tintas planas y tramas de puntos.
- `titiribi-frente-sangrado.svg`: mismo dibujo con viewBox ampliado (3 mm de sangrado; el fondo, edificios, casas y tronco se extienden más allá del corte).
- `titiribi-frente-1200x1800.png`: vista previa (con grano de risografía suave).
- `titiribi-frente-imprenta.png`: 1669×2457 px = 106×156 mm a 400 ppp (sangrado 3 mm incluido), RGB sRGB, con grano.
- `prueba-2cm.png`: postal a 2 cm de ancho, a 76 px (96 ppp) y recorte del ave a 2 cm. El ave se lee bien.
- `render_frente.py`: genera los PNG y el grano. El SVG no lleva grano.
- Reverso: `make_titiribi_reverso.py` (ver abajo). PDF de imprenta: `../imprenta/postal-titiribi-imprenta.pdf`.
- Entorno: `../.venv` (cairosvg, reportlab, pikepdf).

## Tintas
Rojo #FA4134 (solo ave y líneas de la garganta de las flores), cobalto #2F5F96, amarillo #F4C542, negro cálido #2B1E1F, papel #F4EEDD. Sin degradados; tonos intermedios con semitono de puntos (montaña lejana, edificios del fondo, tronco, cerro). Ojo: #1A1412 (casi negro), con un brillo crema mínimo para que se lea sobre el antifaz.

## Qué lleva
- **Ave (macho):** rojo en corona, garganta, pecho y vientre; antifaz negro cálido del pico por el ojo hasta la nuca, sin bajar a la garganta; dorso, ala y cola negros (ala con plumas en cobalto), sin rojo en la cola; cabezona y redonda, cola de largo medio, cresta corta, pico corto y ancho en la base, patas negras; sin contorno claro. En una rama baja y pelada.
- **Guayacán:** tronco recto, pocas ramas gruesas y ascendentes, copa piramidal, corteza gris con grietas verticales, sin hojas ni verde, racimos densos como bolas en las puntas, flores en trompeta con líneas rojizas en la garganta colgando de los racimos; sin vainas.
- **Cerro Nutibara** con Pueblito Paisa: casitas blancas con techo de teja a dos aguas e iglesia con torre, campanario y cruz; sin antenas.
- **Torre Coltejer:** fuste esbelto que se afila, remata en aguja de punta doble con ojo calado; sobre podio y rodeada de edificios (la torre mide unas 3,5 veces los edificios cercanos más altos).
- Edificios en azul, amarillo o crema; sin rojo. Sin araucarias, palmas, bambú ni plantas azules en las esquinas.

## Pendientes / a revisar
- Nativo MDE debe validar el vector (anatomía del ave, guayacán, Coltejer).
- Coltejer: es una interpretación esquemática (cuerpo esbelto, doble punta, ojo). Sin las astas de bandera. Conviene compararla con una referencia CC0 de Commons.
- Las flores son una estilización (2 lóbulos arriba y 3 abajo no se distinguen a este tamaño).
- Hay una línea de puntos amarilla alrededor del sol (adorno); se quita fácil.
- Los textos de las etiquetas de marcas del PDF usan Helvetica sin incrustar (igual que en el del barranquero); no se imprimen (quedan en el margen de marcas).

## Revisión del ave (2 dic 2026, 2.ª pasada)
Pico corto y fino (≈0,4 del diámetro de la cabeza); silueta de mosquero (cabeza redonda, cuerpo erguido inclinado, pecho redondeado, ala plegada con borde y 3 primarias, cola media recta bajo la rama, patas negras agarrando); corona roja con cresta corta; antifaz en franja del pico a la nuca, garganta roja; ojo cobalto muy oscuro #22406A visible, sin anillo; ave a escala 1,5; sin aro de puntos en el sol. Recorte: `recorte-ave-ampliada.png`.

## Revisión científica del ave (2 dic 2026, 3.ª pasada)
Pedidos obligatorios de Nativo MDE, ya aplicados:
1. Ojo: de #22406A (se leía azul) a #1A1412, con un brillo crema de 2,1 u para que se distinga sobre el antifaz.
2. Pico: de 54 u (81 px a escala 1,5; base en x=-98, punta en x=-152) a 27 u (40,5 px; punta en x=-125), la mitad. Forma triangular, ancha en la base (alto de base 21 u → 31 u).
3. Cola: de 174 u (261 px; de y=-70 a y=104) a 113 u (169,5 px; de y=-70 a y=43), un 35 % más corta. Ya no cae muy por debajo de la percha.

Cambio opcional: más flores en trompeta con líneas rojizas en la garganta (1 o 2 por racimo, más las del borde de la copa; antes había un máximo de 11 colgando).
