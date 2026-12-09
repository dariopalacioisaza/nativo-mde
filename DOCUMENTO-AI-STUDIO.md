# Nativo MDE — documento para seguir en AI Studio

Este texto reúne lo que hace el sitio, cómo está armado y el código. Sirve para pegarlo en Google AI Studio y seguir el proyecto sin perder el contexto. El diseño y el comportamiento son los de la rama `cursor/nativo-mde-landing-7956`.

## Propósito

Nativo MDE, de Darío Palacio (Medellín), vuelve visible y querida la fauna y la flora nativas del valle de Aburrá. Cada símbolo es una especie ilustrada. Hoy son postales de 10 × 15 cm. Más adelante pueden ser estampitas y otros formatos. Cada pieza se nombra con rigor y la ilustración se publica en CC0: cualquiera puede usarla, copiarla, modificarla y hasta venderla, sin pedir permiso ni atribuir.

El sitio es estático, en español de Colombia, de tú. No hay formulario: el contacto es un enlace de correo y la página no recoge datos.

## Secciones, en el orden del wireframe

1. **Hero.** Kicker «Medellín y el valle de Aburrá», título «Símbolos naturales ilustrados del valle», el párrafo de las postales CC0, botones «Ver el mapa» y «Ver la galería», y la postal del barranquero (pieza N.º 1).
2. **Qué es Nativo MDE.** Qué es el proyecto y el paso especie nativa → ilustración → pieza CC0.
3. **Qué buscamos.** Que la gente vea y quiera la fauna y la flora nativa, con tres pilares: abiertos, reutilizables y validados científicamente.
4. **Mapa de especies activadas.** Los diez municipios con sus límites reales. Puntos de las aves. Zona rayada de la tigrilla, sin pin. Hueco «Próxima especie», no anclado a un municipio. Leyenda de estados.
5. **Ficha.** Se abre al tocar un punto, la zona, una tarjeta de la galería o un enlace `?ficha=`. En escritorio es un panel al lado del mapa. En el celular es una lámina fija abajo. Se cierra con × o Escape. Trae nombre común, nombre científico, ilustración, N.º de pieza, producto, estado, licencia, una descripción corta, el aviso del mapa y la nota CC0.
6. **Galería de piezas.** Barranquero N.º 1, titiribí N.º 2, tigrilla N.º 3 (en preparación) y el hueco de la próxima. La tarjeta del hueco no abre ficha; el hueco del mapa y `?ficha=proxima` sí.
7. **Licencia CC0, en llano.** Puedes usarlas, copiarlas, modificarlas y usarlas comercialmente, sin permiso ni atribución. No es el texto legal completo.
8. **Contacto.** Correo `nativomde@atomika.co`. Sin formulario.

Enlaces: `?ficha=barranquero`, `?ficha=titiribi`, `?ficha=tigrilla`, `?ficha=proxima`.

## Decisiones de diseño

- Paleta de la guía de estilo: tinta `#14181A`, verde profundo `#1E3B2C`, oliva `#4A6B2A`, turquesa `#45B8D0` solo como filete (no como texto chico), tierra `#9C6B43`, papel `#F4EEDD`, rojo del titiribí `#C12716`.
- Fuentes libres: Fraunces en títulos, Oswald en «MDE» y rótulos, Inter en el texto, Cormorant Garamond en cursiva para el nombre científico.
- El wireframe marca la estructura. El color y la tipografía salen de la guía, no de la escala de grises del wireframe. Las notas numeradas del wireframe no van en la página.
- Mapa con Leaflet y teselas de OpenStreetMap (atribución visible). Los límites son un GeoJSON de las relaciones administrativas de OSM, nivel 6, vía Nominatim, simplificado. Si ese archivo no carga, se dibuja un rectángulo del valle.
- La rueda del mouse no hace zoom hasta que se hace clic en el mapa, para que la página se pueda desplazar.
- No hay logos de instituciones.

## Decisiones de contenido

- Pieza N.º 1: barranquero andino, *Momotus aequatorialis*, estado creado, postal impresa, 30 copias.
- Pieza N.º 2: titiribí pechirrojo, *Pyrocephalus rubinus*, estado creado, postal impresa, 30 copias. El nombre lleva tilde, como la postal y la ficha.
- Pieza N.º 3: tigrilla lanuda andina, *Leopardus pardinoides*, en preparación. La imagen es una ruta de concepto, no la postal.
- Las descripciones usan solo datos de las fichas o, en el barranquero, del reverso impreso. No se inventan medidas ni sitios.
- El conteo de registros de GBIF no se muestra: depende de quién observa, no de cuántos animales hay.

## Modelo de datos

Cada especie es un JSON en `src/data/especies/`. La página los carga sola con `import.meta.glob`. No hay que tocar el HTML ni el mapa para sumar una. Si `nombreComun` es `REEMPLAZAR`, o el `id` es `plantilla` o `proxima`, el archivo se ignora.

`estado` solo puede ser `creado` o `en preparación`.

`mapa.tipo` es `puntos` o `zona`.

- En `puntos`, cada entrada es el centro de una zona (`lat`, `lng`) y, si se sabe, el `municipio`. No es la coordenada de un individuo.
- En `zona`, `poligono` es un anillo de `[lat, lng]`.

La plantilla está en `src/data/plantilla-especie.json`. Se copia a `src/data/especies/` y se llena. El `id` `proxima` está reservado para el hueco de la interfaz, que no es un archivo de especie.

## Especies sensibles

La tigrilla es un felino amenazado. En Colombia figura como vulnerable bajo el nombre *Leopardus tigrinus*. CITES la incluye en el Apéndice I, también con ese nombre. Como *Leopardus pardinoides* aún no tiene evaluación propia en la UICN.

Reglas en el sitio:

- `"sensible": true`.
- `"mapa": { "tipo": "zona", ... }`. Nada de puntos.
- Si alguien deja puntos en una especie sensible, el mapa no los dibuja.
- La zona se pinta rayada, con borde discontinuo, y un rótulo «Zona generalizada / sin punto exacto». No hay pin.
- El aviso dice que la mancha es amplia a propósito, que cubre laderas boscosas del oriente y del sur de Envigado y de Medellín, y que no es una invitación a buscarla.
- No se nombran veredas, cámaras ni coordenadas. La ficha científica sí tiene registros en otros municipios (Caldas, Sabaneta, Itagüí y otros); en el mapa no se marcan.

## Fuentes de GBIF

Consulta del 7 de diciembre de 2026. Registros con coordenada, sin problema geoespacial, en Colombia, contados por celdas de 0,05° (unos 5,5 km) que tocan los diez municipios. El punto publicado es el centro de la celda, y solo si ese centro cae dentro de un municipio.

- Barranquero andino, *Momotus aequatorialis*, taxonKey 2475311. https://www.gbif.org/species/2475311
- Titiribí pechirrojo, *Pyrocephalus rubinus*, taxonKey 2483647. https://www.gbif.org/species/2483647

Puntos del barranquero: La Estrella (6.125, -75.625), Envigado (6.175, -75.575), Caldas (6.025, -75.575), Medellín (6.275, -75.525) y Medellín (6.325, -75.675).

Puntos del titiribí: Medellín (6.275, -75.575), Medellín (6.225, -75.575), Itagüí (6.175, -75.625), Copacabana (6.325, -75.525) y Barbosa (6.475, -75.325).

## Cómo correrlo

Hace falta Node.js.

```bash
npm install
npm run dev
```

La dirección por defecto es http://127.0.0.1:5173

Para la versión estática:

```bash
npm run build
npm run preview
```

`npm run build` revisa TypeScript y deja el sitio en `dist/`.

## Lo que quedó pendiente o sin documentar

- La ficha científica completa del barranquero no estaba en Markdown entre los archivos del encargo. El texto de su ficha sale del reverso de la postal impresa, que la bitácora da por validado el 1 de diciembre de 2026.
- No había una lista local de sitios del barranquero. Sus puntos son solo de GBIF, agrupados.
- La tigrilla no tiene coordenadas públicas en el sitio. La mancha es un área gruesa sobre los límites de Envigado y de Medellín, no un registro de cámara.
- No hay tienda, precios en la página, formulario ni dominio publicado.
- El hueco «Próxima especie» sigue vacío a propósito.
- Las imágenes webp de este paquete no son los archivos binarios originales del primer build (esa copia ya no estaba en el disco). El frente del barranquero y la tigrilla se recortaron de las capturas de la página, así que se ven bien al tamaño del sitio y se ablandan si se agrandan mucho. El frente del titiribí y los dos reversos se sacaron de los PDF de imprenta, recortados para quitar marcas de corte. El código que las muestra no cambió.

## Código fuente

A continuación va el texto completo de cada archivo que no es una imagen. Las capturas (`.png`) y las ilustraciones (`.webp`) van en el zip, no aquí.


## `.gitignore`

```
node_modules
dist
.DS_Store
*.local
```

## `LICENSE`

```
MIT License

Copyright (c) 2026 Darío Palacio

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## `README.md`

```md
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
```

## `index.html`

```html
<!DOCTYPE html>
<html lang="es-CO">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Nativo MDE — Símbolos naturales del valle de Aburrá</title>
  <meta name="description" content="Nativo MDE ilustra especies nativas de Medellín y el valle de Aburrá y las publica en CC0. Postales de 10 × 15 cm, un mapa del valle y fichas revisadas.">
  <meta property="og:title" content="Nativo MDE">
  <meta property="og:description" content="Símbolos naturales ilustrados de Medellín y el valle de Aburrá, con licencia CC0.">
  <meta property="og:locale" content="es_CO">
  <meta property="og:type" content="website">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
</head>
<body>
  <a class="saltar" href="#contenido">Saltar al contenido</a>

  <header class="cabecera" id="cabecera">
    <div class="wrap cabecera-inner">
      <a class="logo" href="#inicio">
        <span class="logo-marca">
          <span class="logo-nativo">Nativo</span>
          <span class="logo-mde">MDE</span>
        </span>
        <span class="logo-sub">Valle de Aburrá</span>
      </a>
      <button class="btn-menu" type="button" id="btn-menu" aria-expanded="false" aria-controls="nav-principal">Menú</button>
      <nav class="nav" id="nav-principal" aria-label="Secciones">
        <a href="#que-es">Qué es</a>
        <a href="#que-buscamos">Qué buscamos</a>
        <a href="#mapa">Mapa</a>
        <a href="#galeria">Galería</a>
        <a href="#licencia">Licencia</a>
        <a href="#contacto">Contacto</a>
      </nav>
    </div>
  </header>

  <main id="contenido">
    <section class="hero" id="inicio" aria-labelledby="hero-titulo">
      <div class="wrap hero-grid">
        <div>
          <p class="kicker">Medellín y el valle de Aburrá</p>
          <h1 id="hero-titulo">Símbolos naturales ilustrados del valle</h1>
          <p class="lead">Nativo MDE convierte especies nativas de Medellín y el valle de Aburrá en piezas ilustradas con licencia CC0. Hoy son postales de 10 × 15 cm; más adelante, estampitas y otros formatos.</p>
          <div class="acciones">
            <a class="btn btn-solido" href="#mapa">Ver el mapa</a>
            <a class="btn" href="#galeria">Ver la galería</a>
          </div>
        </div>
        <figure class="postal">
          <img src="/especies/barranquero-frente.webp" width="864" height="1152" alt="Frente de la postal del barranquero andino: el ave sobre una rama, con un pueblo del valle al fondo.">
          <figcaption>Pieza N.º 1 · Barranquero andino<br><span class="sci">Momotus aequatorialis</span></figcaption>
        </figure>
      </div>
    </section>

    <section class="seccion" id="que-es" aria-labelledby="tit-que-es">
      <div class="wrap">
        <p class="kicker">El proyecto</p>
        <h2 id="tit-que-es">Qué es Nativo MDE</h2>
        <div class="texto">
          <p>Nativo MDE es un proyecto de símbolos naturales ilustrados de Medellín y el valle de Aburrá. Cada pieza parte de una especie nativa, se ilustra y se publica con licencia CC0, para que puedas usarla con libertad.</p>
          <p>El formato con el que empezamos es la postal de 10 × 15 cm. Con el tiempo se sumarán estampitas y otros productos, siempre con la misma licencia abierta.</p>
        </div>
        <div class="proceso" aria-label="De la especie a la pieza">
          <div class="proceso-paso">
            <h3>Especie nativa</h3>
            <p>Fauna o flora del valle, identificada con rigor.</p>
          </div>
          <div class="proceso-flecha" aria-hidden="true">→</div>
          <div class="proceso-paso">
            <h3>Ilustración</h3>
            <p>Un símbolo dibujado a partir de esa especie.</p>
          </div>
          <div class="proceso-flecha" aria-hidden="true">→</div>
          <div class="proceso-paso">
            <h3>Pieza CC0</h3>
            <p>Postal 10 × 15 cm, libre para reutilizar.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="seccion" id="que-buscamos" aria-labelledby="tit-buscamos">
      <div class="wrap">
        <p class="kicker">El propósito</p>
        <h2 id="tit-buscamos">Qué buscamos</h2>
        <p class="lead">Queremos que veas y quieras la fauna y la flora nativa del valle, con símbolos abiertos, reutilizables y validados científicamente.</p>
        <div class="pilares">
          <article class="pilar">
            <span class="num">1</span>
            <h3>Abiertos</h3>
            <p>Cada ilustración se publica con licencia CC0: el símbolo queda en dominio público.</p>
          </article>
          <article class="pilar">
            <span class="num">2</span>
            <h3>Reutilizables</h3>
            <p>Puedes copiarlo, modificarlo y usarlo, incluso con fines comerciales, sin pedir permiso.</p>
          </article>
          <article class="pilar">
            <span class="num">3</span>
            <h3>Validados científicamente</h3>
            <p>Cada especie se nombra con su nombre común y científico, y se trata con rigor.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="seccion seccion-mapa" id="mapa" aria-labelledby="tit-mapa">
      <div class="wrap">
        <p class="kicker">Valle de Aburrá · diez municipios</p>
        <h2 id="tit-mapa">Mapa de especies activadas</h2>
        <p class="lead mapa-intro">Toca un marcador para abrir la ficha de la especie. Los puntos de las aves son zonas de varios kilómetros, no el sitio exacto de un individuo. La tigrilla, que está amenazada, solo aparece como una zona rayada.</p>

        <div class="mapa-layout" id="mapa-layout">
          <div class="mapa-marco">
            <div class="mapa-toolbar">
              <p>Barbosa, Girardota, Copacabana, Bello, Medellín, Itagüí, Envigado, Sabaneta, La Estrella y Caldas. Límites de OpenStreetMap, simplificados.</p>
              <div class="norte" aria-hidden="true">
                <span class="norte-flecha">▲</span>
                <span>N</span>
              </div>
            </div>
            <div id="mapa-canvas" role="region" aria-label="Mapa del valle de Aburrá"></div>
            <button class="hueco" type="button" data-ficha="proxima">
              <span class="pin-hueco" aria-hidden="true"></span>
              <span>
                <strong>Próxima especie</strong>
                <em>Hueco reservado, sin municipio</em>
              </span>
            </button>

            <div class="leyenda" aria-label="Leyenda de estados">
              <span class="leyenda-item"><span class="sim sim--creado" aria-hidden="true"></span> Creado</span>
              <span class="leyenda-item"><span class="sim sim--prep" aria-hidden="true"></span> En preparación</span>
              <span class="leyenda-item"><span class="sim sim--prox" aria-hidden="true"></span> Próxima especie</span>
              <span class="leyenda-item"><span class="sim sim--zona" aria-hidden="true"></span> Zona generalizada (especie amenazada)</span>
            </div>
            <div class="fichas-rapidas" id="fichas-rapidas" aria-label="Abrir una ficha"></div>
            <div class="avisos-mapa">
              <p class="aviso">Los puntos de las aves son centros de celdas de unos 5 km, con registros públicos de GBIF agrupados el 7 de diciembre de 2026. No son un avistamiento exacto.</p>
              <p class="aviso">La tigrilla lanuda andina es una especie amenazada: se muestra solo como <strong>zona generalizada</strong>, nunca con un punto.</p>
            </div>
          </div>

          <aside class="ficha" id="ficha" hidden aria-labelledby="ficha-comun">
            <div class="ficha-asa" aria-hidden="true"></div>
            <div class="ficha-top">
              <div>
                <p class="ficha-kicker">Ficha de especie</p>
                <h3 id="ficha-comun" tabindex="-1"></h3>
                <p class="nombre-cientifico" id="ficha-cientifico"></p>
              </div>
              <button class="btn-cerrar" type="button" id="ficha-cerrar" aria-label="Cerrar ficha">×</button>
            </div>
            <div class="ficha-cuerpo">
              <div class="ficha-foto">
                <img id="ficha-img" alt="" width="400" height="600">
                <div class="ficha-vacio" id="ficha-vacio" hidden>Aún sin ilustrar</div>
                <p class="ph-cap" id="ficha-cap"></p>
                <button class="btn-texto" type="button" id="ficha-lado" hidden>Ver el reverso</button>
              </div>
              <dl>
                <dt>N.º de pieza</dt>
                <dd id="ficha-pieza"></dd>
                <dt>Producto</dt>
                <dd id="ficha-producto"></dd>
                <dt>Estado</dt>
                <dd><span class="estado" id="ficha-estado"></span></dd>
                <dt>Licencia</dt>
                <dd>CC0 · dominio público</dd>
              </dl>
            </div>
            <p class="ficha-desc" id="ficha-desc"></p>
            <p class="aviso ficha-aviso" id="ficha-aviso" hidden></p>
            <p class="ficha-cc0" id="ficha-nota"></p>
          </aside>
        </div>
      </div>
    </section>

    <section class="seccion" id="galeria" aria-labelledby="tit-galeria">
      <div class="wrap">
        <p class="kicker">Piezas</p>
        <h2 id="tit-galeria">Galería de piezas</h2>
        <p class="lead">Las piezas activadas hasta ahora, más el lugar reservado para la próxima especie.</p>
        <div class="galeria" id="galeria-grid">
          <div class="tarjeta tarjeta--prox">
            <div class="ph-vacio" aria-hidden="true"><span>Próxima</span></div>
            <h3>Próxima especie</h3>
            <span class="nombre-cientifico">Aún no activada</span>
            <div class="tarjeta-meta">
              <span>Aún sin número</span>
              <span>Hueco reservado en la galería</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="seccion" id="licencia" aria-labelledby="tit-licencia">
      <div class="wrap">
        <p class="kicker">Uso libre</p>
        <h2 id="tit-licencia">Licencia CC0, en llano</h2>
        <div class="cc0-caja">
          <p>Todas las ilustraciones de Nativo MDE se publican bajo licencia CC0 (dominio público). En términos sencillos: <strong>puedes usarlas, copiarlas, modificarlas e incluso usarlas comercialmente, sin pedir permiso ni atribuir</strong>.</p>
          <ul class="cc0-lista">
            <li>Puedes usarlas</li>
            <li>Puedes copiarlas</li>
            <li>Puedes modificarlas</li>
            <li>Puedes usarlas comercialmente</li>
            <li>No hace falta pedir permiso</li>
            <li>No hace falta atribuir la autoría</li>
          </ul>
          <p class="cc0-pie">Esto explica la idea en llano. No es el texto legal completo de CC0, ni un consejo jurídico. La licencia cubre la ilustración.</p>
        </div>
      </div>
    </section>

    <section class="seccion" id="contacto" aria-labelledby="tit-contacto">
      <div class="wrap">
        <p class="kicker">Escribirnos</p>
        <h2 id="tit-contacto">Contacto</h2>
        <p class="lead">Si quieres escribirle al proyecto, usa el correo. Desde esta página no se recoge ningún dato: no hay formulario.</p>
        <div class="contacto-caja">
          <p class="contacto-quien">Darío Palacio · Medellín, Colombia</p>
          <a class="contacto-correo" href="mailto:nativomde@atomika.co">nativomde@atomika.co</a>
          <div class="acciones">
            <a class="btn btn-solido" href="mailto:nativomde@atomika.co">Escribir un correo</a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="pie">
    <div class="wrap pie-inner">
      <p><strong>Nativo MDE</strong> · Símbolos naturales ilustrados de Medellín y el valle de Aburrá</p>
      <p>Un proyecto de Darío Palacio.</p>
      <p class="pie-mapa">Mapa base © colaboradores de OpenStreetMap. Límites municipales © OpenStreetMap (ODbL), vía Nominatim, simplificados. Puntos de aves: GBIF, 7 de diciembre de 2026, agrupados en celdas de unos 5 km.</p>
    </div>
  </footer>

  <script type="module" src="/src/main.ts"></script>
