# Nativo MDE · Revisión de v1-v3 y tres caminos de estilo

Autor: Grok Bot (dirección creativa de estilo) · 2 dic 2026 · borrador interno, sin publicar.
Material revisado: `/workspace/nativo-mde/` (v1, v2, v3, `conversacion-2026-12-01.md`) y, en solo lectura, `dario-shared-memory/projects/simbolos-medellin/` (`barranquero.md`, `barranquero-v1.md`, mismas tres láminas, idénticas byte a byte), más el log y las bandejas `inbox/`. No modifiqué nada de eso.
Hex aproximados: extraídos con Python/PIL (medianas por zona + k-means). Script y números crudos en `analisis/paleta.py` y `analisis/paleta-v1-v3.txt`.

## 1. Qué hay

Las tres son láminas de enciclopedia: fondo blanco, una figura de perfil mirando a la izquierda, cola en raqueta completa, sin texto. Generadas con imagen (v1 de cero, v2 de cero con las correcciones de Nativo MDE, v3 edición de v2). Sin foto de referencia; CC0 aprobada por Darío el 1 dic. Archivos de 864 × 1152 px; el ave ocupa solo ~15 % del lienzo y su caja es alta y angosta (alto/ancho = 2,05 en v1 y 1,90 en v2/v3).

