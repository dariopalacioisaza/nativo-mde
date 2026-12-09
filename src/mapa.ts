import L from "leaflet";
import type { Especie } from "./tipos";

const NS = "http://www.w3.org/2000/svg";

export type FiltroMapa = "todas" | "creado" | "preparacion" | "proxima";

export type ControlMapa = {
  enfocar(id: string): void;
  marcar(id: string | null): void;
  filtrar(filtro: FiltroMapa): void;
  alCambiarTamano(): void;
};

const COLORES_MUNI: Record<string, string> = {
  Barbosa: "#E8E0C6",
  Girardota: "#E1E6C9",
  Copacabana: "#EBDDC2",
  Bello: "#E8E0C6",
  Medellín: "#E1E6C9",
  Itagüí: "#E8E0C6",
  Envigado: "#EBDDC2",
  Sabaneta: "#E1E6C9",
  "La Estrella": "#EBDDC2",
  Caldas: "#E8E0C6",
};

const ETIQUETAS_MUNI: Record<string, [number, number]> = {
  Barbosa: [6.438, -75.332],
  Girardota: [6.378, -75.446],
  Copacabana: [6.364, -75.494],
  Bello: [6.362, -75.592],
  Medellín: [6.258, -75.655],
  Itagüí: [6.182, -75.622],
  Envigado: [6.152, -75.525],
  Sabaneta: [6.132, -75.595],
  "La Estrella": [6.142, -75.652],
  Caldas: [6.052, -75.628],
};

// Trazo estilizado del río Aburrá / Medellín de sur a norte por el eje del valle
const RIO_ABURRA: [number, number][] = [
  [6.025, -75.642],
  [6.085, -75.635],
  [6.148, -75.616],
  [6.182, -75.594],
  [6.245, -75.576],
  [6.312, -75.562],
  [6.342, -75.536],
  [6.358, -75.492],
  [6.382, -75.442],
  [6.425, -75.375],
  [6.452, -75.318],
];

function estadoDeFiltro(estado: Especie["estado"]): "creado" | "preparacion" {
  return estado === "creado" ? "creado" : "preparacion";
}