</body>
</html>
```

## `package-lock.json`

```json
{
  "name": "nativo-mde",
  "version": "0.1.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "nativo-mde",
      "version": "0.1.0",
      "dependencies": {
        "@fontsource-variable/fraunces": "^5.2.8",
        "@fontsource-variable/inter": "^5.2.8",
        "@fontsource/cormorant-garamond": "^5.2.8",
        "@fontsource/oswald": "^5.2.8",
        "leaflet": "^1.9.4"
      },
      "devDependencies": {
        "@types/leaflet": "^1.9.21",
        "typescript": "^5.9.3",
        "vite": "^6.4.1"
      }
    },
    "node_modules/@esbuild/aix-ppc64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/aix-ppc64/-/aix-ppc64-0.25.12.tgz",
      "integrity": "sha512-Hhmwd6CInZ3dwpuGTF8fJG6yoWmsToE+vYgD4nytZVxcu1ulHpUQRAB1UJ8+N1Am3Mz4+xOByoQoSZf4D+CpkA==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "aix"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-arm": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm/-/android-arm-0.25.12.tgz",
      "integrity": "sha512-VJ+sKvNA/GE7Ccacc9Cha7bpS8nyzVv0jdVgwNDaR4gDMC/2TTRc33Ip8qrNYUcpkOHUT5OZ0bUcNNVZQ9RLlg==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm64/-/android-arm64-0.25.12.tgz",
      "integrity": "sha512-6AAmLG7zwD1Z159jCKPvAxZd4y/VTO0VkprYy+3N2FtJ8+BQWFXU+OxARIwA46c5tdD9SsKGZ/1ocqBS/gAKHg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/android-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/android-x64/-/android-x64-0.25.12.tgz",
      "integrity": "sha512-5jbb+2hhDHx5phYR2By8GTWEzn6I9UqR11Kwf22iKbNpYrsmRB18aX/9ivc5cabcUiAT/wM+YIZ6SG9QO6a8kg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/darwin-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-arm64/-/darwin-arm64-0.25.12.tgz",
      "integrity": "sha512-N3zl+lxHCifgIlcMUP5016ESkeQjLj/959RxxNYIthIg+CQHInujFuXeWbWMgnTo4cp5XVHqFPmpyu9J65C1Yg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/darwin-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-x64/-/darwin-x64-0.25.12.tgz",
      "integrity": "sha512-HQ9ka4Kx21qHXwtlTUVbKJOAnmG1ipXhdWTmNXiPzPfWKpXqASVcWdnf2bnL73wgjNrFXAa3yYvBSd9pzfEIpA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/freebsd-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-arm64/-/freebsd-arm64-0.25.12.tgz",
      "integrity": "sha512-gA0Bx759+7Jve03K1S0vkOu5Lg/85dou3EseOGUes8flVOGxbhDDh/iZaoek11Y8mtyKPGF3vP8XhnkDEAmzeg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/freebsd-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-x64/-/freebsd-x64-0.25.12.tgz",
      "integrity": "sha512-TGbO26Yw2xsHzxtbVFGEXBFH0FRAP7gtcPE7P5yP7wGy7cXK2oO7RyOhL5NLiqTlBh47XhmIUXuGciXEqYFfBQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-arm": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm/-/linux-arm-0.25.12.tgz",
      "integrity": "sha512-lPDGyC1JPDou8kGcywY0YILzWlhhnRjdof3UlcoqYmS9El818LLfJJc3PXXgZHrHCAKs/Z2SeZtDJr5MrkxtOw==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm64/-/linux-arm64-0.25.12.tgz",
      "integrity": "sha512-8bwX7a8FghIgrupcxb4aUmYDLp8pX06rGh5HqDT7bB+8Rdells6mHvrFHHW2JAOPZUbnjUpKTLg6ECyzvas2AQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-ia32": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ia32/-/linux-ia32-0.25.12.tgz",
      "integrity": "sha512-0y9KrdVnbMM2/vG8KfU0byhUN+EFCny9+8g202gYqSSVMonbsCfLjUO+rCci7pM0WBEtz+oK/PIwHkzxkyharA==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-loong64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-loong64/-/linux-loong64-0.25.12.tgz",
      "integrity": "sha512-h///Lr5a9rib/v1GGqXVGzjL4TMvVTv+s1DPoxQdz7l/AYv6LDSxdIwzxkrPW438oUXiDtwM10o9PmwS/6Z0Ng==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-mips64el": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-mips64el/-/linux-mips64el-0.25.12.tgz",
      "integrity": "sha512-iyRrM1Pzy9GFMDLsXn1iHUm18nhKnNMWscjmp4+hpafcZjrr2WbT//d20xaGljXDBYHqRcl8HnxbX6uaA/eGVw==",
      "cpu": [
        "mips64el"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-ppc64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ppc64/-/linux-ppc64-0.25.12.tgz",
      "integrity": "sha512-9meM/lRXxMi5PSUqEXRCtVjEZBGwB7P/D4yT8UG/mwIdze2aV4Vo6U5gD3+RsoHXKkHCfSxZKzmDssVlRj1QQA==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-riscv64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-riscv64/-/linux-riscv64-0.25.12.tgz",
      "integrity": "sha512-Zr7KR4hgKUpWAwb1f3o5ygT04MzqVrGEGXGLnj15YQDJErYu/BGg+wmFlIDOdJp0PmB0lLvxFIOXZgFRrdjR0w==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-s390x": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-s390x/-/linux-s390x-0.25.12.tgz",
      "integrity": "sha512-MsKncOcgTNvdtiISc/jZs/Zf8d0cl/t3gYWX8J9ubBnVOwlk65UIEEvgBORTiljloIWnBzLs4qhzPkJcitIzIg==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/linux-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-x64/-/linux-x64-0.25.12.tgz",
      "integrity": "sha512-uqZMTLr/zR/ed4jIGnwSLkaHmPjOjJvnm6TVVitAa08SLS9Z0VM8wIRx7gWbJB5/J54YuIMInDquWyYvQLZkgw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/netbsd-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-arm64/-/netbsd-arm64-0.25.12.tgz",
      "integrity": "sha512-xXwcTq4GhRM7J9A8Gv5boanHhRa/Q9KLVmcyXHCTaM4wKfIpWkdXiMog/KsnxzJ0A1+nD+zoecuzqPmCRyBGjg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/netbsd-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-x64/-/netbsd-x64-0.25.12.tgz",
      "integrity": "sha512-Ld5pTlzPy3YwGec4OuHh1aCVCRvOXdH8DgRjfDy/oumVovmuSzWfnSJg+VtakB9Cm0gxNO9BzWkj6mtO1FMXkQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openbsd-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-arm64/-/openbsd-arm64-0.25.12.tgz",
      "integrity": "sha512-fF96T6KsBo/pkQI950FARU9apGNTSlZGsv1jZBAlcLL1MLjLNIWPBkj5NlSz8aAzYKg+eNqknrUJ24QBybeR5A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openbsd-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-x64/-/openbsd-x64-0.25.12.tgz",
      "integrity": "sha512-MZyXUkZHjQxUvzK7rN8DJ3SRmrVrke8ZyRusHlP+kuwqTcfWLyqMOE3sScPPyeIXN/mDJIfGXvcMqCgYKekoQw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/openharmony-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/openharmony-arm64/-/openharmony-arm64-0.25.12.tgz",
      "integrity": "sha512-rm0YWsqUSRrjncSXGA7Zv78Nbnw4XL6/dzr20cyrQf7ZmRcsovpcRBdhD43Nuk3y7XIoW2OxMVvwuRvk9XdASg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openharmony"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/sunos-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/sunos-x64/-/sunos-x64-0.25.12.tgz",
      "integrity": "sha512-3wGSCDyuTHQUzt0nV7bocDy72r2lI33QL3gkDNGkod22EsYl04sMf0qLb8luNKTOmgF/eDEDP5BFNwoBKH441w==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "sunos"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-arm64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-arm64/-/win32-arm64-0.25.12.tgz",
      "integrity": "sha512-rMmLrur64A7+DKlnSuwqUdRKyd3UE7oPJZmnljqEptesKM8wx9J8gx5u0+9Pq0fQQW8vqeKebwNXdfOyP+8Bsg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-ia32": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-ia32/-/win32-ia32-0.25.12.tgz",
      "integrity": "sha512-HkqnmmBoCbCwxUKKNPBixiWDGCpQGVsrQfJoVGYLPT41XWF8lHuE5N6WhVia2n4o5QK5M4tYr21827fNhi4byQ==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@esbuild/win32-x64": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-x64/-/win32-x64-0.25.12.tgz",
      "integrity": "sha512-alJC0uCZpTFrSL0CCDjcgleBXPnCrEAhTBILpeAp7M/OFgoqtAetfBzX0xM00MUsVVPpVjlPuMbREqnZCXaTnA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/@fontsource-variable/fraunces": {
      "version": "5.3.1",
      "resolved": "https://registry.npmjs.org/@fontsource-variable/fraunces/-/fraunces-5.3.1.tgz",
      "integrity": "sha512-/OitBdfr1lVvUPNyR/AYqc0qhzcA0woIXa+aaVj07oXBr9eTvKa7L9S9tpLTgW/9s6Ye6sZ9f+wSlmLGhGZO3g==",
      "license": "OFL-1.1",
      "funding": {
        "url": "https://github.com/sponsors/ayuhito"
      }
    },
    "node_modules/@fontsource-variable/inter": {
      "version": "5.3.1",
      "resolved": "https://registry.npmjs.org/@fontsource-variable/inter/-/inter-5.3.1.tgz",
      "integrity": "sha512-McJ04rv2/XRd98ijTMKdCTKTDn3DLEiKQ3ZwZ2/DZ+SZPLDVyBkmECYEOV322SwIljiiUzis+IZ6NxZ7+bUPQQ==",
      "license": "OFL-1.1",
      "funding": {
        "url": "https://github.com/sponsors/ayuhito"
      }
    },
    "node_modules/@fontsource/cormorant-garamond": {
      "version": "5.3.1",
      "resolved": "https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-5.3.1.tgz",
      "integrity": "sha512-p4s1hwOL1LRi3yttsa53gytDm1PwcBI7ImJ5K/IRtLOxajZCCaQKLsNPE6VBs4e2YL3WkB6vEMon5ocHqPeO6w==",
      "license": "OFL-1.1",
      "funding": {
        "url": "https://github.com/sponsors/ayuhito"
      }
    },
    "node_modules/@fontsource/oswald": {
      "version": "5.3.1",
      "resolved": "https://registry.npmjs.org/@fontsource/oswald/-/oswald-5.3.1.tgz",
      "integrity": "sha512-O361rZh0GFNCui7R9o8i2meojQS0u5INNqZdSk5hQ0lRRmoz5Ua4Q8qu2Bl2F97R7rz7oupTsQPeUW4rEwFPSw==",
      "license": "OFL-1.1",
      "funding": {
        "url": "https://github.com/sponsors/ayuhito"
      }
    },
    "node_modules/@rollup/rollup-android-arm-eabi": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm-eabi/-/rollup-android-arm-eabi-4.70.2.tgz",
      "integrity": "sha512-t2ZuK7AkeKqvSJFy2O48RnHVSCap7dx8B6F4WX31qNixIzjA5W/6y8biD/TYzQIUS1RGXULS9aN/QTladNYvBg==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-android-arm64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm64/-/rollup-android-arm64-4.70.2.tgz",
      "integrity": "sha512-jP0PcyRFimL5Nk7IUIfskwJUUTA27laEKbt354EEfr9kekXYK+0UbNdwlBDiyGjiU/ZGZ15ojlfnWxGwdko6DQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-android-x64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-x64/-/rollup-android-x64-4.70.2.tgz",
      "integrity": "sha512-oRZrsnMrE5a0kiXKpuPkHdRfyh+w/3hskWqBqkNeMHzfl8nclIro65G8qPaeOC/wAY6m7XyY05KqKB5jqVEM9g==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-darwin-arm64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-arm64/-/rollup-darwin-arm64-4.70.2.tgz",
      "integrity": "sha512-SSb71kxLAJB3Vn7Va5DMkviXTWlUbpHIyzC3LsEbogNpmfPTXQ1REyUWvBVDi39R5Qic0OuVvGnJolvFDkTEgw==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-darwin-x64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-x64/-/rollup-darwin-x64-4.70.2.tgz",
      "integrity": "sha512-rMqxfwXSb40YaUaK4hdLjHqueQ2l318ZZiqkpLF34jsLVEsFtEvqxaQd9FLIEQOn5tXbJq4stCHlIzwIectQGA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-arm64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-arm64/-/rollup-freebsd-arm64-4.70.2.tgz",
      "integrity": "sha512-k0cnYvbz44PjXrw14S1+4Q6qaEkYVo3XA6udL/OEh20g4lYA36E7KHeuOz4BNocfXgoj6Bj4tfTQ2xjBcN9d3w==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-x64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-x64/-/rollup-freebsd-x64-4.70.2.tgz",
      "integrity": "sha512-F+yoIX6eYyAaNVq36UxCsl8U836xPPUKhtWzkMRVn6NJ3S0ayjoLk6/ulHt+tcLHnTTjjq6N41Cct/Xjt4OR3w==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-gnueabihf": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-gnueabihf/-/rollup-linux-arm-gnueabihf-4.70.2.tgz",
      "integrity": "sha512-bNdH6+RTsUWe/VvRyllqLPaCR4yTe9IDRGRCghmOG+DU6AB8GoDmKzXk1ubX7mflMg+RrJac4lEfo2jtESvO6Q==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-musleabihf": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-musleabihf/-/rollup-linux-arm-musleabihf-4.70.2.tgz",
      "integrity": "sha512-8/i0QBmJPpo7ra6G+qrT1wonA6VOwlSLrco6omUAkO/t7h26KBt+QY8EJ+rkjl3abZXv+VepFFlDpIMPQpOz4w==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-gnu": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-gnu/-/rollup-linux-arm64-gnu-4.70.2.tgz",
      "integrity": "sha512-7N0oODcfehRXWASTezdL9XyuhWW5i1r8oLXF35NjzZQ6ZN5ibLl6LhXXdWBp7c+HjHk/NX8I2KBNYeNC6CbN1g==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-musl": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-musl/-/rollup-linux-arm64-musl-4.70.2.tgz",
      "integrity": "sha512-Et8LnMUk04f8yTmr/KRFb0oLdvXGWdgvX9Q5irj9DjSfTYskxNKL4pGGFyjixvEwliGfa9xV+MwLTnBLZWIYLA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-gnu": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-gnu/-/rollup-linux-loong64-gnu-4.70.2.tgz",
      "integrity": "sha512-lX8bDV1bXTnlcPfH8pNFsUQA1Tvv2I3tT4955LIfbeGOULC94YghMRX0QOggCLsMih/CrJ9iGX48GTHCdbGJTA==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-musl": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-musl/-/rollup-linux-loong64-musl-4.70.2.tgz",
      "integrity": "sha512-c6LMfmO1YWzVUH7UYVuvDlwHwTa6viSp8oANofp/Dj/0/5r4qwGpoBMeIA8+aM3tKkigCHSj8VXud8LiLwfEdA==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-gnu": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-gnu/-/rollup-linux-ppc64-gnu-4.70.2.tgz",
      "integrity": "sha512-hJplgP3RF5eHYL7KiXfbWifJLkKps6Pu520lW8BzAtXlbzjf0IieSwOeF6ox9vrvJNfmwLoWcoc3rOTgKvT+qA==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-musl": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-musl/-/rollup-linux-ppc64-musl-4.70.2.tgz",
      "integrity": "sha512-DRilJxV94TEQrSQffjjlW/KlgTjkQULqAp2cxhqgXgfm7Mhzy6KpKIsDMLBkKscbvFo/PQH5TUsSZqlPna478g==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-gnu": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-gnu/-/rollup-linux-riscv64-gnu-4.70.2.tgz",
      "integrity": "sha512-x/Ue14TIOJmUvggQ+feDEqqgl/8ZW6gxyu7O4SU8hepVTQxdOzDh2ZQ5UVPtnKW7V1I9ht2Wkj8byq9r6rOmZw==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-musl": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-musl/-/rollup-linux-riscv64-musl-4.70.2.tgz",
      "integrity": "sha512-3Taz86JM+x34Zf+BJuPHRwMYLJCjaGDlF3gJ9LbX0xnkccKnEyKXbdqkBED77ycb+PRzJ+S69dupqXafjA6ofg==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-s390x-gnu": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-s390x-gnu/-/rollup-linux-s390x-gnu-4.70.2.tgz",
      "integrity": "sha512-da6V4yX6vkGnOc+WoXzUeM4iRegANMay6avayeqbJpollnFjtZP7B5yJ5t1uf8XOW92dy123qY2p+HSqIN9qYA==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-gnu": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-gnu/-/rollup-linux-x64-gnu-4.70.2.tgz",
      "integrity": "sha512-CSinGpzV571qR8QVGzfWCcI2HTuy6iIA/xyJslHbaG10Cv4nD7aGklxLwJNozEmE6kxe2zPsKp1MC2HTW73meA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-musl": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-musl/-/rollup-linux-x64-musl-4.70.2.tgz",
      "integrity": "sha512-uhtiRvJqcPLps5d/TvZYrABzf4ZRmJf3iTxy5cvTK1PtoQpGQ6EWiYobTEDm1eeCV9JkUbw/aP4hnH1fgbQDMA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-openbsd-x64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openbsd-x64/-/rollup-openbsd-x64-4.70.2.tgz",
      "integrity": "sha512-Bza72d37IuR+udHsNpFsWkKbN5p1/31F7+TGNs5hTaEs1WUMz/eqiOqE1biRbN3UI6aFwTlEhzimm1zBPbV/1Q==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ]
    },
    "node_modules/@rollup/rollup-openharmony-arm64": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openharmony-arm64/-/rollup-openharmony-arm64-4.70.2.tgz",
      "integrity": "sha512-GvguwhdgW8jvTalttw70lDBA9Jtv3QFtx0jwuXVBVE9OlWYsF11ZruXzt0+3sGvYvoO6+cpHUyf3NuZrQOMw2w==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openharmony"
      ]
    },
    "node_modules/@rollup/rollup-win32-arm64-msvc": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-arm64-msvc/-/rollup-win32-arm64-msvc-4.70.2.tgz",
      "integrity": "sha512-TtDhsLymrOifQgi/U36WI2R0wJp9/HghVfOu8C/OV8VB3Ovx3vhZ3DkZjk+oSzI7e43tO17TMyAFfHiQaBpWHg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-ia32-msvc": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-ia32-msvc/-/rollup-win32-ia32-msvc-4.70.2.tgz",
      "integrity": "sha512-ZAAaW6BzCpQsd40K9e3cxkIpFlg/3wu55CY4RKyzeDz59ZyWO/oLfkS93H6Bsu93EBIc5a4cz6GE6stoAYf4gQ==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-gnu": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-gnu/-/rollup-win32-x64-gnu-4.70.2.tgz",
      "integrity": "sha512-HkIOZn435tTnyQBjlXojU32zLcbX+AWOag/t0qezkcOgoSuh5MH3R0dZha1wp9TSFizyq4L2lPij/BlUvaDz9A==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-msvc": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-msvc/-/rollup-win32-x64-msvc-4.70.2.tgz",
      "integrity": "sha512-X7FT0rNtt+BsMBV4A3pIK2TRbyfS1LwslTz0qw7cThJ4FUQntijz4DdMpFHE+Xf3bs+L+v1wofO59bSFCNDvHA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@types/estree": {
      "version": "1.0.11",
      "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.11.tgz",
      "integrity": "sha512-YBdNe5JcjYR0sPhJW1QIeRCmI11YhYvaRuGCs9+WCeTTb+Yhb2BE2XMe5/wAqF10FK5g3+q1PDhQABfT7aX0gg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@types/geojson": {
      "version": "7946.0.16",
      "resolved": "https://registry.npmjs.org/@types/geojson/-/geojson-7946.0.16.tgz",
      "integrity": "sha512-6C8nqWur3j98U6+lXDfTUWIfgvZU+EumvpHKcYjujKH7woYyLj2sUmff0tRhrqM7BohUw7Pz3ZB1jj2gW9Fvmg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@types/leaflet": {
      "version": "1.9.23",
      "resolved": "https://registry.npmjs.org/@types/leaflet/-/leaflet-1.9.23.tgz",
      "integrity": "sha512-rpvCoR7fQ2I4tFGIDjuyRAXl25e9YiJ9eE7AdJY5aJF8tkgg4ph3fRb9zafM6ZB1YO5LYziZQwh/vW3IOat/+Q==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/geojson": "*"
      }
    },
    "node_modules/esbuild": {
      "version": "0.25.12",
      "resolved": "https://registry.npmjs.org/esbuild/-/esbuild-0.25.12.tgz",
      "integrity": "sha512-bbPBYYrtZbkt6Os6FiTLCTFxvq4tt3JKall1vRwshA3fdVztsLAatFaZobhkBC8/BrPetoa0oksYoKXoG4ryJg==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "bin": {
        "esbuild": "bin/esbuild"
      },
      "engines": {
        "node": ">=18"
      },
      "optionalDependencies": {
        "@esbuild/aix-ppc64": "0.25.12",
        "@esbuild/android-arm": "0.25.12",
        "@esbuild/android-arm64": "0.25.12",
        "@esbuild/android-x64": "0.25.12",
        "@esbuild/darwin-arm64": "0.25.12",
        "@esbuild/darwin-x64": "0.25.12",
        "@esbuild/freebsd-arm64": "0.25.12",
        "@esbuild/freebsd-x64": "0.25.12",
        "@esbuild/linux-arm": "0.25.12",
        "@esbuild/linux-arm64": "0.25.12",
        "@esbuild/linux-ia32": "0.25.12",
        "@esbuild/linux-loong64": "0.25.12",
        "@esbuild/linux-mips64el": "0.25.12",
        "@esbuild/linux-ppc64": "0.25.12",
        "@esbuild/linux-riscv64": "0.25.12",
        "@esbuild/linux-s390x": "0.25.12",
        "@esbuild/linux-x64": "0.25.12",
        "@esbuild/netbsd-arm64": "0.25.12",
        "@esbuild/netbsd-x64": "0.25.12",
        "@esbuild/openbsd-arm64": "0.25.12",
        "@esbuild/openbsd-x64": "0.25.12",
        "@esbuild/openharmony-arm64": "0.25.12",
        "@esbuild/sunos-x64": "0.25.12",
        "@esbuild/win32-arm64": "0.25.12",
        "@esbuild/win32-ia32": "0.25.12",
        "@esbuild/win32-x64": "0.25.12"
      }
    },
    "node_modules/fdir": {
      "version": "6.5.0",
      "resolved": "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz",
      "integrity": "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12.0.0"
      },
      "peerDependencies": {
        "picomatch": "^3 || ^4"
      },
      "peerDependenciesMeta": {
        "picomatch": {
          "optional": true
        }
      }
    },
    "node_modules/fsevents": {
      "version": "2.3.3",
      "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
      "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
      }
    },
    "node_modules/leaflet": {
      "version": "1.9.4",
      "resolved": "https://registry.npmjs.org/leaflet/-/leaflet-1.9.4.tgz",
      "integrity": "sha512-nxS1ynzJOmOlHp+iL3FyWqK89GtNL8U8rvlMOsQdTTssxZwCXh8N2NB3GDQOL+YR3XnWyZAxwQixURb+FA74PA==",
      "license": "BSD-2-Clause"
    },
    "node_modules/nanoid": {
      "version": "3.3.20",
      "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.20.tgz",
      "integrity": "sha512-uKdg2G3GNCKQn9byYOpxbGqrT2fGO5KRt5J/8b3pok8rT6qxGWF6hxMyJiEYtAf+FVyYuD9hRaDqX5uPFYJ4ZQ==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "bin": {
        "nanoid": "bin/nanoid.cjs"
      },
      "engines": {
        "node": "^10 || ^12 || ^13.7 || ^14 || >=15.0.1"
      }
    },
    "node_modules/picocolors": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/picomatch": {
      "version": "4.0.7",
      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.7.tgz",
      "integrity": "sha512-qcJu88Q2IWqJsDD529JKMdwGm/dvInW4HvQnRwiH9JtihJvzGOscDtHE3x1pBKeUOTysQ8kVmLnJ2kJu7yhcGA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "url": "https://github.com/sponsors/jonschlinkert"
      }
    },
    "node_modules/postcss": {
      "version": "8.5.34",
      "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.34.tgz",
      "integrity": "sha512-P1Qzj0XXZjMda74C7qiVnBG90UKNbyNUAOeQRBW8X63RsIMV57gevRqjnkELdwtZ/S2/uQFksJhmwuN8xShLPw==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/postcss"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "nanoid": "^3.3.20",
        "picocolors": "^1.1.1",
        "source-map-js": "^1.2.4"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      }
    },
    "node_modules/rollup": {
      "version": "4.70.2",
      "resolved": "https://registry.npmjs.org/rollup/-/rollup-4.70.2.tgz",
      "integrity": "sha512-6+idIKZmqEkR8ELcsr4nQJ9oGkfEaBGPaEsw3GsFup8xJU70JVPaC0g8gFjyOmF202cpa0EtcuYN8azhxNizVA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/estree": "^1.0.11"
      },
      "bin": {
        "rollup": "dist/bin/rollup"
      },
      "engines": {
        "node": ">=18.0.0",
        "npm": ">=8.0.0"
      },
      "optionalDependencies": {
        "@rollup/rollup-android-arm-eabi": "4.70.2",
        "@rollup/rollup-android-arm64": "4.70.2",
        "@rollup/rollup-android-x64": "4.70.2",
        "@rollup/rollup-darwin-arm64": "4.70.2",
        "@rollup/rollup-darwin-x64": "4.70.2",
        "@rollup/rollup-freebsd-arm64": "4.70.2",
        "@rollup/rollup-freebsd-x64": "4.70.2",
        "@rollup/rollup-linux-arm-gnueabihf": "4.70.2",
        "@rollup/rollup-linux-arm-musleabihf": "4.70.2",
        "@rollup/rollup-linux-arm64-gnu": "4.70.2",
        "@rollup/rollup-linux-arm64-musl": "4.70.2",
        "@rollup/rollup-linux-loong64-gnu": "4.70.2",
        "@rollup/rollup-linux-loong64-musl": "4.70.2",
        "@rollup/rollup-linux-ppc64-gnu": "4.70.2",
        "@rollup/rollup-linux-ppc64-musl": "4.70.2",
        "@rollup/rollup-linux-riscv64-gnu": "4.70.2",
        "@rollup/rollup-linux-riscv64-musl": "4.70.2",
        "@rollup/rollup-linux-s390x-gnu": "4.70.2",
        "@rollup/rollup-linux-x64-gnu": "4.70.2",
        "@rollup/rollup-linux-x64-musl": "4.70.2",
        "@rollup/rollup-openbsd-x64": "4.70.2",
        "@rollup/rollup-openharmony-arm64": "4.70.2",
        "@rollup/rollup-win32-arm64-msvc": "4.70.2",
        "@rollup/rollup-win32-ia32-msvc": "4.70.2",
        "@rollup/rollup-win32-x64-gnu": "4.70.2",
        "@rollup/rollup-win32-x64-msvc": "4.70.2",
        "fsevents": "~2.3.2"
      }
    },
    "node_modules/source-map-js": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.3.0.tgz",
      "integrity": "sha512-pdUVfIWcK0kCgK831ibqkZDcL7I9zljjOu0TQFnA+fiQ6y1CYqYB7RkTOHHO45FGMg5P/Mvk/+4ToQ7gAYAL5Q==",
      "dev": true,
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/tinyglobby": {
      "version": "0.2.17",
      "resolved": "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.17.tgz",
      "integrity": "sha512-wXR/dYpcqKmfWpEdZjiKJOwCNFndD0DMnrW/cYjVGttEkBfVgcLFHoNrlj47mjOVic9yyNu65alsgF4NQyTa2g==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "fdir": "^6.5.0",
        "picomatch": "^4.0.4"
      },
      "engines": {
        "node": ">=12.0.0"
      },
      "funding": {
        "url": "https://github.com/sponsors/SuperchupuDev"
      }
    },
    "node_modules/typescript": {
      "version": "5.9.3",
      "resolved": "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz",
      "integrity": "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==",
      "dev": true,
      "license": "Apache-2.0",
      "bin": {
        "tsc": "bin/tsc",
        "tsserver": "bin/tsserver"
      },
      "engines": {
        "node": ">=14.17"
      }
    },
    "node_modules/vite": {
      "version": "6.4.6",
      "resolved": "https://registry.npmjs.org/vite/-/vite-6.4.6.tgz",
      "integrity": "sha512-RtsraAwEG68idOA6iUOoIpOlcSKROnf815aIq9qHTSrDNpLoBrBa12suyfcEd8qn0xwOVQI1Yhm1GbmTjF600A==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "esbuild": "^0.25.0",
        "fdir": "^6.4.4",
        "picomatch": "^4.0.2",
        "postcss": "^8.5.3",
        "rollup": "^4.34.9",
        "tinyglobby": "^0.2.13"
      },
      "bin": {
        "vite": "bin/vite.js"
      },
      "engines": {
        "node": "^18.0.0 || ^20.0.0 || >=22.0.0"
      },
      "funding": {
        "url": "https://github.com/vitejs/vite?sponsor=1"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.3"
      },
      "peerDependencies": {
        "@types/node": "^18.0.0 || ^20.0.0 || >=22.0.0",
        "jiti": ">=1.21.0",
        "less": "*",
        "lightningcss": "^1.21.0",
        "sass": "*",
        "sass-embedded": "*",
        "stylus": "*",
        "sugarss": "*",
        "terser": "^5.16.0",
        "tsx": "^4.8.1",
        "yaml": "^2.4.2"
      },
      "peerDependenciesMeta": {
        "@types/node": {
          "optional": true
        },
        "jiti": {
          "optional": true
        },
        "less": {
          "optional": true
        },
        "lightningcss": {
          "optional": true
        },
        "sass": {
          "optional": true
        },
        "sass-embedded": {
          "optional": true
        },
        "stylus": {
          "optional": true
        },
        "sugarss": {
          "optional": true
        },
        "terser": {
          "optional": true
        },
        "tsx": {
          "optional": true
        },
        "yaml": {
          "optional": true
        }
      }
    }
  }
}
```

## `package.json`

```json
{
  "name": "nativo-mde",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite --host 127.0.0.1",
    "build": "tsc --noEmit && vite build",
    "preview": "vite preview --host 127.0.0.1 --port 4173"
  },
  "dependencies": {
    "@fontsource-variable/fraunces": "^5.2.8",
    "@fontsource-variable/inter": "^5.2.8",
    "@fontsource/cormorant-garamond": "^5.2.8",
    "@fontsource/oswald": "^5.2.8",
    "leaflet": "^1.9.4"
  },
  "devDependencies": {
    "@types/leaflet": "^1.9.21",
    "typescript": "^5.9.3",
    "vite": "^6.4.1"
  }
}
```

## `public/favicon.svg`

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="3" fill="#1E3B2C"/>
  <path d="M16 5.5v9" stroke="#F4EEDD" stroke-width="1.4" fill="none" stroke-linecap="round"/>
  <ellipse cx="11.6" cy="21" rx="3.1" ry="5.2" fill="#45B8D0"/>
  <ellipse cx="20.4" cy="21" rx="3.1" ry="5.2" fill="#2F5F96"/>
</svg>
```

