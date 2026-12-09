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
