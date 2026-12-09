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