## `public/mapa/municipios.geojson`

```json
{"type": "FeatureCollection", "attribution": "Límites © colaboradores de OpenStreetMap (ODbL), obtenidos vía Nominatim y simplificados.", "features": [{"type": "Feature", "properties": {"nombre": "Barbosa", "osmId": 1307290, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.448293, 6.435267], [-75.4436155, 6.4294105], [-75.4453273, 6.4274427], [-75.439273, 6.426152], [-75.4374456, 6.4236259], [-75.436326, 6.417921], [-75.4219875, 6.4041811], [-75.4203012, 6.4015971], [-75.421322, 6.40079], [-75.421166, 6.39591], [-75.419394, 6.395101], [-75.4143485, 6.3971548], [-75.4146624, 6.3959633], [-75.411646, 6.395025], [-75.4051647, 6.3795968], [-75.406197, 6.377526], [-75.4035793, 6.364633], [-75.3904983, 6.368252], [-75.3856293, 6.37326], [-75.3771062, 6.372044], [-75.375787, 6.373069], [-75.37574, 6.37525], [-75.370057, 6.378096], [-75.368897, 6.381089], [-75.345228, 6.3970855], [-75.3410465, 6.3961606], [-75.339245, 6.39815], [-75.332121, 6.398407], [-75.330875, 6.397214], [-75.331684, 6.395777], [-75.32857, 6.393058], [-75.321489, 6.391449], [-75.32177, 6.388961], [-75.319469, 6.386431], [-75.315744, 6.38821], [-75.314547, 6.387543], [-75.313884, 6.390511], [-75.312309, 6.39171], [-75.308193, 6.389902], [-75.3058276, 6.3912718], [-75.3095308, 6.3957551], [-75.3082277, 6.3988467], [-75.3056886, 6.4001666], [-75.3056652, 6.4025201], [-75.3032515, 6.4035054], [-75.3030712, 6.4063035], [-75.2984229, 6.4089306], [-75.2964923, 6.4074702], [-75.2923563, 6.4097918], [-75.2907577, 6.4088163], [-75.288966, 6.4103009], [-75.2854309, 6.4096546], [-75.2784718, 6.4152768], [-75.2753967, 6.4227297], [-75.270715, 6.424514], [-75.2687858, 6.4229588], [-75.2668456, 6.4231724], [-75.265887, 6.426392], [-75.254459, 6.429146], [-75.244479, 6.43764], [-75.243772, 6.442189], [-75.237131, 6.4477703], [-75.2343593, 6.4484671], [-75.237861, 6.462161], [-75.234009, 6.466337], [-75.234035, 6.469092], [-75.23158, 6.471043], [-75.232262, 6.47589], [-75.2280526, 6.4785583], [-75.2198, 6.479856], [-75.217931, 6.482237], [-75.2170256, 6.4872396], [-75.2251153, 6.4903584], [-75.2254023, 6.4944204], [-75.2279334, 6.4958821], [-75.2328322, 6.4964574], [-75.2350365, 6.4985222], [-75.2431436, 6.4995245], [-75.2498267, 6.5074836], [-75.2632238, 6.508135], [-75.266889, 6.4972535], [-75.265276, 6.4959279], [-75.2647545, 6.4926279], [-75.2741523, 6.4927605], [-75.2776453, 6.490592], [-75.2806994, 6.490996], [-75.2810092, 6.4953387], [-75.2831751, 6.4965153], [-75.2890545, 6.5065595], [-75.2998531, 6.5070072], [-75.310548, 6.503905], [-75.317513, 6.503888], [-75.31986, 6.506914], [-75.324169, 6.50786], [-75.3245643, 6.5052137], [-75.3262997, 6.5048806], [-75.3300878, 6.5007911], [-75.338769, 6.49905], [-75.34042, 6.500269], [-75.343127, 6.498241], [-75.344776, 6.498503], [-75.345673, 6.496054], [-75.352891, 6.490931], [-75.35623, 6.486615], [-75.360322, 6.48602], [-75.366983, 6.47106], [-75.368188, 6.464037], [-75.373711, 6.461365], [-75.377103, 6.457314], [-75.379391, 6.458319], [-75.388635, 6.455796], [-75.389162, 6.45388], [-75.386765, 6.451919], [-75.387713, 6.448566], [-75.390103, 6.447496], [-75.38962, 6.446009], [-75.3935668, 6.4417095], [-75.3959674, 6.4408166], [-75.39833, 6.442476], [-75.402318, 6.442838], [-75.406086, 6.440542], [-75.414174, 6.443073], [-75.416085, 6.442005], [-75.428584, 6.444365], [-75.435279, 6.44339], [-75.437076, 6.439184], [-75.448293, 6.435267]]]}}, {"type": "Feature", "properties": {"nombre": "Girardota", "osmId": 1307263, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.4914453, 6.4213629], [-75.4889079, 6.4142196], [-75.4892191, 6.408313], [-75.4881033, 6.4048959], [-75.4894873, 6.4007644], [-75.488334, 6.3931144], [-75.4827316, 6.3865649], [-75.481122, 6.3797154], [-75.4756556, 6.3781161], [-75.473834, 6.3757102], [-75.47736, 6.3750569], [-75.4803953, 6.3768592], [-75.4865649, 6.373213], [-75.4836628, 6.3700315], [-75.4806355, 6.3602421], [-75.4807619, 6.356807], [-75.4769221, 6.3540262], [-75.4713182, 6.3469587], [-75.4639022, 6.3426975], [-75.4602776, 6.3369296], [-75.45305, 6.3361214], [-75.4497081, 6.3344662], [-75.4478936, 6.3292252], [-75.4421643, 6.323524], [-75.4357442, 6.3217857], [-75.4329589, 6.3196635], [-75.4317106, 6.3164435], [-75.4240446, 6.3157774], [-75.423807, 6.319088], [-75.420846, 6.324171], [-75.421143, 6.326323], [-75.423032, 6.327487], [-75.4227766, 6.3328464], [-75.418693, 6.333743], [-75.4176584, 6.3375186], [-75.4156387, 6.3379291], [-75.416312, 6.348019], [-75.4104364, 6.3493223], [-75.407251, 6.348473], [-75.406112, 6.351489], [-75.402959, 6.352597], [-75.400136, 6.3589166], [-75.40552, 6.36297], [-75.4068545, 6.3655649], [-75.403717, 6.3658157], [-75.406197, 6.377526], [-75.4051647, 6.3795968], [-75.411646, 6.395025], [-75.4146624, 6.3959633], [-75.4143485, 6.3971548], [-75.419394, 6.395101], [-75.421166, 6.39591], [-75.421322, 6.40079], [-75.4203012, 6.4015971], [-75.4219875, 6.4041811], [-75.436326, 6.417921], [-75.4374456, 6.4236259], [-75.439273, 6.426152], [-75.4453273, 6.4274427], [-75.4436155, 6.4294105], [-75.4451054, 6.4320585], [-75.448443, 6.435963], [-75.451318, 6.437285], [-75.4603728, 6.4345654], [-75.469072, 6.436918], [-75.4705716, 6.4349558], [-75.4696476, 6.4327901], [-75.4718712, 6.4301048], [-75.4757933, 6.4322223], [-75.4776493, 6.4306935], [-75.481042, 6.430455], [-75.485702, 6.427779], [-75.4914453, 6.4213629]]]}}, {"type": "Feature", "properties": {"nombre": "Copacabana", "osmId": 1307276, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.5360162, 6.3320885], [-75.5344186, 6.3279282], [-75.5346868, 6.3228631], [-75.5304996, 6.3170813], [-75.5278115, 6.3091514], [-75.5271766, 6.3028791], [-75.5249665, 6.2998719], [-75.5216994, 6.2897007], [-75.5197653, 6.2966993], [-75.5154186, 6.3012023], [-75.508195, 6.2989133], [-75.4885163, 6.2961029], [-75.4869037, 6.2998775], [-75.4901267, 6.3013389], [-75.4892893, 6.3041667], [-75.4911752, 6.3049342], [-75.4910319, 6.3065025], [-75.4836341, 6.3114232], [-75.4821291, 6.3186445], [-75.4786113, 6.3193795], [-75.4766377, 6.3175157], [-75.468178, 6.3172739], [-75.464293, 6.3209111], [-75.4635324, 6.3235816], [-75.4562004, 6.3270912], [-75.4528708, 6.3315856], [-75.45305, 6.3361214], [-75.4602776, 6.3369296], [-75.4639022, 6.3426975], [-75.4713182, 6.3469587], [-75.4769221, 6.3540262], [-75.4795693, 6.3550963], [-75.4836628, 6.3700315], [-75.4865649, 6.373213], [-75.4803953, 6.3768592], [-75.47736, 6.3750569], [-75.473834, 6.3757102], [-75.4756556, 6.3781161], [-75.481122, 6.3797154], [-75.4827316, 6.3865649], [-75.4875078, 6.3913818], [-75.4892942, 6.3968248], [-75.4881033, 6.4048959], [-75.4892191, 6.408313], [-75.4889079, 6.4142196], [-75.4913863, 6.4219813], [-75.4813567, 6.4306305], [-75.4908371, 6.4330273], [-75.4908881, 6.429745], [-75.492798, 6.4279933], [-75.4946086, 6.4223411], [-75.4960566, 6.4226118], [-75.4954746, 6.4202376], [-75.4970491, 6.4176522], [-75.5004555, 6.415096], [-75.5031672, 6.4176042], [-75.5034059, 6.4128251], [-75.5070215, 6.4136514], [-75.5076599, 6.4150721], [-75.5121064, 6.4137521], [-75.512671, 6.4093778], [-75.5233643, 6.4035598], [-75.5229611, 6.3948104], [-75.5331961, 6.3876429], [-75.5333485, 6.3848141], [-75.5268053, 6.3777601], [-75.5236191, 6.369243], [-75.5152185, 6.3610647], [-75.5166454, 6.3526902], [-75.5179325, 6.3511641], [-75.517068, 6.3458987], [-75.5192698, 6.3455412], [-75.5206066, 6.3418006], [-75.5228226, 6.3412863], [-75.523556, 6.3384121], [-75.5356541, 6.3362237], [-75.5360162, 6.3320885]]]}}, {"type": "Feature", "properties": {"nombre": "Bello", "osmId": 1307262, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.6667128, 6.3764208], [-75.6640736, 6.360225], [-75.6601141, 6.3587881], [-75.6548183, 6.3493438], [-75.6549645, 6.3364105], [-75.6410983, 6.3224298], [-75.637014, 6.3209755], [-75.6335531, 6.3173483], [-75.6259076, 6.3133625], [-75.6235244, 6.3149761], [-75.6170301, 6.3131094], [-75.6084251, 6.3138803], [-75.6038645, 6.3087582], [-75.6009347, 6.3088668], [-75.597086, 6.307032], [-75.5873904, 6.310117], [-75.5816545, 6.3089348], [-75.5764559, 6.311225], [-75.5713809, 6.3105036], [-75.5663219, 6.3128196], [-75.5583099, 6.312305], [-75.5564534, 6.3112787], [-75.5571715, 6.3101589], [-75.5550111, 6.3081835], [-75.5412771, 6.3031371], [-75.5369679, 6.2982296], [-75.53295, 6.3000105], [-75.530314, 6.2970309], [-75.5271213, 6.2961929], [-75.5293354, 6.2921258], [-75.5259163, 6.287127], [-75.5215902, 6.2886112], [-75.5230353, 6.2950837], [-75.5274019, 6.303583], [-75.5278115, 6.3091514], [-75.5304996, 6.3170813], [-75.5346868, 6.3228631], [-75.5344186, 6.3279282], [-75.5360162, 6.3320885], [-75.5356541, 6.3362237], [-75.523556, 6.3384121], [-75.5228226, 6.3412863], [-75.5206066, 6.3418006], [-75.5192698, 6.3455412], [-75.517068, 6.3458987], [-75.5179325, 6.3511641], [-75.5166454, 6.3526902], [-75.5153043, 6.3615072], [-75.5252499, 6.37177], [-75.5268053, 6.3777601], [-75.5333485, 6.3848141], [-75.5326616, 6.38849], [-75.534174, 6.387515], [-75.536434, 6.388657], [-75.539339, 6.387883], [-75.545146, 6.385264], [-75.548311, 6.381735], [-75.552783, 6.380803], [-75.5588442, 6.3935009], [-75.566122, 6.403802], [-75.567937, 6.409767], [-75.56729, 6.41084], [-75.568439, 6.411334], [-75.570411, 6.418638], [-75.577926, 6.424624], [-75.581749, 6.423847], [-75.585317, 6.427319], [-75.586973, 6.431065], [-75.592058, 6.430284], [-75.600347, 6.413498], [-75.610438, 6.410828], [-75.612306, 6.408832], [-75.615462, 6.402585], [-75.6149199, 6.3973724], [-75.6212983, 6.3819531], [-75.6292374, 6.384201], [-75.6349507, 6.3876177], [-75.6431289, 6.3782199], [-75.6461397, 6.3802976], [-75.6518775, 6.3800177], [-75.6667128, 6.3764208]]]}}, {"type": "Feature", "properties": {"nombre": "Medellín", "osmId": 1343264, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.7194283, 6.3404105], [-75.7159706, 6.3336701], [-75.7191554, 6.3295939], [-75.7177591, 6.3272769], [-75.7176666, 6.322204], [-75.7134358, 6.3191382], [-75.7104402, 6.3146078], [-75.7106553, 6.3099091], [-75.7075005, 6.3026877], [-75.7089358, 6.2988949], [-75.7076713, 6.2937121], [-75.7089613, 6.2925821], [-75.7065678, 6.2826374], [-75.7082953, 6.2805969], [-75.710552, 6.265106], [-75.7100328, 6.2594528], [-75.7074844, 6.258233], [-75.7094229, 6.2533827], [-75.709978, 6.2444452], [-75.709624, 6.24254], [-75.7055204, 6.242463], [-75.70207, 6.2355512], [-75.7032386, 6.2275595], [-75.7000337, 6.2221284], [-75.7008574, 6.2197903], [-75.6994768, 6.2114145], [-75.7025211, 6.2035825], [-75.694327, 6.194502], [-75.689925, 6.193561], [-75.6845259, 6.1867935], [-75.6837903, 6.1806237], [-75.6809975, 6.1761122], [-75.681689, 6.167026], [-75.67953, 6.163451], [-75.677867, 6.1660571], [-75.6739187, 6.1676358], [-75.6687153, 6.1633051], [-75.6672454, 6.1634864], [-75.6589322, 6.1698253], [-75.6558332, 6.1696563], [-75.654472, 6.1675496], [-75.6498284, 6.1677723], [-75.6454255, 6.1654827], [-75.6461431, 6.1712479], [-75.6345345, 6.1755252], [-75.637201, 6.1807451], [-75.6283524, 6.1887299], [-75.6268718, 6.1918125], [-75.6283848, 6.1944473], [-75.6267886, 6.1964531], [-75.6196933, 6.1964743], [-75.6096525, 6.1992771], [-75.60683, 6.1979822], [-75.6025946, 6.1988461], [-75.5978067, 6.1966525], [-75.5953115, 6.1934766], [-75.5917105, 6.1927219], [-75.5884222, 6.1949092], [-75.5876658, 6.1970761], [-75.5832133, 6.1957574], [-75.5808649, 6.1969855], [-75.5833107, 6.1889801], [-75.580572, 6.1868492], [-75.5796039, 6.1838475], [-75.5750839, 6.1808345], [-75.5689015, 6.1788959], [-75.5658768, 6.1762727], [-75.5467615, 6.1745765], [-75.5374378, 6.1701919], [-75.5327075, 6.1781779], [-75.5259779, 6.1950792], [-75.5164331, 6.1956837], [-75.506034, 6.1905997], [-75.5009528, 6.1894403], [-75.4971529, 6.1939241], [-75.483687, 6.1983206], [-75.4858339, 6.2027637], [-75.4847623, 6.2087126], [-75.4877763, 6.2139579], [-75.4906219, 6.2159199], [-75.4925064, 6.2220168], [-75.4902223, 6.2256843], [-75.4914915, 6.2282344], [-75.4855404, 6.2312764], [-75.4816876, 6.2304245], [-75.4789867, 6.2324385], [-75.4784726, 6.2349713], [-75.47364, 6.2366175], [-75.4778574, 6.2409154], [-75.4775295, 6.2445559], [-75.4800929, 6.248633], [-75.4821373, 6.249049], [-75.4823206, 6.2504045], [-75.4858531, 6.2526652], [-75.4858302, 6.2557264], [-75.4908965, 6.2609572], [-75.4932617, 6.2685465], [-75.4960922, 6.270191], [-75.4961377, 6.2719593], [-75.4933533, 6.2740109], [-75.4928801, 6.276714], [-75.4941466, 6.2775558], [-75.4961686, 6.2761288], [-75.4951005, 6.2828574], [-75.4970684, 6.2839549], [-75.4984877, 6.2884868], [-75.5006428, 6.2897379], [-75.5001621, 6.2931615], [-75.5060029, 6.2986656], [-75.5154186, 6.3012023], [-75.5197653, 6.2966993], [-75.5215902, 6.2886112], [-75.5259163, 6.287127], [-75.5293354, 6.2921258], [-75.5271213, 6.2961929], [-75.530314, 6.2970309], [-75.53295, 6.3000105], [-75.5369679, 6.2982296], [-75.5412771, 6.3031371], [-75.5550111, 6.3081835], [-75.5571715, 6.3101589], [-75.5564534, 6.3112787], [-75.5583099, 6.312305], [-75.5663219, 6.3128196], [-75.5713809, 6.3105036], [-75.5764559, 6.311225], [-75.5816545, 6.3089348], [-75.5873904, 6.310117], [-75.597086, 6.307032], [-75.6009347, 6.3088668], [-75.6038645, 6.3087582], [-75.6084251, 6.3138803], [-75.6170301, 6.3131094], [-75.6235244, 6.3149761], [-75.6259076, 6.3133625], [-75.6335531, 6.3173483], [-75.637014, 6.3209755], [-75.6406419, 6.3220643], [-75.6549645, 6.3364105], [-75.6548183, 6.3493438], [-75.6601141, 6.3587881], [-75.6640736, 6.360225], [-75.6667128, 6.3764208], [-75.6687682, 6.374323], [-75.6795856, 6.3697306], [-75.6861259, 6.3693211], [-75.6876201, 6.3715551], [-75.6929126, 6.3694979], [-75.6970949, 6.3707301], [-75.6984328, 6.3726939], [-75.7007733, 6.3715186], [-75.7056367, 6.373038], [-75.7137679, 6.3707016], [-75.7171346, 6.3629848], [-75.7157874, 6.3550593], [-75.714478, 6.3533655], [-75.7152865, 6.3493042], [-75.7136859, 6.3473624], [-75.718009, 6.3457407], [-75.7194283, 6.3404105]]]}}, {"type": "Feature", "properties": {"nombre": "Itagüí", "osmId": 1343279, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.6462984, 6.1705897], [-75.6454255, 6.1654827], [-75.6362685, 6.16419], [-75.6356617, 6.1622088], [-75.6322166, 6.160812], [-75.6256403, 6.1609712], [-75.626258, 6.1575401], [-75.6250212, 6.1536907], [-75.604095, 6.1640694], [-75.6018696, 6.170659], [-75.5932791, 6.1774169], [-75.588369, 6.1843779], [-75.583671, 6.1883309], [-75.5808649, 6.1969855], [-75.5832133, 6.1957574], [-75.5876658, 6.1970761], [-75.5884222, 6.1949092], [-75.5917105, 6.1927219], [-75.5953115, 6.1934766], [-75.5978067, 6.1966525], [-75.6025946, 6.1988461], [-75.60683, 6.1979822], [-75.6096525, 6.1992771], [-75.6196933, 6.1964743], [-75.6267886, 6.1964531], [-75.6283848, 6.1944473], [-75.6268718, 6.1918125], [-75.6283524, 6.1887299], [-75.637201, 6.1807451], [-75.6345345, 6.1755252], [-75.6462984, 6.1705897]]]}}, {"type": "Feature", "properties": {"nombre": "Envigado", "osmId": 1307277, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.6049283, 6.1634166], [-75.6021884, 6.160143], [-75.6043681, 6.1580329], [-75.6012807, 6.1520792], [-75.5989998, 6.1517051], [-75.5949399, 6.1457588], [-75.5911757, 6.143209], [-75.5919289, 6.1305678], [-75.5886654, 6.1213825], [-75.5907375, 6.1151893], [-75.5903117, 6.1127359], [-75.5770928, 6.1077061], [-75.5726059, 6.1012119], [-75.5693542, 6.1003036], [-75.5642033, 6.104771], [-75.5540494, 6.104059], [-75.550681, 6.1057801], [-75.5486415, 6.1117722], [-75.5424177, 6.1171022], [-75.5427725, 6.1238711], [-75.5377159, 6.1265959], [-75.5362761, 6.1316758], [-75.5300684, 6.1316459], [-75.527736, 6.1338327], [-75.5259228, 6.132382], [-75.5199189, 6.1327575], [-75.5188611, 6.1359662], [-75.5214982, 6.1439304], [-75.5168655, 6.1507616], [-75.5135138, 6.1516342], [-75.5148485, 6.1545922], [-75.513561, 6.1570242], [-75.5112007, 6.1575363], [-75.504463, 6.1537815], [-75.5021455, 6.1559576], [-75.4989269, 6.1526721], [-75.4976394, 6.1545922], [-75.494292, 6.1549762], [-75.4890349, 6.1585614], [-75.4877045, 6.1608014], [-75.4840996, 6.1586894], [-75.475538, 6.157964], [-75.4741457, 6.1669735], [-75.4758569, 6.1705184], [-75.4801865, 6.1710838], [-75.4846582, 6.1742931], [-75.4848411, 6.1818664], [-75.4824564, 6.1840505], [-75.4856257, 6.189555], [-75.4856447, 6.1918393], [-75.483276, 6.1959471], [-75.4839079, 6.1983821], [-75.4971529, 6.1939241], [-75.5009528, 6.1894403], [-75.506034, 6.1905997], [-75.5164331, 6.1956837], [-75.5259779, 6.1950792], [-75.5370032, 6.1702247], [-75.5467615, 6.1745765], [-75.5658768, 6.1762727], [-75.5689015, 6.1788959], [-75.5722319, 6.1792221], [-75.5796039, 6.1838475], [-75.580572, 6.1868492], [-75.5833107, 6.1889801], [-75.5891278, 6.1835086], [-75.5932791, 6.1774169], [-75.6018696, 6.170659], [-75.6049283, 6.1634166]]]}}, {"type": "Feature", "properties": {"nombre": "Sabaneta", "osmId": 1307270, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.6342014, 6.1488816], [-75.6321515, 6.145293], [-75.6340772, 6.1380658], [-75.6320307, 6.1326792], [-75.6271941, 6.1338299], [-75.6202154, 6.1264814], [-75.6141435, 6.1260976], [-75.6057046, 6.116532], [-75.5987485, 6.114702], [-75.5957793, 6.1152018], [-75.5903117, 6.1127359], [-75.5907375, 6.1151893], [-75.5886654, 6.1213825], [-75.5919289, 6.1305678], [-75.5911757, 6.143209], [-75.5949399, 6.1457588], [-75.5989998, 6.1517051], [-75.6012807, 6.1520792], [-75.6043681, 6.1580329], [-75.6021884, 6.160143], [-75.6049283, 6.1634166], [-75.6250212, 6.1536907], [-75.6331275, 6.1518242], [-75.6342014, 6.1488816]]]}}, {"type": "Feature", "properties": {"nombre": "La Estrella", "osmId": 1307284, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.6800007, 6.1567141], [-75.67806, 6.145605], [-75.6793588, 6.1416955], [-75.6773868, 6.1388399], [-75.6790939, 6.1347217], [-75.6750957, 6.1308734], [-75.6724782, 6.1188649], [-75.6699751, 6.1184517], [-75.6670375, 6.1198695], [-75.665968, 6.115563], [-75.6618022, 6.1102386], [-75.6524493, 6.1083763], [-75.6502666, 6.108708], [-75.649627, 6.1101069], [-75.6457619, 6.1094813], [-75.6460657, 6.1109026], [-75.6424436, 6.1110136], [-75.6428845, 6.112202], [-75.6374554, 6.1112181], [-75.6346361, 6.1128956], [-75.6348365, 6.1108443], [-75.6321109, 6.1071215], [-75.6294208, 6.1060265], [-75.6154703, 6.1116921], [-75.6133625, 6.1142959], [-75.6098358, 6.1144709], [-75.6058541, 6.1166265], [-75.6141435, 6.1260976], [-75.6202154, 6.1264814], [-75.6271941, 6.1338299], [-75.6320307, 6.1326792], [-75.6340772, 6.1380658], [-75.6321518, 6.1450725], [-75.6340454, 6.1506834], [-75.632891, 6.1519384], [-75.6252887, 6.1536104], [-75.6256403, 6.1609712], [-75.6324792, 6.1608763], [-75.6356617, 6.1622088], [-75.6362685, 6.16419], [-75.6427721, 6.1643946], [-75.6441017, 6.165662], [-75.6475192, 6.1656774], [-75.6498284, 6.1677723], [-75.654472, 6.1675496], [-75.6558332, 6.1696563], [-75.6589322, 6.1698253], [-75.6672454, 6.1634864], [-75.6687153, 6.1633051], [-75.6739187, 6.1676358], [-75.6761289, 6.1671878], [-75.6794763, 6.1642224], [-75.6800007, 6.1567141]]]}}, {"type": "Feature", "properties": {"nombre": "Caldas", "osmId": 1307283, "fuente": "OpenStreetMap"}, "geometry": {"type": "Polygon", "coordinates": [[[-75.6842394, 6.0464306], [-75.6775798, 6.0409476], [-75.6742225, 6.0407462], [-75.672974, 6.0380485], [-75.6708959, 6.0371987], [-75.6630612, 6.0196526], [-75.6640879, 6.0185976], [-75.6630128, 6.0166906], [-75.6642714, 6.0157784], [-75.6641561, 6.0122868], [-75.6683772, 6.0004164], [-75.6704211, 5.9986138], [-75.6658259, 5.9987326], [-75.659229, 5.992288], [-75.6541715, 5.9899516], [-75.6489552, 5.9916998], [-75.6484116, 5.994778], [-75.6461909, 5.9940209], [-75.6421073, 5.9956721], [-75.6384724, 5.9944468], [-75.6340836, 5.9961514], [-75.631257, 5.995754], [-75.6284064, 5.9937027], [-75.6251805, 5.9872174], [-75.6225582, 5.985405], [-75.6188706, 5.9850927], [-75.6180321, 5.9826231], [-75.6143845, 5.9818392], [-75.6136171, 5.9782587], [-75.6080732, 5.9837665], [-75.6017188, 5.9870185], [-75.6040856, 5.9901864], [-75.6045352, 5.9931038], [-75.6026655, 5.9947909], [-75.601787, 6.0026767], [-75.5997017, 6.0055291], [-75.5964846, 6.0068847], [-75.59308, 6.0057944], [-75.591557, 6.0065635], [-75.5806913, 6.0182033], [-75.5709795, 6.0232804], [-75.5707872, 6.0254755], [-75.5728193, 6.0294322], [-75.5721056, 6.0311789], [-75.5737488, 6.0353587], [-75.5743492, 6.0441942], [-75.5798814, 6.0485396], [-75.5823557, 6.0550013], [-75.5811591, 6.0621366], [-75.585205, 6.0661888], [-75.5877426, 6.071422], [-75.5868067, 6.0781024], [-75.58514, 6.079577], [-75.5834904, 6.0853138], [-75.57961, 6.0883309], [-75.5787168, 6.0924295], [-75.5743631, 6.0984796], [-75.5704108, 6.1006107], [-75.5726059, 6.1012119], [-75.5761091, 6.1068988], [-75.5800245, 6.1094398], [-75.5894421, 6.1119942], [-75.5957793, 6.1152018], [-75.5987485, 6.114702], [-75.6058541, 6.1166265], [-75.6098358, 6.1144709], [-75.6133625, 6.1142959], [-75.6154703, 6.1116921], [-75.6294208, 6.1060265], [-75.6321109, 6.1071215], [-75.6348365, 6.1108443], [-75.6346361, 6.1128956], [-75.6374554, 6.1112181], [-75.6429741, 6.1121778], [-75.6422209, 6.1111742], [-75.6460657, 6.1109026], [-75.6463901, 6.1092311], [-75.649504, 6.1101153], [-75.6502666, 6.108708], [-75.6575897, 6.108635], [-75.663546, 6.1119815], [-75.6670375, 6.1198695], [-75.6699751, 6.1184517], [-75.6724782, 6.1188649], [-75.676144, 6.1167003], [-75.6771067, 6.1104357], [-75.6787919, 6.108055], [-75.6732712, 6.0936907], [-75.6740833, 6.0909345], [-75.6769866, 6.0879888], [-75.6715536, 6.0778891], [-75.6722341, 6.0709284], [-75.6701762, 6.0622785], [-75.6726211, 6.0592701], [-75.6717423, 6.0545005], [-75.6739288, 6.0533745], [-75.6772644, 6.0538129], [-75.6842394, 6.0464306]]]}}]}
```