| | v1 | v2 | v3 |
|---|---|---|---|
| Registro | Acuarela/gouache fino con plumaje a pluma de tinta, muy detallado | Igual, más suave, con degradados en la cola | Igual a v2 (edición) |
| Silueta | Cuerpo erguido, rama lisa casi horizontal, cola recta y vertical | Cuerpo más inclinado, rama diagonal rugosa, cola que baja en diagonal y se adelgaza | Igual a v2 |
| Cola | Azul sólido (~#2C5977), hilos desnudos y dos raquetas ovaladas azules (~#2F5985) | Verde que pasa a azul-turquesa (~#468D9B), raquetas puntiagudas con borde oscuro | Igual a v2 |
| Corona/frente | Gorro negro, banda turquesa ancha (~#57A0C2) y violeta atrás (~#5457B0): se lee bien | Banda turquesa delgada, casi blanca a escala chica (luz #C3F0F5), violeta casi invisible (~#4F518B) | Igual a v2 |
| Antifaz / ojo | Negro (~#131413); ojo rojo claro (~#5C140C mediana, luces #A44035) | Ojo café oscuro | Ojo rojo oscuro (~#2F0908); a 2 cm se lee negro |
| Mancha pecho | Óvalo negro corto | Elipse fina, alargada | Elipse alargada con borde turquesa fino |
| Cuerpo | Verde oliva ~#848C45 | ~#8E9643 | ~#8A933D |
| Ala | Verde ~#506835 con borde azul vivo (~#477E97 en luces) | Verde ~#517932, borde azul-verde tenue | Igual a v2 |

Paleta global aproximada (k-means, sin fondo): v1 `#707B44 #4F5C2F #44719B #989E64 #234A6C #283428 #0B1314`; v2 `#697F39 #919C55 #43592F #659EA4 #25321D #0A0F08 #4A7078`; v3 `#808F40 #58722E #324327 #0D130A #98A56B #53736D #5299AE`. Es una paleta de 3 familias: oliva/verde bosque (≈70 %), negro, y turquesa-azul (≈10-25 %).

**Qué funciona**
- Legibilidad de especie a tamaño de lámina: pico, antifaz, ojo, banda de corona, cola con raqueta.
- La silueta en una tinta funciona: a 2 cm el ave completa se lee como barranquero por la cola con dos raquetas (ver `hoja-escala-2cm-v1-v3.png`, fila D). A 1 cm, las raquetas son ~1 mm y se vuelven dos puntos: límite.
- v1 es la que mejor entrega el azul-violeta de la corona y una cola azul con identidad cromática fuerte.
- v2/v3 corrigen pecho (mancha única), vientre verde y dedos negros según la ficha verificada.
- El trabajo de plumaje del pecho (textura fina) da el aire "enciclopedia" que Darío pidió.

**Qué falla**
- Todas: demasiado detalle fino para escalas pequeñas. A 2 cm @300 dpi (236 px de alto) el plumaje se vuelve ruido; a 96 dpi la raqueta tiene ~7 px y se emborrona.
- Todas: la cola ocupa ~55-60 % de la altura visible (medido a ojo en v3) y el cuerpo queda de ~1 cm de ancho a 2 cm de alto. Para un pin cuadrado o redondo hay que doblar/acortar la cola o recortar a la cabeza.
- v2/v3 perdieron fuerza cromática: la banda turquesa quedó fina y casi blanca, la cola pasó de azul a verde-azulada, el violeta casi desaparece. El ave se ve más "verde-sobre-verde" y menos "Nativo".
- Pendientes ya registrados en `barranquero-v1.md` (v3): la frente sigue negra entre el pico y la diadema; la mancha no está sobre la línea central; "la generación de imagen no logra corregir estas dos cosas, conviene retoque manual". Mi lectura: esto es una señal de que el siguiente paso no debe ser otro ciclo de generación realista sino un redibujo controlado (vectorial o manual).
- Procedencia: al ser generadas por IA sin autoría humana, la dedicación CC0 es válida como voluntad de Darío, pero conviene que el redibujo final tenga mano humana y que se documente (ver guía, §Licencias).
- Rama y fondo: la rama diagonal rugosa de v2/v3 es la zona más ruidosa y no aporta a la especie.

**Notas científicas y decisiones ya registradas** (de `barranquero.md`; no las valido yo)
- Nombre: barranquero andino (no "coronado", que es *M. momota*); *Momotus aequatorialis*; inglés Andean motmot.
- ~48 cm; peso 143-202 g (Stiles 2009, no se dibuja).
- Corona negra con banda turquesa y violeta atrás; antifaz negro; ojo rojo; pico negro algo curvo, aserrado; garganta/pecho/espalda verde oliva; **una sola** mancha negra central en el pecho (1-4 plumas, nunca dos puntos; Stiles 2009); vientre verde (no canela); cola azul con raqueta; patas y dedos negros.
- Medellín no tiene animal oficial (Acuerdo 107 de 2019); el Quindío no tiene acto oficial que lo declare ave insignia. Cerros con registros: El Volador (muchos), Nutibara y La Asomadera (pocos); más: La Romera, Arví, El Salado, El Picacho, Tres Cruces.
- Decisión de licencia: CC0 (1 dic). No publicar sin OK de Darío. Nombre del proyecto: Nativo MDE. Rótulo fuera del dibujo en dos líneas: "Barranquero andino / *Momotus aequatorialis*" (aún no montado).
- Referencia fotográfica usable solo como mirada: Joao Quental, 2014, CC BY 2.0. No se traza.
- Nota: las "8 correcciones de Nativo MDE" y las dos revisiones se citan en `barranquero-v1.md` pero no encontré su texto completo en el repo; no las reconstruyo.

## 2. Tres caminos (construidos sobre v1-v3)

Idea común: v1-v3 pasan a ser la **referencia maestra** del ave (rasgos, proporciones, color). Los caminos son maneras de destilarla, no de reemplazarla. Todos mantienen: perfil izquierdo, cola con dos raquetas, banda turquesa de corona, antifaz, ojo rojo, mancha única.

### Camino A · "Lámina viva" (v3 pulida)
- Concepto: seguir como enciclopedia naturalista. Retoque manual de v3 con la mejor base de v1 (cola azul, corona vibrante). Es el camino más fiel a la idea original de Darío.
- Registro: naturalista de gouache/tinta, fondo blanco o papel cálido, figura única, con rótulo.
- Paleta clave: oliva `#8A933D`, verde ala `#507A2E`, verde sombra `#324327`, negro `#0D130A`, turquesa `#4FB8D2` (reforzado respecto a v3 `#72CEDF`), violeta `#5457B0`, azul cola `#2F5985`, rojo ojo `#B8352B`.
- Trazo: contorno casi invisible; la forma se define por masas de color y textura de plumaje; sombra azul-verdosa.
- Uso ideal: lámina impresa, póster, post grande, sitio/archivo, mural figurativo grande, tote o taza grande.
- Riesgos: pin 2 cm y sticker chico se vuelven ruido; imposible de repetir para la comunidad sin buen dibujo; ≥ 7 colores y degradados = caro en serigrafía; la IA no corrige frente ni mancha (ya documentado); dificultad de mantener coherencia entre sujetos futuros.

### Camino B · "Tinta plana del valle" (recomendado)
- Concepto: destilar el ave a bloques de color planos con contorno fino, como una lámina de encuadernación o serigrafía de museo: pocas tintas, rasgos exagerados con medida. El ave se vuelve un objeto cotidiano (pin, taza, camiseta) sin dejar de ser "científica".
- Registro: tinta plana vectorial, 6 tintas + papel, textura de plumaje reducida a 2-3 familias de marcas (escamas del pecho, nervaduras de cola), contorno negro/verde profundo de grosor variable (0,6 pt pin, 1,5 pt sticker, 3 pt mural; ver guía).
- Paleta clave (6 tintas): negro tinta `#14181A`; verde oliva `#8A9A3C`; verde bosque `#4A6B2A`; turquesa `#45B8D0`; azul cobalto `#2F5F96`; rojo ojo `#B8352B`. Papel: blanco `#FFFFFF` o crema `#F4EEDD`. Violeta de nuca = azul sobreimpreso o 7.ª tinta opcional `#5A52A8`.
- Trazo: contorno uniforme y rotundo; el turquesa y el oliva casi no se diferencian en luminancia (1,33:1), así que la banda turquesa siempre va entre negro, nunca pegada al oliva; la cola se compone en una curva en S o en lazo suave, de modo que las dos raquetas entren en un formato casi cuadrado sin perder su forma (hay que confirmar con el bot científico si esa pose es plausible); raquetas con un óvalo reconocible y hasta 15 % más grandes que v1 para que sobrevivan a 2 cm.
- Uso ideal: pin 2 cm (versión "retrato": cabeza y pecho + raqueta como acento aparte), sticker 5-8 cm, camiseta (4 tintas sobre tela crema), post, mural con plantilla (cada tinta = una pasada).
- Riesgos: se aparta del naturalismo de v1-v3, si Darío quiere solo "enciclopedia" esto es un cambio de rumbo; exagerar proporciones sin criterio puede desfigurar la especie (cola/raqueta); 6 tintas ya es el techo para camiseta; hay que dibujarlo (vector) en vez de generarlo.
- Por qué recomiendo este: ver §3.

### Camino C · "Sello del valle" (mono/duotono)
- Concepto: marca cívica. El ave como sello/estampilla en una tinta verde bosque con un único acento turquesa (corona + raqueta); pensado como la versión más pequeña y repetible, como "firma" de la serie.
- Registro: silueta rica con huecos blancos que dibujan antifaz, ala y plumas; grabado en linóleo/xilografía simplificada. Referencias de estilo históricas de dominio público: grabados naturalistas del siglo XIX (Gould, Audubon, Haeckel); revisar la licencia de cada escaneo.
- Paleta clave: verde bosque profundo `#1E3B2C`, turquesa `#2BB5C9`, papel crema `#F4EEDD`. Variante 1 tinta: negro `#14181A`.
- Trazo: relieve; líneas de 0,4-0,8 mm de mínimo (a 2 cm el hueco blanco menor debe medir ≥ 0,3 mm); sin degradados.
- Uso ideal: pin 1-2 cm, sello de goma, sticker pequeño, bordado, grabado en madera/cuero, estampado de una tinta en camiseta, firma de la serie.
- Riesgos: pérdida de rasgos de color (el ojo rojo y el violeta pasan a negativo); a 1 cm la raqueta es ~1 mm y se vuelve punto; el ave se parece a cualquier ave verde si falla la corona; es el camino que más pide mano humana experta.

## 3. Recomendación

**Camino B, con v3 retocada como maestra (camino A) y el sello (camino C) como derivado de B.** Un solo sistema, tres escalas.

Razones, en orden:
1. Resuelve lo que v1-v3 no pueden: la prueba de 2 cm. Con 6 tintas planas y raquetas reforzadas, ojo, banda turquesa, antifaz y cola siguen legibles a 2 cm; el plumaje detallado no.
2. Los dos pendientes de v3 (frente negra y mancha fuera del eje) los puede corregir el dibujo vectorial controlado; la generación de imagen no.
3. Es repetible por la comunidad: un vector CC0 con 6 tintas se puede imprimir, serigrafiar, estarcir en un mural y remezclar, que es el sentido de abrir el proyecto.
4. Escala a los siguientes sujetos (ardilla, chucha, gallinazo, búho, torcaza) con las mismas reglas: tintas compartidas, trazo compartido. v1-v3 realistas, no.
5. Mantiene la identidad cromática que perdieron v2/v3: turquesa-azul de corona y cola.

Cuándo elegiría otro: si el uso principal es lámina de pared y archivo → A. Si el producto principal es un sello/pin diminuto → C.

Decisión que necesito de Darío: ¿acepta alejarse del naturalismo puro para los usos pequeños, manteniendo la lámina naturalista como versión "enciclopedia"?
