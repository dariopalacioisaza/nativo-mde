# Nativo MDE

Página pública del proyecto de Darío Palacio: símbolos naturales ilustrados de Medellín y el valle de Aburrá, con licencia CC0.

La página es un sitio estático (Vite). Explica el proyecto, muestra las piezas y marca en un mapa de los diez municipios cada especie que entra. Sumar una especie es agregar un archivo de datos, no rehacer el diseño.

## Cómo verla

```bash
npm install
npm run dev
```

Abre la dirección que imprime Vite (por defecto `http://127.0.0.1:5173`).

Para generar la versión que se puede publicar:

```bash
npm run build
npm run preview
```

El resultado queda en `dist/`. Puedes subirlo a cualquier hosting de archivos estáticos.

Enlaces directos a una ficha: `?ficha=barranquero`, `?ficha=titiribi`, `?ficha=tigrilla` o `?ficha=proxima`. En escritorio la ficha es un panel al lado del mapa. En el celular es una lámina inferior.

## Cómo sumar una especie

1. Copia `src/data/plantilla-especie.json` a `src/data/especies/nombre-corto.json`. El nombre del archivo puede ser el que quieras; la página lee todos los `.json` de esa carpeta.
2. Cambia `nombreComun` (si lo dejas en `REEMPLAZAR`, el archivo se ignora). El `id` es corto y no se repite. No uses `proxima`: esa palabra está reservada para el hueco.
3. Pon `pieza` con el número de orden (1, 2, 3…). La galería y el mapa se ordenan solos.
4. `estado` es `creado` o `en preparación`.
5. Escribe `descripcion` solo con datos que ya estén en la ficha científica. No inventes medidas, lugares ni abundancia.
6. Guarda la ilustración en `public/especies/` (webp) y apunta `ilustracion` a esa ruta, por ejemplo `/especies/mi-especie.webp`. Si hay reverso, llena `reverso`. Si no hay, borra esas dos claves.
7. Elige el mapa:
   - **Puntos**, para una especie común: `"tipo": "puntos"` y unos pocos centros de zona, ya redondeados. No pegues la coordenada exacta de un individuo.
   - **Zona**, si la especie está amenazada o su ubicación es sensible: `"tipo": "zona"`, `"sensible": true` y un polígono amplio. La página la dibuja rayada y **no pone un pin**. Si alguien deja puntos en una especie sensible, el mapa no los dibuja.
8. No hace falta tocar `index.html`, el mapa ni los estilos. Al recargar, la especie aparece en la galería, en los botones del mapa y, si tiene geometría, sobre el valle.

El hueco «Próxima especie» se queda en la página. No es un archivo de datos.

## Formato de cada especie

```json
{
  "id": "barranquero",
  "pieza": 1,
  "nombreComun": "Barranquero andino",
  "nombreCientifico": "Momotus aequatorialis",
  "estado": "creado",
  "producto": "Postal 10 × 15 cm",
  "detalle": "30 copias impresas",
  "descripcion": "Dos o tres líneas, solo con datos de la ficha.",
  "ilustracion": "/especies/barranquero-frente.webp",
  "ilustracionAlt": "Texto alternativo de la imagen.",
  "leyendaIlustracion": "Postal impresa, frente",
  "reverso": "/especies/barranquero-reverso.webp",
  "reversoAlt": "Texto alternativo del reverso.",
  "color": "#4A6B2A",
  "licenciaNota": "Texto CC0 en llano.",
  "sensible": false,
  "mapa": {
    "tipo": "puntos",
    "aviso": "Cada punto es el centro de una zona amplia, no un sitio exacto.",
    "fuente": "GBIF",
    "cita": "Consulta, fecha y enlace.",
    "puntos": [{ "lat": 6.275, "lng": -75.525, "municipio": "Medellín" }]
  }
}
```

Para una zona, `mapa` se ve así (el anillo es `[lat, lng]`):

```json
"mapa": {
  "tipo": "zona",
  "aviso": "Zona amplia a propósito. No es un punto ni una invitación a buscarla.",
  "poligono": [[6.3, -75.55], [6.2, -75.47], [6.1, -75.58]]
}
```

## Mapa

- Mapa base: teselas de OpenStreetMap, con la atribución visible.
- Límites de los diez municipios (Barbosa, Girardota, Copacabana, Bello, Medellín, Itagüí, Envigado, Sabaneta, La Estrella y Caldas): relaciones administrativas de OpenStreetMap (nivel 6), obtenidas con Nominatim el 7 de diciembre de 2026 y simplificadas. Están en `public/mapa/municipios.geojson`, licencia ODbL. Si ese archivo no carga, el mapa dibuja un rectángulo del valle.

## Puntos de las aves

Consulta a GBIF del 7 de diciembre de 2026. Se contaron los registros con coordenada, sin problema geoespacial, en Colombia, dentro de celdas de 0,05° (unos 5,5 km) que tocan los diez municipios.

- Barranquero andino, *Momotus aequatorialis*, taxonKey [2475311](https://www.gbif.org/species/2475311).
- Titiribí pechirrojo, *Pyrocephalus rubinus*, taxonKey [2483647](https://www.gbif.org/species/2483647).

El punto que se publica es el centro de la celda, y solo si ese centro cae dentro de un municipio. No es la coordenada de un individuo. No se muestra el conteo: depende de quién sale a observar, no de cuántos animales hay.

## Tigrilla

La tigrilla lanuda andina (*Leopardus pardinoides*) está amenazada: en Colombia figura como vulnerable bajo el nombre *Leopardus tigrinus*, y CITES la incluye en el Apéndice I, también con ese nombre. En el mapa solo hay una mancha rayada sobre las laderas boscosas del oriente y del sur de Envigado y de Medellín. No hay pin, ni veredas, ni cámaras. La ficha del proyecto documenta registros en otros municipios del valle; aquí no se marcan.

## Lo que no quedó documentado en los archivos de esta página

- La ficha científica completa del barranquero andino no venía en Markdown. El texto de su ficha sale del reverso de la postal impresa (la bitácora la da por validada el 1 de diciembre de 2026): tamaño, mancha del pecho, raquetas, túnel en el barranco y el tipo de bosque del valle.
- No hay en esos papeles una lista de sitios locales del barranquero. Por eso sus puntos salen solo de GBIF, agrupados.
- De la tigrilla no se publican coordenadas. La mancha es un área gruesa dibujada sobre los límites municipales, no sobre un registro.

## Contacto

No hay formulario. El correo `nativomde@atomika.co` es un enlace `mailto`: esta página no recoge ni envía datos.

## Licencia

Las ilustraciones del proyecto son CC0, como se explica en la página. El código de este sitio se puede reutilizar (MIT). Las fuentes (Fraunces, Inter, Oswald, Cormorant Garamond) van con la licencia SIL Open Font License. Los límites y el mapa base son de OpenStreetMap (ODbL).