## `src/data/especies/barranquero.json`

```json
{
  "id": "barranquero",
  "pieza": 1,
  "nombreComun": "Barranquero andino",
  "nombreCientifico": "Momotus aequatorialis",
  "estado": "creado",
  "producto": "Postal 10 × 15 cm",
  "detalle": "30 copias impresas",
  "descripcion": "Mide de 46 a 48 cm, con el vientre verde y una mancha negra en el centro del pecho. La cola termina en dos raquetas y la mueve como un péndulo. En el valle vive en bordes de bosque, junto a quebradas, parques y cerros, y anida en un túnel que excava en un barranco.",
  "ilustracion": "/especies/barranquero-frente.webp",
  "ilustracionAlt": "Frente de la postal del barranquero andino: el ave sobre una rama, con un pueblo del valle al fondo.",
  "leyendaIlustracion": "Postal impresa, frente",
  "reverso": "/especies/barranquero-reverso.webp",
  "reversoAlt": "Reverso de la postal del barranquero andino, con la ubicación y tres datos.",
  "color": "#4A6B2A",
  "licenciaNota": "Esta ilustración se publica con licencia CC0: puedes usarla, copiarla, modificarla e incluso usarla comercialmente, sin pedir permiso ni atribuir.",
  "mapa": {
    "tipo": "puntos",
    "aviso": "Cada punto es el centro de una zona de unos 5 km, armada con registros públicos de GBIF (7 de diciembre de 2026) y redondeada. No es el sitio exacto de un ave.",
    "fuente": "GBIF",
    "cita": "GBIF.org, consulta del 7 de diciembre de 2026. Celdas de 0,05° que tocan los diez municipios. Momotus aequatorialis, taxonKey 2475311. El punto publicado es el centro de la celda. https://www.gbif.org/species/2475311",
    "puntos": [
      { "lat": 6.125, "lng": -75.625, "municipio": "La Estrella" },
      { "lat": 6.175, "lng": -75.575, "municipio": "Envigado" },
      { "lat": 6.025, "lng": -75.575, "municipio": "Caldas" },
      { "lat": 6.275, "lng": -75.525, "municipio": "Medellín" },
      { "lat": 6.325, "lng": -75.675, "municipio": "Medellín" }
    ]
  }
}
```