function inyectarTrama(map: L.Map) {
  const svg = map.getPane("overlayPane")?.querySelector("svg");
  if (!svg || svg.querySelector("#trama-tigrilla")) return;
  const defs = document.createElementNS(NS, "defs");
  const pattern = document.createElementNS(NS, "pattern");
  pattern.setAttribute("id", "trama-tigrilla");
  pattern.setAttribute("patternUnits", "userSpaceOnUse");
  pattern.setAttribute("width", "10");
  pattern.setAttribute("height", "10");
  pattern.setAttribute("patternTransform", "rotate(40)");
  const fondo = document.createElementNS(NS, "rect");
  fondo.setAttribute("width", "10");
  fondo.setAttribute("height", "10");
  fondo.setAttribute("fill", "#F2B01E");
  fondo.setAttribute("fill-opacity", "0.24");
  const linea = document.createElementNS(NS, "line");
  linea.setAttribute("x1", "0");
  linea.setAttribute("y1", "0");
  linea.setAttribute("x2", "0");
  linea.setAttribute("y2", "10");
  linea.setAttribute("stroke", "#8A5A00");
  linea.setAttribute("stroke-width", "1.8");
  linea.setAttribute("stroke-opacity", "0.62");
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

function centroDePoligono(feature: GeoJSON.Feature): [number, number] | null {
  const geom = feature.geometry;
  if (!geom) return null;
  const anillo =
    geom.type === "Polygon"
      ? geom.coordinates[0]
      : geom.type === "MultiPolygon"
        ? geom.coordinates[0]?.[0]
        : null;
  if (!anillo?.length) return null;
  let minLat = 90;
  let maxLat = -90;
  let minLng = 180;
  let maxLng = -180;
  for (const [lng, lat] of anillo) {
    if (lat < minLat) minLat = lat;
    if (lat > maxLat) maxLat = lat;
    if (lng < minLng) minLng = lng;
    if (lng > maxLng) maxLng = lng;
  }
  return [(minLat + maxLat) / 2, (minLng + maxLng) / 2];
}

export function iniciarMapa(opciones: {
  especies: Especie[];
  alAbrir: (id: string, origen?: HTMLElement) => void;
  fichaActual: () => string | null;
}): ControlMapa {
  const lienzo = document.getElementById("mapa-canvas");
  if (!lienzo) throw new Error("No está el lienzo del mapa");

  const limitesValle = L.latLngBounds([5.99, -75.73], [6.5, -75.24]);

  const mapa = L.map(lienzo, {
    scrollWheelZoom: false,
    zoomControl: false,
    attributionControl: false,
    minZoom: 9,
    maxZoom: 15,
    center: [6.245, -75.5],
    zoom: 10,
  });
  mapa.fitBounds(limitesValle, { padding: [24, 24] });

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
    new Hueco({ position: "topleft" }).addTo(mapa);
  }

  mapa.on("click", () => {
    if (!mapa.scrollWheelZoom.enabled()) mapa.scrollWheelZoom.enable();
  });

  const marcos = new Map<string, L.LatLngBounds>();
  const pinesSecundarios = new Map<string, L.CircleMarker[]>();
  const medallones = new Map<string, L.Marker>();
  const especiesPorId = new Map(opciones.especies.map((e) => [e.id, e]));
  let zona: L.Polygon | null = null;
  let zonaHalo: L.Polygon | null = null;
  let zonaChip: L.Marker | null = null;
  let zonaEspecie: Especie | null = null;
  let filtroActual: FiltroMapa = "todas";
  let activoId: string | null = null;

  function duracion(): number {
    return window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 0.7;
  }

  function esVisibleBajoFiltro(especie: Especie): boolean {
    if (filtroActual === "todas") return true;
    return estadoDeFiltro(especie.estado) === filtroActual;
  }

  function aplicarEstilos() {
    for (const [espId, grupo] of pinesSecundarios) {
      const especie = especiesPorId.get(espId);
      if (!especie) continue;
      const visible = esVisibleBajoFiltro(especie);
      const activo = espId === activoId;
      grupo.forEach((pin) => {
        const el = pin.getElement();
        if (!el) return;
        const radio = activo ? 6.5 : 5;
        pin.setStyle({
          radius: radio,
          weight: activo ? 2 : 1.5,
          color: "#FFFDF7",
          fillColor: especie.color || "#2E6B3D",
          opacity: visible ? 0.95 : 0.15,
          fillOpacity: visible ? 0.82 : 0.12,
        });
        pin.setRadius(radio);
        (el as HTMLElement).style.pointerEvents = visible ? "auto" : "none";
      });
    }

    for (const [espId, marker] of medallones) {
      const especie = especiesPorId.get(espId);
      if (!especie) continue;
      const visible = esVisibleBajoFiltro(especie);
      const activo = espId === activoId;
      const el = marker.getElement();
      if (!el) continue;
      const nodo = el.querySelector<HTMLElement>(".marcador-medallon");
      if (nodo) {
        nodo.classList.toggle("is-dim", !visible);
        nodo.classList.toggle("is-selected", activo);
        nodo.setAttribute("tabindex", visible ? "0" : "-1");
        if (!visible) nodo.setAttribute("aria-disabled", "true");
        else nodo.removeAttribute("aria-disabled");
      }
      marker.setZIndexOffset(activo ? 600 : visible ? 300 : 100);
    }

    if (zona && zonaEspecie) {
      const visible = esVisibleBajoFiltro(zonaEspecie);
      const activa = activoId === zonaEspecie.id;
      zona.setStyle({
        weight: activa ? 2.6 : 1.8,
        color: activa ? "#14181A" : "#C98A00",
        opacity: visible ? 1 : 0.2,
        fillOpacity: visible ? 1 : 0.2,
      });
      if (zonaHalo) {
        zonaHalo.setStyle({
          opacity: visible ? 0.26 : 0.05,
        });
      }
      const el = zona.getElement();
      if (el) {
        (el as HTMLElement).style.pointerEvents = visible ? "auto" : "none";
        el.setAttribute("tabindex", visible ? "0" : "-1");
      }
      const chipEl = zonaChip?.getElement()?.querySelector<HTMLElement>(".marcador-zona");
      if (chipEl) {
        chipEl.classList.toggle("is-dim", !visible);
        chipEl.classList.toggle("is-selected", activa);
        chipEl.setAttribute("tabindex", visible ? "0" : "-1");
        if (!visible) chipEl.setAttribute("aria-disabled", "true");
        else chipEl.removeAttribute("aria-disabled");
      }
    }
  }

  function construirCapasEspecies() {
    for (const especie of opciones.especies) {
      if (especie.mapa.tipo === "zona") {
        const halo = L.polygon(especie.mapa.poligono, {
          color: "#F2B01E",
          weight: 10,
          opacity: 0.26,
          fill: false,
          interactive: false,
        }).addTo(mapa);

        const poly = L.polygon(especie.mapa.poligono, {
          className: "zona-tigrilla",
          color: "#C98A00",
          weight: 1.8,
          dashArray: "7 5",
          fillColor: "#F2B01E",
          fillOpacity: 0.24,
          interactive: true,
        });

        const abrir = (origen?: HTMLElement) => {
          if (!esVisibleBajoFiltro(especie)) return;
          opciones.alAbrir(especie.id, origen);
        };

        poly.on("click", (ev) => {
          L.DomEvent.stopPropagation(ev);
          const el = poly.getElement();
          abrir(el instanceof HTMLElement ? el : undefined);
        });

        poly.on("add", () => {
          inyectarTrama(mapa);
          poly.setStyle({ fillColor: "url(#trama-tigrilla)", fillOpacity: 1 });
          const etiqueta = `${especie.nombreComun}, ${especie.estado}. Zona generalizada, sin punto. Abrir ficha.`;
          hacerAccesible(poly.getElement(), etiqueta, () => {
            const el = poly.getElement();
            abrir(el instanceof HTMLElement ? el : undefined);
          });
        });
        poly.addTo(mapa);

        // Chip flotante con recuadro rayado para la zona generalizada
        const centro = poly.getBounds().getCenter();
        const chipIcon = L.divIcon({
          className: "marcador-zona-icono",
          html: `
            <div class="marcador-zona" role="button" tabindex="0" aria-label="${especie.nombreComun}. En preparación, zona generalizada sin punto exacto. Abrir ficha.">
              <span class="m-chip m-chip--zona">
                <span class="m-muestra" aria-hidden="true"></span>
                <span class="m-chip-texto">
                  <strong class="m-nombre">${especie.nombreComun}</strong>
                  <small class="m-sub">En preparación · zona generalizada</small>
                </span>
              </span>
            </div>
          `,
          iconSize: [0, 0],
          iconAnchor: [0, 0],
        });

        const chip = L.marker([centro.lat - 0.015, centro.lng - 0.01], {
          icon: chipIcon,
          zIndexOffset: 350,
        }).addTo(mapa);

        chip.on("click", (ev) => {
          L.DomEvent.stopPropagation(ev);
          const el = chip.getElement()?.querySelector<HTMLElement>(".marcador-zona") ?? undefined;
          abrir(el);
        });
        chip.on("add", () => {
          const nodo = chip.getElement()?.querySelector<HTMLElement>(".marcador-zona");
          nodo?.addEventListener("keydown", (ev) => {
            if (ev.key === "Enter" || ev.key === " ") {
              ev.preventDefault();
              abrir(nodo);
            }
          });
        });

        marcos.set(especie.id, poly.getBounds());
        zona = poly;
        zonaHalo = halo;
        zonaChip = chip;
        zonaEspecie = especie;
        continue;
      }

      if (especie.sensible) {
        console.warn("No se dibujan puntos de una especie sensible:", especie.id);
        continue;
      }

      const puntos = especie.mapa.puntos;
      if (!puntos.length) continue;

      let indiceDestacado = puntos.findIndex((p) => p.destacado);
      if (indiceDestacado === -1) indiceDestacado = 0;

      const grupoSecundario: L.CircleMarker[] = [];
      const coords: L.LatLngExpression[] = [];

      puntos.forEach((punto, indice) => {
        const ll: L.LatLngExpression = [punto.lat, punto.lng];
        coords.push(ll);

        if (indice === indiceDestacado) {
          const imgSrc = especie.medallon ?? especie.ilustracion;
          const donde = punto.municipio ? ` · ${punto.municipio}` : "";
          const icon = L.divIcon({
            className: "marcador-medallon-icono",
            html: `
              <div class="marcador-medallon" role="button" tabindex="0" aria-label="${especie.nombreComun}${donde}. Zona agrupada (GBIF). Abrir ficha.">
                <span class="m-pulso" aria-hidden="true"></span>
                <span class="m-anillo">
                  <img src="${imgSrc}" alt="" width="48" height="48">
                </span>
                <span class="m-chip">
                  <strong class="m-nombre">${especie.nombreComun}</strong>
                  <small class="m-sub">zona agrupada · GBIF</small>
                </span>
              </div>
            `,
            iconSize: [0, 0],
            iconAnchor: [0, 0],
          });

          const marker = L.marker(ll, {
            icon,
            zIndexOffset: 300,
          }).addTo(mapa);

          const abrir = () => {
            if (!esVisibleBajoFiltro(especie)) return;
            const nodo = marker.getElement()?.querySelector<HTMLElement>(".marcador-medallon") ?? undefined;
            opciones.alAbrir(especie.id, nodo);
          };

          marker.on("click", (ev) => {
            L.DomEvent.stopPropagation(ev);
            abrir();
          });

          marker.on("add", () => {
            const nodo = marker.getElement()?.querySelector<HTMLElement>(".marcador-medallon");
            nodo?.addEventListener("keydown", (ev) => {
              if (ev.key === "Enter" || ev.key === " ") {
                ev.preventDefault();
                abrir();
              }
            });
          });

          medallones.set(especie.id, marker);
          return;
        }

        const pin = L.circleMarker(ll, {
          radius: 5,
          color: "#FFFDF7",
          weight: 1.5,
          fillColor: especie.color || "#2E6B3D",
          fillOpacity: 0.82,
          bubblingMouseEvents: false,
        });
        const donde = punto.municipio ? ` · ${punto.municipio}` : "";
        const texto = `${especie.nombreComun}${donde}. Zona agrupada (GBIF), no un punto exacto.`;
        pin.bindTooltip(texto, { direction: "top", offset: [0, -6], className: "pin-tip" });
        const abrir = () => {
          if (!esVisibleBajoFiltro(especie)) return;
          const el = pin.getElement();
          opciones.alAbrir(especie.id, el instanceof HTMLElement ? el : undefined);
        };
        pin.on("click", (ev) => {
          L.DomEvent.stopPropagation(ev);
          abrir();
        });
        pin.on("add", () => {
          hacerAccesible(pin.getElement(), `${texto} Abrir ficha.`, abrir);
        });
        pin.addTo(mapa);
        grupoSecundario.push(pin);
      });

      pinesSecundarios.set(especie.id, grupoSecundario);
      if (coords.length) marcos.set(especie.id, L.latLngBounds(coords));
    }
  }

  const alFrente = () => {
    for (const grupo of pinesSecundarios.values()) {
      grupo.forEach((pin) => {
        if (pin.getElement()) pin.bringToFront();
      });
    }
  };

  fetch("/mapa/municipios.geojson")
    .then((res) => {
      if (!res.ok) throw new Error(String(res.status));
      return res.json() as Promise<GeoJSON.FeatureCollection>;
    })
    .then((data) => {
      // Sombra suave bajo el valle
      const sombra = L.geoJSON(data, {
        interactive: false,
        style: {
          color: "#D9CDAB",
          weight: 6,
          opacity: 0.45,
          fillColor: "#D9CDAB",
          fillOpacity: 0.4,
        },
      }).addTo(mapa);
      sombra.bringToBack();

      // Polígonos reales de los 10 municipios con paleta botánica de guía de campo
      const capa = L.geoJSON(data, {
        style(feature) {
          const nombre = String(feature?.properties?.nombre ?? "");
          return {
            color: "#FBF7EC",
            weight: 2.5,
            opacity: 1,
            fillColor: COLORES_MUNI[nombre] ?? "#E8E0C6",
            fillOpacity: 1,
          };
        },
        onEachFeature(feature, layer) {
          const nombre = String(feature.properties?.nombre ?? "");
          if (!nombre) return;
          layer.bindTooltip(nombre, {
            sticky: true,
            direction: "top",
            className: "muni-tip",
          });
          const coord = ETIQUETAS_MUNI[nombre] ?? centroDePoligono(feature);
          if (coord) {
            L.marker(coord, {
              interactive: false,
              keyboard: false,
              zIndexOffset: 50,
              icon: L.divIcon({
                className: "muni-etiqueta-icono",
                html: `<span class="muni-nombre">${nombre}</span>`,
                iconSize: [120, 20],
                iconAnchor: [60, 10],
              }),
            }).addTo(mapa);
          }
        },
      }).addTo(mapa);

      // Río Aburrá estilizado sobre el fondo del valle
      L.polyline(RIO_ABURRA, {
        color: "#8DBFCB",
        weight: 2.5,
        opacity: 0.85,
        lineCap: "round",
        lineJoin: "round",
        interactive: false,
      }).addTo(mapa);

      construirCapasEspecies();

      const bounds = capa.getBounds();
      mapa.setMaxBounds(bounds.pad(0.45));
      const abierta = opciones.fichaActual();
      const marco = abierta ? marcos.get(abierta) : undefined;
      if (marco) mapa.fitBounds(marco.pad(0.55), { maxZoom: 12, padding: [36, 36] });
      else mapa.fitBounds(bounds, { padding: [32, 32] });

      if (zonaHalo) zonaHalo.bringToFront();
      if (zona) zona.bringToFront();
      alFrente();
      inyectarTrama(mapa);
      aplicarEstilos();
    })
    .catch(() => {
      L.rectangle(limitesValle, {
        color: "#D9CFB4",
        weight: 1.5,
        fillColor: "#E8E0C6",
        fillOpacity: 0.7,
        interactive: false,
      }).addTo(mapa);
      construirCapasEspecies();
      mapa.fitBounds(limitesValle, { padding: [24, 24] });
      inyectarTrama(mapa);
      aplicarEstilos();
    });

  return {
    enfocar(id: string) {
      const marco = marcos.get(id);
      if (!marco) {
        mapa.fitBounds(limitesValle, { padding: [28, 28], animate: duracion() > 0 });
        return;
      }
      mapa.flyToBounds(marco.pad(0.55), { maxZoom: 12, duration: duracion() });
    },
    marcar(id: string | null) {
      activoId = id;
      aplicarEstilos();
    },
    filtrar(filtro: FiltroMapa) {
      filtroActual = filtro;
      aplicarEstilos();
    },
    alCambiarTamano() {
      mapa.invalidateSize();
    },
  };
}
