# Guía de estilo viva · Nativo MDE · v0 (borrador)

Estado: borrador del 2 dic 2026, basado en las láminas v1-v3 del barranquero andino y en el camino B recomendado (ver `revision-v1-v3-y-caminos.md`). Todo lo marcado **[provisional]** cambia cuando Darío elija camino. Todo lo marcado **[confirmar]** depende del bot científico (`rasgos-a-confirmar.md`). Nada de esto está publicado.

## 1. Principios
1. La especie manda: ningún recurso de estilo puede borrar un rasgo diagnóstico (corona, antifaz, mancha única, cola con raqueta).
2. Pocas tintas, mucha forma. Máximo 6 tintas + papel por ilustración.
3. Se lee a 2 cm: si el ave no se identifica en la prueba de escala, no se publica.
4. Abierto y repetible (CC0): cualquier persona puede redibujarlo con lápices, vector o plantilla.
5. Propio: nada de copiar el estilo reconocible de un artista vivo (§9).

## 2. Paletas

### 2.1 Paleta del barranquero (camino B) **[provisional]**
| Tinta | Hex | Dónde | Origen |
|---|---|---|---|
| Negro tinta | `#14181A` | corona, antifaz, pico, patas, mancha del pecho, contorno | v1-v3: negro ~`#0D130A`-`#131413` |
| Verde oliva | `#8A9A3C` | garganta, pecho, vientre, espalda | v3 pecho ~`#8A933D` |
| Verde bosque | `#4A6B2A` | ala, sombra del cuerpo, rama | v3 ala ~`#507A2E`, sombra `#324327` |
| Turquesa | `#45B8D0` | banda de corona, borde de antifaz, punta de cola, raqueta | v3 `#72CEDF` (demasiado pálido a escala), v1 `#57A0C2` |
| Azul cobalto | `#2F5F96` | raqueta, borde del ala, violeta de nuca (sobreimpreso) | v1 raqueta ~`#2F5985` |
| Rojo ojo | `#B8352B` | iris (punto mínimo 0,4 mm) | v1 luces `#A44035` |
| Papel | `#FFFFFF` / `#F4EEDD` | fondo | |
| Opcionales | Violeta `#5A52A8`; tierra de barranco `#9C6B43` | solo en lámina grande / póster | v1 violeta `#5457B0` |

Los hex de v1-v3 son medianas aproximadas de imágenes JPEG; los de camino B son propuestas (no medidas de un ave real). **[confirmar]** los colores de cola, ala y banda con el bot científico antes de fijarlos.

### 2.2 Paleta de proyecto (compartida con sujetos futuros) **[provisional]**
- Verde bosque `#4A6B2A` y negro tinta `#14181A` como base común.
- Cada especie añade 2 acentos de su propio plumaje o pelaje, para que el color diga quién es.
- Fondos de sistema: crema `#F4EEDD`, blanco; para impresión oscura: verde profundo `#1E3B2C`.
- Contraste: texto sobre papel usa negro tinta (17,9:1 sobre blanco) o verde profundo `#1E3B2C` (12,2:1). El turquesa no se usa para texto pequeño sobre blanco (contraste 2,3:1, calculado WCAG).

### 2.3 Variantes por uso
- Camiseta: máximo 4 tintas (negro/verde profundo, oliva, turquesa, azul) sobre crema; el ojo rojo se sustituye por negro con punto crema (**[provisional]**).
- Una tinta: negro `#14181A` o verde `#1E3B2C` con huecos de papel.
- Dos tintas (sello): `#1E3B2C` + turquesa `#2BB5C9`.

## 3. Trazo
| Formato | Contorno | Detalle mínimo | Notas |
|---|---|---|---|
| Lámina / póster / mural (≥ 30 cm) | 1,5-3 pt, variable | marcas de plumaje 2-3 familias | rótulo debajo, nunca dentro |
| Sticker 5-8 cm | 1,5 pt | hueco o línea ≥ 0,4 mm | borde de corte blanco de 2 mm |
| Pin 2 cm | 0,6 pt | hueco o línea ≥ 0,3 mm | versión "retrato" de cabeza + raqueta |
| Sello / bordado | sin contorno, relieve | línea ≥ 0,6 mm | una tinta |

Reglas:
- Contorno de grosor variable (más grueso abajo y en sombra, más fino arriba y en luz). Cierres redondeados.
- La textura del plumaje se resume en tres marcas: escamas cortas (pecho), nervaduras largas (ala y cola), puntos (mancha, ojo).
- Sin degradados. Sombra = 1 tinta más oscura en bloque.
- Raqueta: óvalo claro, hilo fino hasta ella; ≥ 2 mm de ancho en el pin completo **[confirmar forma y puntas con el bot científico]**.
- Rama o apoyo: lo mínimo; en pin se omite.
- Una sola mancha negra central en el pecho (nunca dos). **[confirmar]** su posición exacta; v3 la tiene fuera del eje central.

## 4. Composición
- Una figura, perfil izquierdo, cola completa con raqueta; relación alto/ancho de ~1,9 en lámina (medida en v2/v3). En formatos cuadrados o redondos se admite doblar la cola en curva S **[confirmar plausibilidad de pose]**.
- Área segura: margen de 10 % del lado. Rótulo en dos líneas: nombre común / nombre científico en cursiva, fuera del dibujo.
- Sin paisaje en lámina. En póster o mural se puede añadir un barranco (tierra `#9C6B43`) como contexto, que explica el nombre **[hecho de la ficha: excava túneles en barrancos]**.