## `src/data/especies/tigrilla.json`

```json
{
  "id": "tigrilla",
  "pieza": 3,
  "nombreComun": "Tigrilla lanuda andina",
  "nombreCientifico": "Leopardus pardinoides",
  "estado": "en preparación",
  "producto": "Postal 10 × 15 cm",
  "detalle": "En diseño",
  "descripcion": "Felino pequeño de los bosques de niebla andinos, sobre todo entre 2.000 y 3.000 m. Es nocturna y solitaria; casi no se ve. En Colombia figura como vulnerable bajo el nombre Leopardus tigrinus, y CITES la incluye en el Apéndice I, también con ese nombre.",
  "ilustracion": "/especies/tigrilla-concepto.webp",
  "ilustracionAlt": "Ruta de concepto de la tigrilla lanuda andina en una rama, de noche, sobre el valle. Todavía no es la postal.",
  "leyendaIlustracion": "Ruta de concepto. Todavía no es la postal.",
  "color": "#9C6B43",
  "licenciaNota": "La pieza sigue en preparación: esta imagen es una ruta de concepto, todavía no es la postal. Cuando esté lista, la ilustración se publicará con licencia CC0.",
  "sensible": true,
  "mapa": {
    "tipo": "zona",
    "aviso": "Esta zona es amplia y rayada a propósito. Cubre laderas boscosas del oriente y del sur de Envigado y de Medellín, sin marcar veredas ni cámaras. No es una invitación a buscarla.",
    "poligono": [
      [6.1808, -75.582],
      [6.1894, -75.5522],
      [6.3083, -75.5509],
      [6.3046, -75.5023],
      [6.238, -75.4668],
      [6.2189, -75.4809],
      [6.1543, -75.4696],
      [6.1454, -75.5083],
      [6.1282, -75.5146],
      [6.1231, -75.5314],
      [6.1003, -75.5464],
      [6.0944, -75.5743],
      [6.104, -75.582],
      [6.1808, -75.582]
    ]
  }
}
```

