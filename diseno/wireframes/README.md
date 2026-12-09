# Wireframes de landing — Nativo MDE

Wireframes de baja fidelidad (escala de grises, cajas, X en el lugar de las ilustraciones, sin color ni marca) para la landing de Nativo MDE: símbolos naturales ilustrados de Medellín y el valle de Aburrá, con licencia CC0.

Nada de esto está publicado ni desplegado.

- Landing: `index.html` (con `styles.css` y `app.js`)
- Capturas a página completa:
  - `wireframe-desktop.png` (1440 px de ancho)
  - `wireframe-movil.png` (390 px de ancho)
  - `ficha-abierta-desktop.png`
  - `ficha-abierta-movil.png`

## Estructura de secciones

1. **Hero** — titular, subtítulo y dos botones: Ver el mapa / Ver la galería.
2. **Qué es Nativo MDE** — explicación del proyecto y el paso especie → ilustración → pieza CC0.
3. **Qué buscamos** — que la gente vea y quiera la fauna y la flora nativa del valle, con símbolos abiertos, reutilizables y validados científicamente.
4. **Mapa** — esquema de los diez municipios del valle de Aburrá (Barbosa, Girardota, Copacabana, Bello, Medellín, Envigado, Itagüí, Sabaneta, La Estrella, Caldas). Marcadores de las especies activadas, zona generalizada de la tigrilla, hueco de «Próxima especie» y leyenda de estados.
5. **Ficha de especie** — se abre al tocar un marcador o una tarjeta de la galería. En escritorio es un panel al lado del mapa; en móvil, una hoja inferior.
6. **Galería de piezas** — barranquero andino, titiribí pechirrojo, tigrilla lanuda andina (en preparación) y el hueco de la próxima especie.
7. **Licencia CC0** — explicada en llano: puedes usarla, copiarla, modificarla, incluso comercialmente, sin pedir permiso ni atribuir.
8. **Contacto** — formulario simple (nombre, correo, mensaje) y pie de página.

Las notas numeradas en gris, al lado de cada bloque (en móvil, debajo), explican las interacciones.

## Qué es interactivo

- Los botones del hero y la navegación desplazan a la sección correspondiente.
- En móvil, el botón «Menú» despliega o cierra la navegación.
- Tocar un marcador del mapa, la zona de la tigrilla, el hueco «Próxima especie» o una tarjeta de especie en la galería abre la ficha.
- La ficha se cierra con el botón × o con la tecla Escape.
- Se puede abrir una ficha desde la URL: `index.html?ficha=barranquero` (también `titiribi`, `tigrilla` o `proxima`).

## Qué es simulado

- El formulario de contacto no envía ni guarda nada; solo muestra un aviso de que está simulado.
- Las ilustraciones son rectángulos con una X. No hay artes finales.
- El número de pieza aparece como «Pieza N.º [—]»: no se inventó una numeración.
- La posición de los marcadores es ilustrativa, no un avistamiento ni un punto real. La tigrilla, por ser especie amenazada, se muestra solo como zona generalizada, nunca con un punto exacto.
- El mapa es esquemático: las cajas no son los límites geográficos reales de cada municipio.
- No hay backend, dominio, pago ni publicación.

## Cómo verlo en local

Abre `index.html` en el navegador, o sirve la carpeta con cualquier servidor estático local. Las capturas se generaron con Chromium en modo headless, a 1440 px y 390 px de ancho.