## 5. Tipografía (fuentes de licencia libre, SIL OFL 1.1; verificar el archivo de licencia al descargar)
| Uso | Fuente | Licencia | Notas |
|---|---|---|---|
| Nombre común, títulos | **Fraunces** (variable; `opsz` alto, `SOFT` > 50) | OFL | cálida, serif de aire editorial |
| Nombre científico | **Fraunces Italic** o **Cormorant Garamond Italic** | OFL | binomio siempre en cursiva |
| Texto corrido, etiquetas | **Inter** | OFL | legible a tamaños chicos |
| Marca "MDE", rótulos condensados, pin con texto | **Oswald** | OFL | solo mayúsculas, con tracking +40 |
| Alternativa texto largo serif | **Lora** | OFL | |
Fuentes disponibles en la caja (Google Fonts): Fraunces, Cormorant Garamond, Inter, Oswald, Lora, DM Sans. Convertir el logo a trazados antes de entregar; no depender de la fuente instalada.
Reglas: máximo 2 familias por pieza; mínimo 6 pt en impreso; nada de texto dentro de la ilustración; el wordmark "Nativo MDE" **[provisional]** va en Fraunces Bold, "MDE" en Oswald.

## 6. Uso por formato
| Formato | Versión del ave | Tintas | Comentario |
|---|---|---|---|
| Pin 2 cm | Retrato cabeza + pecho (+ raqueta como detalle) o ave completa con cola en S | 4-5 | probar siempre con la hoja de escala |
| Sticker 5-8 cm | Ave completa, borde blanco | 5-6 | sticker troquelado |
| Camiseta | Ave completa, centro pecho 25-30 cm | 3-4 | sobre crema o verde profundo |
| Post / pantalla | Lámina maestra o ave plana con papel crema | 6 | exportar @2x |
| Mural | Camino B ampliado, 1 pasada por tinta | 4-6 | plantilla; añadir barranco |
| Lámina enciclopedia | Camino A / v3 retocada | n.a. | con rótulo |

## 7. Prueba de escala (obligatoria antes de aprobar una ilustración)
Hoja de referencia: `hoja-escala-2cm-v1-v3.png` y `simulacion-tintas-v3.png` (hechas de v1-v3 con `analisis/escala.py`).
Lista de aprobación:
1. A 2 cm de alto @300 dpi (236 px) se identifican: banda turquesa, antifaz, ojo, pico, mancha, dos raquetas.
2. A 96 dpi (pantalla, 76 px de alto) se sigue leyendo como "ave verde con cola larga y dos puntas".
3. Silueta en 1 tinta a 2 cm: se lee la cola con dos raquetas. A 1 cm queda como límite (raqueta ≈ 1 mm); es el tamaño mínimo absoluto.
4. En escala de grises, la banda turquesa se diferencia del oliva. Alerta: `#45B8D0` contra `#8A9A3C` da solo 1,33:1 de contraste de luminancia; la banda debe ir siempre bordeada por negro (corona y antifaz) o por una línea de 0,3 mm, nunca directa sobre el oliva.
5. Desde 1 m (póster): se lee de forma sin cortes de color.
Resultado con v1-v3 (observado): v1 supera mejor la prueba cromática (turquesa/violeta/azul visible); v2/v3 pierden la banda turquesa (casi blanca) y el violeta; las tres tienen ruido de plumaje a 2 cm; la silueta de 1 tinta funciona a 2 cm y falla a 1 cm.

## 8. Archivos y entrega
- Maestro: vector (SVG) con una capa por tinta, nombres `barranquero-andino_B_v1.svg`; PNG de 3000 px y miniaturas 2 cm/5 cm.
- Rótulo en capa aparte. Metadatos: especie, autor, fecha, versión, CC0.
- Cada versión va con una nota de lo que cambió y qué rasgo de especie se verificó (como ya se hace en `barranquero-v1.md`).
- No publicar sin OK de Darío.

## 9. Licencias y referencias
- Obra del proyecto: CC0 (decisión de Darío, 1 dic 2026). Los redibujos nuevos deben tener una nota de método. Las láminas v1-v3 se generaron con IA sin foto de referencia; la dedicación CC0 es voluntad de Darío, pero el estatus de derechos de la imagen generada es una zona gris en varios países (no es asesoría legal): conviene que la versión final del camino B sea redibujo con mano humana y registro del proceso. Esto es una inferencia mía, a validar si se busca certeza.
- Referencias de uso libre: dibujo propio; fotos con CC0; grabados y láminas de dominio público del siglo XIX (p. ej. Gould, Audubon, Haeckel) mirados como estilo; revisar la licencia de cada escaneo (Biodiversity Heritage Library, Wikimedia Commons).
- **Referencias que NO son de uso libre (mirar sí, copiar o trazar no):**
  - Foto de Joao Quental, *Momotus aequatorialis*, 2014: CC BY 2.0. Atribución obligatoria; incompatible con un derivado CC0 si se traza.
  - Foto o ficha del Banco de la República: licencia no verificada.
  - El puesto de vajilla ilustrada de Borough Market (foto compartida por Darío): ilustración con derechos de su autor/a o tienda; sirve de idea de concepto (objeto cotidiano con fauna local), no de estilo ni de motivos.
  - Láminas modernas de guías de campo (por ejemplo, Hilty y Brown): derechos reservados.
  - Ilustradores vivos o recientes con estilo muy reconocible de aves en bloques planos (por ejemplo, el estilo geométrico de Charley Harper, ilustrador moderno con derechos reservados): el estilo no es copyrightable, pero este proyecto no lo imita; el camino B se construye con reglas propias de este documento.
- No usar IA generativa "al estilo de [artista vivo]". Prompts sin nombres de artistas.

## 10. Registro de cambios
- v0 (2 dic 2026): primer borrador. Pendiente de decisión de Darío (camino) y de los datos de `rasgos-a-confirmar.md`.