## `src/data/especies/titiribi.json`

```json
{
  "id": "titiribi",
  "pieza": 2,
  "nombreComun": "Titiribí pechirrojo",
  "nombreCientifico": "Pyrocephalus rubinus",
  "estado": "creado",
  "producto": "Postal 10 × 15 cm",
  "detalle": "30 copias impresas",
  "descripcion": "Mide 13 a 14 cm. Solo el macho es rojo; la hembra es gris parda con el vientre color durazno. En Medellín se ve todo el año en parques, jardines y cerros, como el Jardín Botánico, el Nutibara, El Volador y La Asomadera.",
  "ilustracion": "/especies/titiribi-frente.webp",
  "ilustracionAlt": "Frente de la postal del titiribí pechirrojo: el macho rojo sobre una rama, con la ciudad al fondo.",
  "leyendaIlustracion": "Postal impresa, frente",
  "reverso": "/especies/titiribi-reverso.webp",
  "reversoAlt": "Reverso de la postal del titiribí pechirrojo, con la ubicación y tres datos.",
  "color": "#C12716",
  "licenciaNota": "Esta ilustración se publica con licencia CC0: puedes usarla, copiarla, modificarla e incluso usarla comercialmente, sin pedir permiso ni atribuir.",
  "mapa": {
    "tipo": "puntos",
    "aviso": "Cada punto es el centro de una zona de unos 5 km, armada con registros públicos de GBIF (7 de diciembre de 2026) y redondeada. No es el sitio exacto de un ave.",
    "fuente": "GBIF",
    "cita": "GBIF.org, consulta del 7 de diciembre de 2026. Celdas de 0,05° que tocan los diez municipios. Pyrocephalus rubinus, taxonKey 2483647. El punto publicado es el centro de la celda. https://www.gbif.org/species/2483647",
    "puntos": [
      { "lat": 6.275, "lng": -75.575, "municipio": "Medellín" },
      { "lat": 6.225, "lng": -75.575, "municipio": "Medellín" },
      { "lat": 6.175, "lng": -75.625, "municipio": "Itagüí" },
      { "lat": 6.325, "lng": -75.525, "municipio": "Copacabana" },
      { "lat": 6.475, "lng": -75.325, "municipio": "Barbosa" }
    ]
  }
}
```

## `src/data/plantilla-especie.json`

```json
{
  "id": "REEMPLAZAR-id-corto",
  "pieza": 4,
  "nombreComun": "REEMPLAZAR",
  "nombreCientifico": "Genus species",
  "estado": "en preparación",
  "producto": "Postal 10 × 15 cm",
  "detalle": "",
  "descripcion": "Dos o tres líneas con datos que ya estén en la ficha científica. No inventes medidas ni lugares.",
  "ilustracion": "/especies/mi-especie.webp",
  "ilustracionAlt": "Describe la ilustración.",
  "leyendaIlustracion": "Postal, frente",
  "reverso": "",
  "reversoAlt": "",
  "color": "#4A6B2A",
  "licenciaNota": "Esta ilustración se publica con licencia CC0: puedes usarla, copiarla, modificarla e incluso usarla comercialmente, sin pedir permiso ni atribuir.",
  "sensible": false,
  "mapa": {
    "tipo": "puntos",
    "aviso": "Cada punto es el centro de una zona amplia, no un sitio exacto.",
    "fuente": "Escribe la fuente, por ejemplo GBIF.",
    "cita": "Cita completa y fecha de consulta.",
    "puntos": [
      { "lat": 6.25, "lng": -75.57, "municipio": "Medellín" }
    ]
  }
}
```

## `src/datos.ts`

```ts
import type { Especie } from "./tipos";

const crudos = import.meta.glob("./data/especies/*.json", {
  eager: true,
  import: "default",
}) as Record<string, unknown>;

function esEspecie(valor: unknown): valor is Especie {
  if (!valor || typeof valor !== "object") return false;
  const e = valor as Partial<Especie>;
  if (e.nombreComun === "REEMPLAZAR" || e.id === "plantilla" || e.id === "proxima") return false;
  return (
    typeof e.id === "string" &&
    typeof e.pieza === "number" &&
    typeof e.nombreComun === "string" &&
    typeof e.nombreCientifico === "string" &&
    (e.estado === "creado" || e.estado === "en preparación") &&
    typeof e.descripcion === "string" &&
    typeof e.ilustracion === "string" &&
    !!e.mapa &&
    (e.mapa.tipo === "puntos" || e.mapa.tipo === "zona")
  );
}

export function cargarEspecies(): Especie[] {
  const lista: Especie[] = [];
  for (const [ruta, valor] of Object.entries(crudos)) {
    if (!esEspecie(valor)) {
      console.error("Se omitió un archivo de especie incompleto:", ruta);
      continue;
    }
    lista.push(valor);
  }
  lista.sort((a, b) => a.pieza - b.pieza);
  return lista;
}

export function etiquetaEstado(estado: Especie["estado"]): string {
  return estado === "creado" ? "Creado" : "En preparación";
}

export function textoPieza(pieza: number): string {
  return `Pieza N.º ${pieza}`;
}
```

## `src/estilos.css`

```css
:root {
  --ink: #14181a;
  --forest: #1e3b2c;
  --olive: #4a6b2a;
  --moss: #8a9a3c;
  --turquoise: #45b8d0;
  --cobalt: #2f5f96;
  --eye: #b8352b;
  --earth: #9c6b43;
  --titiribi: #c12716;
  --paper: #f4eedd;
  --paper-2: #e7dfc8;
  --card: #fffcf6;
  --line: #1e3b2c;
  --muted: #3c4a40;
  --serif: "Fraunces Variable", Fraunces, Palatino, "Palatino Linotype", serif;
  --sans: "Inter Variable", Inter, "Segoe UI", sans-serif;
  --cond: Oswald, "Arial Narrow", sans-serif;
  --sci: "Cormorant Garamond", Georgia, serif;
  --max: 1120px;
}

*,
*::before,
*::after { box-sizing: border-box; }

[hidden] { display: none !important; }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  font-family: var(--sans);
  color: var(--ink);
  background:
    radial-gradient(ellipse at 0% 0%, rgba(74, 107, 42, 0.08), transparent 42%),
    radial-gradient(ellipse at 100% 0%, rgba(69, 184, 208, 0.1), transparent 36%),
    var(--paper);
  font-size: 17px;
  line-height: 1.55;
}

img, svg { max-width: 100%; display: block; }

a { color: var(--forest); }

button, input, textarea { font-family: inherit; }

h1, h2, h3, p { margin: 0; }

h1, h2, h3, .logo-nativo {
  font-family: var(--serif);
  font-weight: 620;
  font-variation-settings: "SOFT" 50, "opsz" 72, "wght" 620;
}

h1 {
  font-size: clamp(2.1rem, 5vw, 3.4rem);
  line-height: 1.08;
  letter-spacing: -0.02em;
  color: var(--forest);
}

h2 {
  font-size: clamp(1.7rem, 3vw, 2.15rem);
  line-height: 1.15;
  color: var(--forest);
  margin-bottom: 12px;
}

h3 { font-size: 1.05rem; line-height: 1.3; color: var(--ink); }

.saltar {
  position: absolute;
  left: 12px;
  top: -40px;
  background: var(--forest);
  color: var(--paper);
  padding: 8px 12px;
  z-index: 20;
}

.saltar:focus { top: 8px; }

.wrap {
  max-width: var(--max);
  margin: 0 auto;
  padding: 0 20px;
}

.kicker,
.ficha-kicker,
.rapidas-kicker {
  font-family: var(--cond);
  font-size: 0.78rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--forest);
  margin-bottom: 8px;
}

.kicker::before,
.ficha-kicker::before {
  content: "";
  display: inline-block;
  width: 1.4rem;
  height: 3px;
  background: var(--turquoise);
  margin-right: 8px;
  vertical-align: middle;
  transform: translateY(-2px);
}

.lead {
  font-size: 1.08rem;
  color: var(--ink);
  max-width: 40rem;
}

.texto { max-width: 40rem; }
.texto p + p { margin-top: 12px; }

.sci,
.nombre-cientifico {
  font-family: var(--sci);
  font-style: italic;
  font-weight: 500;
  color: var(--muted);
}

.cabecera {
  background: rgba(244, 238, 221, 0.94);
  border-bottom: 1px solid var(--forest);
  position: relative;
}

.cabecera-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  min-height: 68px;
  padding-top: 8px;
  padding-bottom: 8px;
}

.logo {
  display: inline-flex;
  align-items: baseline;
  gap: 10px;
  text-decoration: none;
  color: inherit;
}

.logo-nativo { font-size: 1.55rem; line-height: 1; color: var(--ink); }

.logo-mde {
  font-family: var(--cond);
  font-weight: 500;
  letter-spacing: 0.14em;
  font-size: 1.15rem;
  color: var(--forest);
}

.logo-marca {
  display: inline-flex;
  align-items: baseline;
  gap: 8px;
  border-bottom: 3px solid var(--turquoise);
  padding-bottom: 2px;
}

.logo-sub {
  font-family: var(--cond);
  font-size: 0.72rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}

.nav { display: flex; flex-wrap: wrap; gap: 4px 16px; }

.nav a {
  text-decoration: none;
  font-size: 0.95rem;
  color: var(--ink);
  border-bottom: 1px solid transparent;
  padding: 4px 0;
}

.nav a:hover { border-bottom-color: var(--forest); }

.btn-menu {
  display: none;
  background: var(--card);
  border: 1px solid var(--forest);
  color: var(--forest);
  padding: 8px 12px;
  cursor: pointer;
}

.acciones { display: flex; flex-wrap: wrap; gap: 12px; }

.btn, .btn-solido, .btn-texto, .btn-cerrar, .rapida, .hueco, .tarjeta {
  font: inherit;
}

.btn, .btn-solido {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid var(--forest);
  padding: 12px 18px;
  text-decoration: none;
  cursor: pointer;
  background: transparent;
  color: var(--forest);
  line-height: 1.2;
}

.btn-solido { background: var(--forest); color: var(--paper); }
.btn:hover { background: var(--paper-2); }
.btn-solido:hover { background: #14281e; color: var(--paper); }

.btn:focus-visible,
.btn-solido:focus-visible,
.btn-menu:focus-visible,
.btn-cerrar:focus-visible,
.tarjeta:focus-visible,
.rapida:focus-visible,
.hueco:focus-visible,
.btn-texto:focus-visible {
  outline: 2px solid var(--cobalt);
  outline-offset: 3px;
}

.hero {
  padding: 36px 0 48px;
  border-bottom: 1px solid var(--forest);
}

.hero-grid {
  display: grid;
  gap: 28px;
  align-items: center;
}

.hero h1 { margin: 0 0 14px; }
.hero .lead { margin-bottom: 22px; }

.postal { margin: 0; max-width: 280px; }

.postal img, .tarjeta img, .ficha-foto img {
  width: 100%;
  height: auto;
  background: #fff;
  border: 1px solid var(--forest);
}

.postal figcaption, .ph-cap {
  font-size: 0.82rem;
  color: var(--muted);
  margin-top: 8px;
  line-height: 1.35;
}

.postal figcaption .sci { font-size: 1rem; }

.seccion {
  padding: 56px 0;
  border-bottom: 1px solid rgba(30, 59, 44, 0.35);
}

.proceso {
  display: flex;
  flex-direction: column;
  margin-top: 28px;
  max-width: 720px;
}

.proceso-paso {
  border: 1px solid var(--forest);
  background: var(--card);
  padding: 16px;
  text-align: center;
}

.proceso-paso + .proceso-paso { border-top: 0; }

.proceso-paso p { font-size: 0.92rem; color: var(--muted); margin-top: 6px; }

.proceso-flecha {
  display: flex;
  justify-content: center;
  padding: 2px 0;
  color: var(--olive);
  transform: rotate(90deg);
}

.pilares {
  display: grid;
  gap: 14px;
  margin-top: 26px;
}

.pilar {
  border: 1px solid var(--forest);
  background: var(--card);
  padding: 18px;
}

.pilar .num {
  display: inline-grid;
  place-items: center;
  width: 28px;
  height: 28px;
  border: 1px solid var(--forest);
  font-family: var(--cond);
  font-size: 0.95rem;
  color: var(--forest);
  margin-bottom: 10px;
}

.pilar p { margin-top: 8px; color: var(--ink); }

.mapa-intro { margin-bottom: 18px; }

.mapa-layout { display: grid; gap: 0; align-items: stretch; position: relative; }

.mapa-marco {
  border: 1px solid var(--forest);
  background: var(--card);
  padding: 12px 12px 14px;
  position: relative;
}

.mapa-toolbar {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 8px;
}

.mapa-toolbar p { font-size: 0.82rem; color: var(--muted); }

.norte {
  display: flex;
  flex-direction: column;
  align-items: center;
  font-family: var(--cond);
  font-size: 0.72rem;
  letter-spacing: 0.08em;
  color: var(--forest);
  flex-shrink: 0;
}

.norte-flecha { font-size: 0.9rem; line-height: 1; }

#mapa-canvas {
  height: 78vh;
  min-height: 480px;
  background: #e4dcc8;
  border: 1px solid rgba(30, 59, 44, 0.35);
}

.leaflet-container { font-family: var(--sans); background: #e4dcc8; }

.muni-label {
  background: transparent;
  border: 0;
  box-shadow: none;
  color: var(--forest);
  font-family: var(--cond);
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  font-weight: 500;
  text-shadow: 0 0 4px #f4eedd, 0 0 4px #f4eedd, 0 1px 0 #f4eedd;
  padding: 0;
}

.muni-label::before { display: none; }

.pin-tip, .muni-tip {
  background: var(--card);
  border: 1px solid var(--forest);
  color: var(--ink);
  border-radius: 0;
  box-shadow: none;
  font-size: 12px;
}

.zona-rotulo-icono { background: none; border: 0; }

.zona-rotulo {
  display: block;
  text-align: center;
  font-family: var(--cond);
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--forest);
  line-height: 1.25;
  text-shadow: 0 0 4px #f4eedd, 0 0 4px #f4eedd;
  pointer-events: none;
}

path.zona-tigrilla { cursor: pointer; }

.hueco {
  position: relative;
  z-index: 500;
  display: flex;
  align-items: center;
  gap: 10px;
  background: var(--card);
  border: 1px dashed var(--forest);
  padding: 8px 12px;
  cursor: pointer;
  text-align: left;
  max-width: 230px;
  margin: 0 0 10px 0;
  color: var(--ink);
  box-shadow: none;
}

.hueco strong { display: block; font-size: 0.92rem; }
.hueco em { display: block; font-style: italic; font-size: 0.78rem; color: var(--muted); font-family: var(--sci); }

.pin-hueco {
  width: 14px;
  height: 14px;
  border: 1.5px dashed var(--forest);
  border-radius: 50%;
  flex-shrink: 0;
}

.leyenda {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
  padding: 12px 0 4px;
  border-top: 1px solid rgba(30, 59, 44, 0.3);
  margin-top: 10px;
  font-size: 0.88rem;
}

.leyenda-item, .rapida {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.sim {
  width: 14px;
  height: 14px;
  border: 1px solid var(--ink);
  border-radius: 50%;
  display: inline-block;
  flex-shrink: 0;
  background: var(--olive);
}

.sim--prep {
  border-radius: 2px;
  background: repeating-linear-gradient(-45deg, var(--earth), var(--earth) 2px, var(--card) 2px, var(--card) 4px);
}

.sim--prox { background: var(--card); border-style: dashed; }

.sim--zona {
  border-radius: 2px;
  border-style: dashed;
  background: repeating-linear-gradient(-45deg, rgba(30, 59, 44, 0.55), rgba(30, 59, 44, 0.55) 2px, var(--card) 2px, var(--card) 5px);
}

.fichas-rapidas {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  margin-top: 8px;
}

.rapidas-kicker { margin: 0 4px 0 0; }

.rapida {
  border: 1px solid var(--forest);
  background: var(--card);
  color: var(--ink);
  padding: 6px 10px;
  cursor: pointer;
  font-size: 0.88rem;
}

.rapida:hover { background: var(--paper-2); }

.avisos-mapa { margin-top: 10px; display: grid; gap: 6px; }

.aviso {
  font-size: 0.86rem;
  color: var(--ink);
  border-left: 3px solid var(--earth);
  padding: 4px 0 4px 10px;
}

.ficha { display: none; }

.mapa-layout.ficha-abierta .ficha {
  display: flex;
  flex-direction: column;
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 650;
  max-height: 68%;
  overflow: auto;
  background: var(--card);
  border: 1px solid var(--forest);
  border-radius: 18px 18px 0 0;
  box-shadow: 0 -10px 28px rgba(20, 24, 26, 0.16);
  padding: 8px 16px 20px;
}

.ficha-asa {
  width: 42px;
  height: 4px;
  background: var(--paper-2);
  border-radius: 2px;
  margin: 4px auto 10px;
}

.ficha-top {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  align-items: flex-start;
  margin-bottom: 12px;
  padding-bottom: 12px;
  border-bottom: 1px solid rgba(30, 59, 44, 0.3);
}

.ficha-top h3 { font-size: 1.35rem; color: var(--forest); }
.ficha-top h3:focus { outline: none; }

.btn-cerrar {
  border: 1px solid var(--forest);
  background: var(--card);
  width: 36px;
  height: 36px;
  cursor: pointer;
  font-size: 1.3rem;
  line-height: 1;
  color: var(--forest);
  flex-shrink: 0;
}

.ficha-cuerpo {
  display: grid;
  grid-template-columns: 148px minmax(0, 1fr);
  gap: 14px;
  align-items: start;
}

.ficha-foto img { height: auto; }

.ficha-vacio, .ph-vacio {
  aspect-ratio: 10 / 15;
  border: 1px dashed var(--forest);
  display: grid;
  place-items: center;
  color: var(--muted);
  background:
    repeating-linear-gradient(-45deg, transparent, transparent 8px, rgba(30, 59, 44, 0.05) 8px, rgba(30, 59, 44, 0.05) 16px);
  font-family: var(--cond);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  font-size: 0.75rem;
  text-align: center;
  padding: 8px;
}

.btn-texto {
  margin-top: 8px;
  background: none;
  border: 0;
  padding: 0;
  color: var(--forest);
  text-decoration: underline;
  cursor: pointer;
  font-size: 0.85rem;
}

.ficha dt {
  font-family: var(--cond);
  font-size: 0.7rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
  margin-top: 10px;
}

.ficha dt:first-child { margin-top: 0; }
.ficha dd { margin: 2px 0 0; font-size: 0.95rem; }

.estado {
  display: inline-block;
  border: 1px solid var(--forest);
  padding: 1px 8px;
  font-size: 0.82rem;
  color: var(--forest);
}

.estado--prep { border-style: dashed; }

.ficha-desc { margin-top: 14px; font-size: 0.95rem; }

.ficha-aviso { margin-top: 10px; }

.ficha-cc0 {
  margin-top: 12px;
  font-size: 0.9rem;
  border-top: 1px solid rgba(30, 59, 44, 0.3);
  padding-top: 12px;
}

.galeria {
  display: grid;
  gap: 14px;
  margin-top: 22px;
}

.tarjeta {
  border: 1px solid var(--forest);
  background: var(--card);
  padding: 12px;
  text-align: left;
  cursor: pointer;
  width: 100%;
  color: inherit;
}

.tarjeta:hover { background: #fff; }

.tarjeta[aria-current="true"] { box-shadow: inset 0 0 0 2px var(--olive); }

.tarjeta img, .tarjeta .ph-vacio { margin-bottom: 10px; }

.tarjeta h3 { margin-bottom: 2px; font-size: 1.05rem; }

.tarjeta .nombre-cientifico { display: block; margin-bottom: 8px; font-size: 1.05rem; }

.tarjeta-meta {
  font-size: 0.82rem;
  color: var(--muted);
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.tarjeta--prox { border-style: dashed; cursor: default; background: transparent; }
.tarjeta--prox:hover { background: transparent; }

.cc0-caja, .contacto-caja {
  border: 1px solid var(--forest);
  background: var(--card);
  padding: 22px 20px;
  margin-top: 16px;
  max-width: 720px;
}

.cc0-lista {
  margin: 16px 0 0;
  padding: 0;
  list-style: none;
  display: grid;
  gap: 8px;
}

.cc0-lista li { padding-left: 18px; position: relative; }

.cc0-lista li::before {
  content: "";
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--olive);
  position: absolute;
  left: 0;
  top: 0.45em;
}

.cc0-pie { margin-top: 16px; font-size: 0.88rem; color: var(--muted); }

.contacto-quien { color: var(--muted); margin-bottom: 6px; }

.contacto-correo {
  font-family: var(--serif);
  font-size: 1.45rem;
  font-weight: 560;
  color: var(--forest);
  text-decoration: none;
  border-bottom: 3px solid var(--turquoise);
}

.contacto-caja .acciones { margin-top: 18px; }

.pie {
  padding: 28px 0 40px;
  font-size: 0.88rem;
  color: var(--muted);
}

.pie-inner { display: grid; gap: 8px; }
.pie strong { color: var(--ink); }
.pie-mapa { max-width: 46rem; }

@media (min-width: 720px) {
  .wrap { padding: 0 32px; }
  .galeria { grid-template-columns: 1fr 1fr; }
  .cc0-lista { grid-template-columns: 1fr 1fr; gap: 8px 24px; }
  .pilares { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .proceso { flex-direction: row; align-items: stretch; }
  .proceso-paso { flex: 1; }
  .proceso-paso + .proceso-paso { border-top: 1px solid var(--forest); border-left: 0; }
  .proceso-flecha { align-items: center; padding: 0 6px; transform: none; }
}

@media (min-width: 861px) {
  .hero { padding: 64px 0 72px; }
  .seccion { padding: 72px 0; }
  .hero-grid { grid-template-columns: minmax(0, 1.15fr) minmax(220px, 0.62fr); gap: 48px; }
  .postal { justify-self: end; }
  .galeria { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  #mapa-canvas { height: 72vh; min-height: 620px; }

  .mapa-layout.ficha-abierta {
    grid-template-columns: minmax(0, 1fr) 380px;
    gap: 16px;
    align-items: stretch;
  }

  .mapa-layout.ficha-abierta .ficha {
    position: static;
    max-height: 72vh;
    height: auto;
    border-radius: 0;
    box-shadow: none;
    overflow: auto;
  }

  .ficha-asa { display: none; }
}

@media (max-width: 860px) {
  .mapa-layout.ficha-abierta .ficha {
    position: fixed;
    left: 0;
    right: 0;
    bottom: 0;
    top: auto;
    max-height: 72vh;
    z-index: 1100;
  }

  .logo-sub { display: none; }
  .btn-menu { display: inline-flex; }
  .cabecera-inner { min-height: 60px; }

  .nav {
    display: none;
    flex-direction: column;
    align-items: stretch;
    position: absolute;
    left: 0;
    right: 0;
    top: 100%;
    background: var(--paper);
    border-bottom: 1px solid var(--forest);
    padding: 8px 20px 14px;
    z-index: 30;
  }

  .cabecera.menu-abierto .nav { display: flex; }
  .nav a { padding: 10px 0; border-bottom: 1px solid rgba(30, 59, 44, 0.2); }
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
}
```

## `src/main.ts`

```ts
import "@fontsource-variable/fraunces";
import "@fontsource-variable/inter";
import "@fontsource/oswald/500.css";
import "@fontsource/cormorant-garamond/500-italic.css";
import "@fontsource/cormorant-garamond/600-italic.css";
import "leaflet/dist/leaflet.css";
import "./estilos.css";

import { cargarEspecies, etiquetaEstado, textoPieza } from "./datos";
import { iniciarMapa, type ControlMapa } from "./mapa";
import type { Especie } from "./tipos";

const PROXIMA = {
  id: "proxima",
  nombreComun: "Próxima especie",
  nombreCientifico: "Aún no activada",
  pieza: "Aún sin número",
  producto: "Postal 10 × 15 cm (previsto)",
  estado: "Hueco reservado",
  estadoClase: "estado--prep",
  descripcion: "Este es el hueco para la próxima especie. Todavía no está escogida: no hay ilustración ni lugar en el mapa.",
  nota: "Cuando haya una especie nueva, su ilustración se publicará en CC0, igual que las otras.",
  alt: "",
};

const especies = cargarEspecies();
const porId = new Map(especies.map((e) => [e.id, e]));

const cabecera = document.getElementById("cabecera")!;
const btnMenu = document.getElementById("btn-menu")!;
const layout = document.getElementById("mapa-layout")!;
const ficha = document.getElementById("ficha")!;
const btnCerrar = document.getElementById("ficha-cerrar")!;
const img = document.getElementById("ficha-img") as HTMLImageElement;
const vacio = document.getElementById("ficha-vacio")!;
const cap = document.getElementById("ficha-cap")!;
const btnLado = document.getElementById("ficha-lado") as HTMLButtonElement;
const titulo = document.getElementById("ficha-comun")!;

let mapa: ControlMapa | null = null;
let abierta: string | null = null;
let mostrandoReverso = false;

function setMenu(abierto: boolean) {
  cabecera.classList.toggle("menu-abierto", abierto);
  btnMenu.setAttribute("aria-expanded", abierto ? "true" : "false");
  btnMenu.textContent = abierto ? "Cerrar" : "Menú";
}

btnMenu.addEventListener("click", () => {
  setMenu(!cabecera.classList.contains("menu-abierto"));
});

document.querySelectorAll("#nav-principal a").forEach((a) => {
  a.addEventListener("click", () => setMenu(false));
});

function escribirUrl(id: string | null) {
  const url = new URL(window.location.href);
  if (id) url.searchParams.set("ficha", id);
  else url.searchParams.delete("ficha");
  const siguiente = `${url.pathname}${url.search}${url.hash}`;
  const actual = `${window.location.pathname}${window.location.search}${window.location.hash}`;
  if (siguiente !== actual) {
    history.replaceState({ ficha: id }, "", siguiente);
  }
}

function leerFicha(): string | null {
  const id = new URLSearchParams(window.location.search).get("ficha");
  if (!id) return null;
  if (id === "proxima" || porId.has(id)) return id;
  return null;
}

function pintarLado(especie: Especie) {
  const reverso = Boolean(especie.reverso) && mostrandoReverso;
  img.hidden = false;
  vacio.hidden = true;
  if (reverso && especie.reverso) {
    img.src = especie.reverso;
    img.alt = especie.reversoAlt ?? `Reverso de la postal de ${especie.nombreComun}.`;
    cap.textContent = "Postal, reverso";
    btnLado.textContent = "Ver el frente";
  } else {
    img.src = especie.ilustracion;
    img.alt = especie.ilustracionAlt;
    cap.textContent = especie.leyendaIlustracion ?? "Ilustración";
    btnLado.textContent = "Ver el reverso";
  }
  btnLado.hidden = !especie.reverso;
}

function pintarFicha(id: string) {
  const estado = document.getElementById("ficha-estado")!;
  if (id === "proxima") {
    titulo.textContent = PROXIMA.nombreComun;
    document.getElementById("ficha-cientifico")!.textContent = PROXIMA.nombreCientifico;
    document.getElementById("ficha-pieza")!.textContent = PROXIMA.pieza;
    document.getElementById("ficha-producto")!.textContent = PROXIMA.producto;
    estado.textContent = PROXIMA.estado;
    estado.className = `estado ${PROXIMA.estadoClase}`;
    document.getElementById("ficha-desc")!.textContent = PROXIMA.descripcion;
    const aviso = document.getElementById("ficha-aviso")!;
    aviso.hidden = true;
    aviso.textContent = "";
    document.getElementById("ficha-nota")!.textContent = PROXIMA.nota;
    img.hidden = true;
    img.removeAttribute("src");
    vacio.hidden = false;
    cap.textContent = "Aún sin ilustrar";
    btnLado.hidden = true;
    return;
  }
  const especie = porId.get(id);
  if (!especie) return;
  titulo.textContent = especie.nombreComun;
  document.getElementById("ficha-cientifico")!.textContent = especie.nombreCientifico;
  const extra = especie.detalle ? ` · ${especie.detalle}` : "";
  document.getElementById("ficha-pieza")!.textContent = textoPieza(especie.pieza);
  document.getElementById("ficha-producto")!.textContent = `${especie.producto}${extra}`;
  estado.textContent = etiquetaEstado(especie.estado);
  estado.className = especie.estado === "en preparación" ? "estado estado--prep" : "estado";
  document.getElementById("ficha-desc")!.textContent = especie.descripcion;
  const aviso = document.getElementById("ficha-aviso")!;
  aviso.textContent = especie.mapa.aviso;
  aviso.hidden = !especie.mapa.aviso;
  document.getElementById("ficha-nota")!.textContent = especie.licenciaNota;
  mostrandoReverso = false;
  pintarLado(especie);
}

function marcarTarjetas(id: string | null) {
  document.querySelectorAll<HTMLElement>("[data-ficha]").forEach((el) => {
    const activo = el.dataset.ficha === id && el.classList.contains("tarjeta");
    if (activo) el.setAttribute("aria-current", "true");
    else el.removeAttribute("aria-current");
  });
}

function abrir(id: string, opts: { volar?: boolean; scroll?: boolean; enfocar?: boolean } = {}) {
  if (id !== "proxima" && !porId.has(id)) return;
  pintarFicha(id);
  ficha.hidden = false;
  layout.classList.add("ficha-abierta");
  layout.dataset.especie = id;
  abierta = id;
  escribirUrl(id);
  marcarTarjetas(id);
  if (opts.scroll) {
    document.getElementById("mapa")?.scrollIntoView({
      behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
      block: "start",
    });
  }
  window.requestAnimationFrame(() => {
    mapa?.alCambiarTamano();
    if (opts.volar && id !== "proxima") mapa?.enfocar(id);
    mapa?.marcar(id === "proxima" ? null : id);
  });
  if (opts.enfocar) titulo.focus();
}

function cerrar() {
  ficha.hidden = true;
  layout.classList.remove("ficha-abierta");
  delete layout.dataset.especie;
  abierta = null;
  escribirUrl(null);
  marcarTarjetas(null);
  mapa?.marcar(null);
  window.setTimeout(() => mapa?.alCambiarTamano(), 60);
}

btnCerrar.addEventListener("click", cerrar);
document.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape" && abierta) cerrar();
});

btnLado.addEventListener("click", () => {
  if (!abierta || abierta === "proxima") return;
  const especie = porId.get(abierta);
  if (!especie) return;
  mostrandoReverso = !mostrandoReverso;
  pintarLado(especie);
});

function pintarGaleria() {
  const grid = document.getElementById("galeria-grid");
  const hueco = grid?.querySelector(".tarjeta--prox");
  if (!grid || !hueco) return;
  for (const especie of especies) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = especie.estado === "en preparación" ? "tarjeta tarjeta--prep" : "tarjeta";
    btn.dataset.ficha = especie.id;
    const meta = [
      textoPieza(especie.pieza),
      especie.producto,
      `Estado: ${especie.estado}`,
    ];
    if (especie.detalle) meta.push(especie.detalle);
    if (especie.sensible) meta.push("Especie amenazada · zona generalizada");
    btn.innerHTML = `
      <img src="${especie.ilustracion}" alt="" width="400" height="600">
      <h3></h3>
      <span class="nombre-cientifico"></span>
      <div class="tarjeta-meta"></div>
    `;
    btn.querySelector("img")!.alt = especie.ilustracionAlt;
    btn.querySelector("h3")!.textContent = especie.nombreComun;
    btn.querySelector(".nombre-cientifico")!.textContent = especie.nombreCientifico;
    const caja = btn.querySelector(".tarjeta-meta")!;
    for (const linea of meta) {
      const span = document.createElement("span");
      span.textContent = linea;
      caja.append(span);
    }
    btn.addEventListener("click", () => abrir(especie.id, { volar: true, scroll: true, enfocar: true }));
    grid.insertBefore(btn, hueco);
  }
}

function pintarRapidas() {
  const caja = document.getElementById("fichas-rapidas");
  if (!caja) return;
  const tituloRapido = document.createElement("p");
  tituloRapido.className = "rapidas-kicker";
  tituloRapido.textContent = "Abrir ficha";
  caja.append(tituloRapido);
  for (const especie of especies) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "rapida";
    btn.dataset.ficha = especie.id;
    btn.innerHTML = `<span class="sim" aria-hidden="true"></span><span></span>`;
    const sim = btn.querySelector(".sim") as HTMLElement;
    if (especie.mapa.tipo === "zona") sim.classList.add("sim--zona");
    else sim.style.background = especie.color;
    btn.querySelector("span:last-child")!.textContent = especie.nombreComun;
    btn.addEventListener("click", () => abrir(especie.id, { volar: true, scroll: false, enfocar: true }));
    caja.append(btn);
  }
  const prox = document.createElement("button");
  prox.type = "button";
  prox.className = "rapida";
  prox.dataset.ficha = "proxima";
  prox.innerHTML = `<span class="sim sim--prox" aria-hidden="true"></span><span>Próxima especie</span>`;
  prox.addEventListener("click", () => abrir("proxima", { scroll: false, enfocar: true }));
  caja.append(prox);
}

document.querySelectorAll<HTMLElement>("[data-ficha]").forEach((el) => {
  if (el.dataset.ficha !== "proxima") return;
  el.addEventListener("click", () => abrir("proxima", { scroll: false, enfocar: true }));
});

pintarGaleria();
pintarRapidas();

mapa = iniciarMapa({
  especies,
  alAbrir: (id) => abrir(id, { volar: false, scroll: false, enfocar: false }),
  fichaActual: () => abierta,
});

window.addEventListener("resize", () => mapa?.alCambiarTamano());

const inicial = leerFicha();
if (inicial) {
  window.setTimeout(() => abrir(inicial, { volar: true, scroll: true, enfocar: false }), 400);
}
```

## `src/mapa.ts`

```ts
import L from "leaflet";
import type { Especie } from "./tipos";

const NS = "http://www.w3.org/2000/svg";

export type ControlMapa = {
  enfocar(id: string): void;
  marcar(id: string | null): void;
  alCambiarTamano(): void;
};

function inyectarTrama(map: L.Map) {
  const svg = map.getPane("overlayPane")?.querySelector("svg");
  if (!svg || svg.querySelector("#trama-tigrilla")) return;
  const defs = document.createElementNS(NS, "defs");
  const pattern = document.createElementNS(NS, "pattern");
  pattern.setAttribute("id", "trama-tigrilla");
  pattern.setAttribute("patternUnits", "userSpaceOnUse");
  pattern.setAttribute("width", "8");
  pattern.setAttribute("height", "8");
  pattern.setAttribute("patternTransform", "rotate(45)");
  const fondo = document.createElementNS(NS, "rect");
  fondo.setAttribute("width", "8");
  fondo.setAttribute("height", "8");
  fondo.setAttribute("fill", "#4A6B2A");
  fondo.setAttribute("fill-opacity", "0.22");
  const linea = document.createElementNS(NS, "line");
  linea.setAttribute("x1", "0");
  linea.setAttribute("y1", "0");
  linea.setAttribute("x2", "0");
  linea.setAttribute("y2", "8");
  linea.setAttribute("stroke", "#1E3B2C");
  linea.setAttribute("stroke-width", "1.6");
  pattern.append(fondo, linea);
  defs.append(pattern);
  svg.prepend(defs);
}

function hacerAccesible(el: Element | null | undefined, etiqueta: string, alActivar: () => void) {
  if (!el) return;
  el.setAttribute("role", "button");
  el.setAttribute("tabindex", "0");
  el.setAttribute("aria-label", etiqueta);
  el.addEventListener("keydown", (ev) => {
    const tecla = (ev as KeyboardEvent).key;
    if (tecla === "Enter" || tecla === " ") {
      ev.preventDefault();
      alActivar();
    }
  });
}

export function iniciarMapa(opciones: {
  especies: Especie[];
  alAbrir: (id: string) => void;
  fichaActual: () => string | null;
}): ControlMapa {
  const lienzo = document.getElementById("mapa-canvas");
  if (!lienzo) throw new Error("No está el lienzo del mapa");

  const mapa = L.map(lienzo, {
    scrollWheelZoom: false,
    zoomControl: false,
    minZoom: 9,
    maxZoom: 16,
  });
  L.control.zoom({ position: "topright" }).addTo(mapa);
  const hueco = document.querySelector<HTMLButtonElement>(".hueco");
  if (hueco) {
    const Hueco = L.Control.extend({
      onAdd() {
        const caja = L.DomUtil.create("div");
        caja.append(hueco);
        L.DomEvent.disableClickPropagation(caja);
        return caja;
      },
    });
    new Hueco({ position: "bottomleft" }).addTo(mapa);
  }
  mapa.on("click", () => {
    if (!mapa.scrollWheelZoom.enabled()) mapa.scrollWheelZoom.enable();
  });

  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution:
      '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> · Límites municipales OSM (ODbL)',
    maxZoom: 19,
  }).addTo(mapa);

  const marcos = new Map<string, L.LatLngBounds>();
  const pines = new Map<string, L.CircleMarker[]>();
  let zona: L.Polygon | null = null;

  function duracion(): number {
    return window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 0.7;
  }

  for (const especie of opciones.especies) {
    if (especie.mapa.tipo === "zona") {
      const poly = L.polygon(especie.mapa.poligono, {
        className: "zona-tigrilla",
        color: "#1E3B2C",
        weight: 1.75,
        dashArray: "7 5",
        fillColor: "#4A6B2C",
        fillOpacity: 0.2,
        interactive: true,
      });
      const abrir = () => opciones.alAbrir(especie.id);
      poly.on("click", (ev) => {
        L.DomEvent.stopPropagation(ev);
        abrir();
      });
      poly.on("add", () => {
        inyectarTrama(mapa);
        poly.setStyle({ fillColor: "url(#trama-tigrilla)", fillOpacity: 1 });
        const etiqueta = `${especie.nombreComun}, en preparación. Zona generalizada, sin punto. Abrir ficha.`;
        hacerAccesible(poly.getElement(), etiqueta, abrir);
      });
      poly.addTo(mapa);
      const centro = poly.getBounds().getCenter();
      const rotulo = L.marker(centro, {
        interactive: false,
        keyboard: false,
        icon: L.divIcon({
          className: "zona-rotulo-icono",
          html: `<span class="zona-rotulo">Zona generalizada<br>sin punto exacto</span>`,
          iconSize: [140, 36],
          iconAnchor: [70, 18],
        }),
      });
      rotulo.addTo(mapa);
      marcos.set(especie.id, poly.getBounds());
      zona = poly;
      continue;
    }

    if (especie.sensible) {
      console.warn("No se dibujan puntos de una especie sensible:", especie.id);
      continue;
    }

    const grupo: L.CircleMarker[] = [];
    const coords: L.LatLngExpression[] = [];
    especie.mapa.puntos.forEach((punto, indice) => {
      const ll: L.LatLngExpression = [punto.lat, punto.lng];
      coords.push(ll);
      const pin = L.circleMarker(ll, {
        radius: indice === 0 ? 8 : 6.5,
        color: "#14181A",
        weight: 1.5,
        fillColor: especie.color,
        fillOpacity: 1,
        bubblingMouseEvents: false,
      });
      const donde = punto.municipio ? ` · ${punto.municipio}` : "";
      const texto = `${especie.nombreComun}${donde}. Zona agrupada, no un punto exacto.`;
      pin.bindTooltip(texto, { direction: "top", offset: [0, -6], className: "pin-tip" });
      const abrir = () => opciones.alAbrir(especie.id);
      pin.on("click", (ev) => {
        L.DomEvent.stopPropagation(ev);
        abrir();
      });
      pin.on("add", () => {
        hacerAccesible(pin.getElement(), `${texto} Abrir ficha.`, abrir);
      });
      pin.addTo(mapa);
      grupo.push(pin);
    });
    pines.set(especie.id, grupo);
    if (coords.length) marcos.set(especie.id, L.latLngBounds(coords));
  }

  const alFrente = () => {
    for (const grupo of pines.values()) {
      grupo.forEach((pin) => {
        if (pin.getElement()) pin.bringToFront();
      });
    }
  };

  mapa.whenReady(() => {
    inyectarTrama(mapa);
    alFrente();
  });

  const limitesValle = L.latLngBounds([5.97, -75.73], [6.52, -75.21]);

  fetch("/mapa/municipios.geojson")
    .then((res) => {
      if (!res.ok) throw new Error(String(res.status));
      return res.json() as Promise<GeoJSON.FeatureCollection>;
    })
    .then((data) => {
      const capa = L.geoJSON(data, {
        style: {
          color: "#1E3B2C",
          weight: 1.6,
          fillColor: "#4A6B2A",
          fillOpacity: 0.12,
        },
        onEachFeature(feature, layer) {
          const nombre = String(feature.properties?.nombre ?? "");
          if (!nombre) return;
          layer.bindTooltip(nombre, {
            sticky: true,
            direction: "top",
            className: "muni-tip",
          });
        },
      }).addTo(mapa);
      capa.bringToBack();
      const bounds = capa.getBounds();
      mapa.setMaxBounds(bounds.pad(0.45));
      const abierta = opciones.fichaActual();
      const marco = abierta ? marcos.get(abierta) : undefined;
      if (marco) mapa.fitBounds(marco.pad(0.6), { maxZoom: 12, padding: [36, 36] });
      else mapa.fitBounds(bounds, { padding: [28, 28] });
      if (zona) zona.bringToFront();
      alFrente();
    })
    .catch(() => {
      L.rectangle(limitesValle, {
        color: "#1E3B2C",
        weight: 1.5,
        fillColor: "#4A6B2A",
        fillOpacity: 0.08,
        interactive: false,
      }).addTo(mapa);
      mapa.fitBounds(limitesValle, { padding: [24, 24] });
    });

  return {
    enfocar(id: string) {
      const marco = marcos.get(id);
      if (!marco) {
        mapa.fitBounds(limitesValle, { padding: [28, 28], animate: duracion() > 0 });
        return;
      }
      mapa.flyToBounds(marco.pad(0.6), { maxZoom: 12, duration: duracion() });
    },
    marcar(id: string | null) {
      for (const [espId, grupo] of pines) {
        const especie = opciones.especies.find((e) => e.id === espId);
        grupo.forEach((pin, indice) => {
          const activo = espId === id;
          pin.setStyle({
            radius: activo ? 10 : indice === 0 ? 8 : 6.5,
            weight: activo ? 2.5 : 1.5,
            color: "#14181A",
          });
          pin.setRadius(activo ? 10 : indice === 0 ? 8 : 6.5);
          if (especie) pin.setStyle({ fillColor: especie.color });
        });
      }
      if (zona) {
        const activa = id === opciones.especies.find((e) => e.mapa.tipo === "zona")?.id;
        zona.setStyle({ weight: activa ? 2.75 : 1.75 });
      }
    },
    alCambiarTamano() {
      mapa.invalidateSize();
    },
  };
}
```

## `src/tipos.ts`

```ts
export type Estado = "creado" | "en preparación";

export type Punto = {
  /** Centro de una celda agrupada. No es la coordenada de un individuo. */
  lat: number;
  lng: number;
  municipio?: string;
};

export type MapaPuntos = {
  tipo: "puntos";
  aviso: string;
  fuente: string;
  cita: string;
  puntos: Punto[];
};

export type MapaZona = {
  tipo: "zona";
  aviso: string;
  /** Anillo [lat, lng]. Zona amplia, sin un punto de presencia. */
  poligono: [number, number][];
};

export type Especie = {
  id: string;
  pieza: number;
  nombreComun: string;
  nombreCientifico: string;
  estado: Estado;
  producto: string;
  /** Dato corto del producto, por ejemplo la tirada. */
  detalle?: string;
  descripcion: string;
  ilustracion: string;
  ilustracionAlt: string;
  leyendaIlustracion?: string;
  reverso?: string;
  reversoAlt?: string;
  /** Color del marcador. No se usa si el mapa es una zona. */
  color: string;
  licenciaNota: string;
  /**
   * Si es true, el mapa no dibuja puntos aunque el archivo los traiga.
   * Sirve para especies amenazadas o de ubicación sensible.
   */
  sensible?: boolean;
  mapa: MapaPuntos | MapaZona;
};

export type FichaId = string;
```

## `tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "useDefineForClassFields": true,
    "lib": ["ES2022", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "isolatedModules": true,
    "noEmit": true,
    "strict": true,
    "resolveJsonModule": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "types": ["vite/client"]
  },
  "include": ["src"]
}
```

## `vite.config.ts`

```ts
import { defineConfig } from "vite";

export default defineConfig({
  server: { host: "127.0.0.1", port: 5173 },
  preview: { host: "127.0.0.1", port: 4173 },
});
```
