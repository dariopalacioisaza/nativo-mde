import "@fontsource-variable/fraunces/full.css";
import "@fontsource-variable/fraunces/full-italic.css";
import "@fontsource-variable/inter";
import "@fontsource/oswald/500.css";
import "@fontsource/oswald/600.css";
import "@fontsource/cormorant-garamond/500-italic.css";
import "@fontsource/cormorant-garamond/600-italic.css";
import "leaflet/dist/leaflet.css";
import "./estilos.css";

import { cargarEspecies, etiquetaEstado, textoPieza } from "./datos";
import { iniciarMapa, type ControlMapa, type FiltroMapa } from "./mapa";
import type { Especie } from "./tipos";

const PROXIMA = {
  id: "proxima",
  nombreComun: "Próxima especie",
  nombreCientifico: "Aún no activada",
  pieza: "Aún sin número",
  producto: "Postal 10 × 15 cm (previsto)",
  estado: "Por activar",
  estadoClase: "estado--proxima",
  descripcion:
    "Este es el hueco para la próxima especie. Todavía no está escogida: no hay ilustración ni lugar en el mapa.",
  nota: "Cuando exista, su símbolo tendrá el mismo trato de derechos que los demás: ilustración protegida, ficha con licencia CC BY 4.0 (si la usas, cita a Nativo MDE).",
};

const especies = cargarEspecies();
const porId = new Map(especies.map((e) => [e.id, e]));

const cabecera = document.getElementById("cabecera")!;
const btnMenu = document.getElementById("btn-menu")!;
const layout = document.getElementById("mapa-layout")!;
const ficha = document.getElementById("ficha")!;
const fichaVacia = document.getElementById("ficha-vacia")!;
const fichaCuerpo = document.getElementById("ficha-cuerpo")!;
const fichaScroll = document.getElementById("ficha-scroll")!;
const fichaAsa = document.getElementById("ficha-asa")!;
const fichaTop = document.querySelector<HTMLElement>(".ficha-top")!;
const scrim = document.getElementById("sheet-scrim")!;
const btnCerrar = document.getElementById("ficha-cerrar")!;
const img = document.getElementById("ficha-img") as HTMLImageElement;
const vacio = document.getElementById("ficha-vacio")!;
const cap = document.getElementById("ficha-cap")!;
const btnLado = document.getElementById("ficha-lado") as HTMLButtonElement;
const titulo = document.getElementById("ficha-comun")!;
const audioBloque = document.getElementById("ficha-audio-bloque")!;
const audioEl = document.getElementById("ficha-audio") as HTMLAudioElement;
const audioCredito = document.getElementById("ficha-audio-credito")!;
const audioFuente = document.getElementById("ficha-audio-fuente") as HTMLAnchorElement;
const audioNota = document.getElementById("ficha-audio-nota")!;
const btnCta = document.getElementById("ficha-cta")!;
const huecoBtn = document.querySelector<HTMLButtonElement>(".hueco");

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
const sheetMQ = window.matchMedia("(max-width: 1023px)");

let mapa: ControlMapa | null = null;
let abierta: string | null = null;
let mostrandoReverso = false;
let opener: HTMLElement | null = null;
let filtroMapaActual: FiltroMapa = "todas";

function estadoClave(estado: Especie["estado"]): "creado" | "preparacion" {
  return estado === "creado" ? "creado" : "preparacion";
}

/* ── Estadísticas hero ──────────────────────────────────────── */
const statEspecies = document.getElementById("stat-especies");
const statCreadas = document.getElementById("stat-creadas");
if (statEspecies) statEspecies.textContent = String(especies.length);
if (statCreadas) statCreadas.textContent = String(especies.filter((e) => e.estado === "creado").length);

/* ── Navegación fija y espía de secciones ───────────────────── */
function onScroll() {
  cabecera.classList.toggle("is-scrolled", window.scrollY > 8);
}
onScroll();
window.addEventListener("scroll", onScroll, { passive: true });

function setMenu(abierto: boolean) {
  cabecera.classList.toggle("menu-abierto", abierto);
  btnMenu.setAttribute("aria-expanded", abierto ? "true" : "false");
  const label = btnMenu.querySelector("span");
  if (label) label.textContent = abierto ? "Cerrar" : "Menú";
  const iconUse = btnMenu.querySelector("use");
  if (iconUse) iconUse.setAttribute("href", abierto ? "#i-close" : "#i-menu");
}

btnMenu.addEventListener("click", () => {
  setMenu(!cabecera.classList.contains("menu-abierto"));
});

document.querySelectorAll<HTMLAnchorElement>("#nav-principal a").forEach((a) => {
  a.addEventListener("click", () => setMenu(false));
});

document.addEventListener("click", (ev) => {
  if (cabecera.classList.contains("menu-abierto") && !cabecera.contains(ev.target as Node)) {
    setMenu(false);
  }
});

if ("IntersectionObserver" in window) {
  const navLinks = new Map<string, HTMLAnchorElement>();
  document.querySelectorAll<HTMLAnchorElement>("#nav-principal a").forEach((a) => {
    const href = a.getAttribute("href");
    if (href?.startsWith("#")) navLinks.set(href.slice(1), a);
  });
  const spy = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        navLinks.forEach((link) => link.removeAttribute("aria-current"));
        const activo = navLinks.get(entry.target.id);
        if (activo) activo.setAttribute("aria-current", "true");
      });
    },
    { rootMargin: "-40% 0px -54% 0px" },
  );
  document.querySelectorAll("main > section").forEach((sec) => spy.observe(sec));
}

/* ── URL y ficha ────────────────────────────────────────────── */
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

function detenerAudio() {
  if (!audioEl.paused) audioEl.pause();
  audioEl.currentTime = 0;
}

function pintarAudio(especie: Especie | null) {
  detenerAudio();
  if (!especie?.audio) {
    audioEl.removeAttribute("src");
    audioEl.load();
    audioCredito.textContent = "";
    audioFuente.removeAttribute("href");
    audioFuente.hidden = true;
    audioNota.textContent = "";
    audioNota.hidden = true;
    audioBloque.hidden = true;
    return;
  }

  audioEl.src = especie.audio.archivo;
  audioEl.load();
  audioCredito.textContent = especie.audio.credito;
  if (especie.audio.fuente) {
    audioFuente.href = especie.audio.fuente;
    audioFuente.hidden = false;
  } else {
    audioFuente.removeAttribute("href");
    audioFuente.hidden = true;
  }
  if (especie.audio.nota) {
    audioNota.textContent = especie.audio.nota;
    audioNota.hidden = false;
  } else {
    audioNota.textContent = "";
    audioNota.hidden = true;
  }
  audioBloque.hidden = false;
}

function pintarFicha(id: string) {
  const estado = document.getElementById("ficha-estado")!;
  const aviso = document.getElementById("ficha-aviso")!;
  const avisoTexto = aviso.querySelector("span")!;

  if (id === "proxima") {
    titulo.textContent = PROXIMA.nombreComun;
    document.getElementById("ficha-cientifico")!.textContent = PROXIMA.nombreCientifico;
    document.getElementById("ficha-pieza")!.textContent = PROXIMA.pieza;
    document.getElementById("ficha-producto")!.textContent = PROXIMA.producto;
    estado.textContent = PROXIMA.estado;
    estado.className = `estado ${PROXIMA.estadoClase}`;
    document.getElementById("ficha-desc")!.textContent = PROXIMA.descripcion;
    aviso.hidden = true;
    avisoTexto.textContent = "";
    pintarAudio(null);
    document.getElementById("ficha-nota")!.textContent = PROXIMA.nota;
    img.hidden = true;
    img.removeAttribute("src");
    vacio.hidden = false;
    cap.textContent = "Aún sin ilustrar";
    btnLado.hidden = true;
    btnCta.hidden = false;
    fichaScroll.scrollTop = 0;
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
  avisoTexto.textContent = especie.mapa.aviso;
  aviso.hidden = !especie.mapa.aviso;
  pintarAudio(especie);
  document.getElementById("ficha-nota")!.textContent = especie.licenciaNota;
  btnCta.hidden = true;
  mostrandoReverso = false;
  pintarLado(especie);
  fichaScroll.scrollTop = 0;
}

function marcarActivos(id: string | null) {
  document.querySelectorAll<HTMLElement>("[data-ficha]").forEach((el) => {
    const activo = el.dataset.ficha === id;
    if (el.classList.contains("tarjeta")) {
      if (activo) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    }
    if (el.classList.contains("rapida") || el.classList.contains("hueco")) {
      el.classList.toggle("is-selected", activo);
    }
  });
}

function abrir(
  id: string,
  opts: { volar?: boolean; scroll?: boolean; enfocar?: boolean; origen?: HTMLElement } = {},
) {
  if (id !== "proxima" && !porId.has(id)) return;
  if (opts.origen) opener = opts.origen;
  pintarFicha(id);

  fichaVacia.hidden = true;
  fichaCuerpo.hidden = false;
  fichaCuerpo.style.animation = "none";
  void fichaCuerpo.offsetWidth;
  fichaCuerpo.style.animation = "";

  layout.classList.add("ficha-abierta");
  layout.dataset.especie = id;
  abierta = id;
  escribirUrl(id);
  marcarActivos(id);

  const esMovil = sheetMQ.matches;
  if (esMovil) {
    ficha.classList.add("is-open");
    ficha.style.removeProperty("--drag");
    ficha.setAttribute("role", "dialog");
    ficha.setAttribute("aria-modal", "true");
    scrim.hidden = false;
    void scrim.offsetWidth;
    scrim.classList.add("is-on");
    document.documentElement.style.overflow = "hidden";
  } else if (opts.scroll) {
    document.getElementById("mapa")?.scrollIntoView({
      behavior: reduceMotion.matches ? "auto" : "smooth",
      block: "start",
    });
  }

  window.requestAnimationFrame(() => {
    mapa?.alCambiarTamano();
    if (opts.volar && id !== "proxima") mapa?.enfocar(id);
    mapa?.marcar(id === "proxima" ? null : id);
  });

  if (opts.enfocar) {
    window.setTimeout(() => titulo.focus({ preventScroll: true }), esMovil ? 60 : 0);
  }
}

function cerrar(devolverFoco = true) {
  if (!abierta) return;
  detenerAudio();
  abierta = null;
  delete layout.dataset.especie;
  layout.classList.remove("ficha-abierta");
  ficha.classList.remove("is-open");
  ficha.removeAttribute("role");
  ficha.removeAttribute("aria-modal");
  scrim.classList.remove("is-on");
  document.documentElement.style.removeProperty("overflow");

  escribirUrl(null);
  marcarActivos(null);
  mapa?.marcar(null);

  window.setTimeout(() => {
    if (!abierta) scrim.hidden = true;
  }, 360);

  if (!sheetMQ.matches) {
    fichaCuerpo.hidden = true;
    fichaVacia.hidden = false;
  } else {
    window.setTimeout(() => {
      if (!abierta) fichaCuerpo.hidden = true;
    }, 430);
  }

  window.setTimeout(() => mapa?.alCambiarTamano(), 60);

  if (devolverFoco && opener) {
    try {
      opener.focus({ preventScroll: false });
    } catch {
      // ignore if detached
    }
  }
}

btnCerrar.addEventListener("click", () => cerrar(true));
scrim.addEventListener("click", () => cerrar(true));
btnCta.addEventListener("click", () => {
  if (sheetMQ.matches) cerrar(false);
});

document.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape") {
    if (cabecera.classList.contains("menu-abierto")) {
      setMenu(false);
      btnMenu.focus();
      return;
    }
    if (abierta) {
      cerrar(true);
      return;
    }
  }

  if (ev.key === "Tab" && abierta && sheetMQ.matches) {
    const focables = Array.from(
      ficha.querySelectorAll<HTMLElement>(
        'button, a[href], audio[controls], [tabindex="0"], #ficha-comun[tabindex="-1"]',
      ),
    ).filter((x) => !x.hidden && x.offsetParent !== null);
    if (!focables.length) return;
    const primero = focables[0];
    const ultimo = focables[focables.length - 1];
    if (ev.shiftKey && (document.activeElement === primero || document.activeElement === titulo)) {
      ev.preventDefault();
      ultimo.focus();
    } else if (!ev.shiftKey && document.activeElement === ultimo) {
      ev.preventDefault();
      primero.focus();
    }
  }
});

sheetMQ.addEventListener("change", () => {
  document.documentElement.style.removeProperty("overflow");
  scrim.classList.remove("is-on");
  scrim.hidden = true;
  ficha.classList.remove("is-open");
  ficha.removeAttribute("role");
  ficha.removeAttribute("aria-modal");
  if (abierta) {
    fichaVacia.hidden = true;
    fichaCuerpo.hidden = false;
    if (sheetMQ.matches) {
      ficha.classList.add("is-open");
      ficha.setAttribute("role", "dialog");
      ficha.setAttribute("aria-modal", "true");
      scrim.hidden = false;
      scrim.classList.add("is-on");
      document.documentElement.style.overflow = "hidden";
    }
  } else {
    fichaCuerpo.hidden = true;
    fichaVacia.hidden = false;
  }
  window.setTimeout(() => mapa?.alCambiarTamano(), 60);
});

/* Arrastre de la hoja inferior en móvil */
(() => {
  let y0: number | null = null;
  let t0 = 0;
  let dy = 0;

  function onDown(ev: PointerEvent) {
    if (!sheetMQ.matches || !abierta) return;
    if ((ev.target as HTMLElement)?.closest("button")) return;
    y0 = ev.clientY;
    t0 = ev.timeStamp;
    dy = 0;
    ficha.classList.add("is-drag");
    (ev.currentTarget as HTMLElement).setPointerCapture(ev.pointerId);
  }

  function onMove(ev: PointerEvent) {
    if (y0 === null) return;
    dy = Math.max(0, ev.clientY - y0);
    ficha.style.setProperty("--drag", `${dy}px`);
  }

  function onUp(ev: PointerEvent) {
    if (y0 === null) return;
    const v = dy / Math.max(1, ev.timeStamp - t0);
    ficha.classList.remove("is-drag");
    y0 = null;
    if (dy > 110 || v > 0.7) cerrar(true);
    else ficha.style.setProperty("--drag", "0px");
  }

  [fichaAsa, fichaTop].forEach((handle) => {
    handle.addEventListener("pointerdown", onDown);
    handle.addEventListener("pointermove", onMove);
    handle.addEventListener("pointerup", onUp);
    handle.addEventListener("pointercancel", onUp);
  });
})();

btnLado.addEventListener("click", () => {
  if (!abierta || abierta === "proxima") return;
  const especie = porId.get(abierta);
  if (!especie) return;
  mostrandoReverso = !mostrandoReverso;
  pintarLado(especie);
});

/* ── Galería dinámica ───────────────────────────────────────── */
function pintarGaleria() {
  const grid = document.getElementById("galeria-grid");
  const huecoItem = grid?.querySelector('li[data-estado="proxima"]');
  if (!grid || !huecoItem) return;

  for (const especie of especies) {
    const li = document.createElement("li");
    li.className = "gcard";
    li.dataset.estado = estadoClave(especie.estado);

    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = especie.estado === "en preparación" ? "tarjeta tarjeta--prep" : "tarjeta";
    btn.dataset.ficha = especie.id;

    const badgeClase = especie.estado === "en preparación" ? "estado estado--prep" : "estado";
    const meta = [textoPieza(especie.pieza), especie.producto];
    if (especie.detalle) meta.push(especie.detalle);
    if (especie.audio) meta.push("Incluye grabación de canto");
    if (especie.sensible) meta.push("Especie amenazada · zona generalizada");

    btn.innerHTML = `
      <span class="gcard__plate">
        <span class="${badgeClase}">${etiquetaEstado(especie.estado)}</span>
        <img src="${especie.ilustracion}" alt="" width="400" height="600" loading="lazy">
      </span>
      <span class="gcard__body">
        <span class="gcard__nombre"></span>
        <span class="nombre-cientifico"></span>
        <span class="tarjeta-meta"></span>
        <span class="gcard__ver">Ver ficha <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></span>
      </span>
    `;
    btn.querySelector("img")!.alt = especie.ilustracionAlt;
    btn.querySelector(".gcard__nombre")!.textContent = especie.nombreComun;
    btn.querySelector(".nombre-cientifico")!.textContent = especie.nombreCientifico;

    const caja = btn.querySelector(".tarjeta-meta")!;
    for (const linea of meta) {
      const span = document.createElement("span");
      span.textContent = linea;
      caja.append(span);
    }

    btn.addEventListener("click", () =>
      abrir(especie.id, { volar: true, scroll: true, enfocar: true, origen: btn }),
    );
    li.append(btn);
    grid.insertBefore(li, huecoItem);
  }
}

/* ── Accesos rápidos del mapa ───────────────────────────────── */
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
    btn.dataset.estado = estadoClave(especie.estado);
    btn.innerHTML = `<span class="sim" aria-hidden="true"></span><span></span>`;
    const sim = btn.querySelector(".sim") as HTMLElement;
    if (especie.mapa.tipo === "zona") {
      sim.classList.add("sim--zona");
    } else {
      sim.style.background = especie.color;
      sim.style.borderColor = "#14181A";
    }
    btn.querySelector("span:last-child")!.textContent = especie.nombreComun;
    btn.addEventListener("click", () =>
      abrir(especie.id, { volar: true, scroll: false, enfocar: true, origen: btn }),
    );
    caja.append(btn);
  }

  const prox = document.createElement("button");
  prox.type = "button";
  prox.className = "rapida";
  prox.dataset.ficha = "proxima";
  prox.dataset.estado = "proxima";
  prox.innerHTML = `<span class="sim sim--prox" aria-hidden="true"></span><span>Próxima especie</span>`;
  prox.addEventListener("click", () =>
    abrir("proxima", { scroll: false, enfocar: true, origen: prox }),
  );
  caja.append(prox);
}

/* ── Filtros de mapa y galería ──────────────────────────────── */
function enlazarFiltros(grupoSelector: string, alCambiar: (filtro: FiltroMapa) => void) {
  const grupo = document.querySelector(grupoSelector);
  if (!grupo) return;
  const botones = Array.from(grupo.querySelectorAll<HTMLButtonElement>("button[data-f]"));
  botones.forEach((btn) => {
    btn.addEventListener("click", () => {
      botones.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      const f = (btn.dataset.f as FiltroMapa) || "todas";
      alCambiar(f);
    });
  });
}

function aplicarFiltroMapa(filtro: FiltroMapa) {
  filtroMapaActual = filtro;
  mapa?.filtrar(filtro);

  const proxVisible = filtro === "todas" || filtro === "proxima";
  if (huecoBtn) {
    huecoBtn.classList.toggle("is-dim", !proxVisible);
    huecoBtn.setAttribute("tabindex", proxVisible ? "0" : "-1");
    if (!proxVisible) huecoBtn.setAttribute("aria-disabled", "true");
    else huecoBtn.removeAttribute("aria-disabled");
  }

  document.querySelectorAll<HTMLButtonElement>("#fichas-rapidas .rapida").forEach((btn) => {
    const est = btn.dataset.estado;
    const on = filtro === "todas" || est === filtro;
    btn.classList.toggle("is-dim", !on);
  });

  const cuenta = document.getElementById("mapa-cuenta");
  if (!cuenta) return;
  if (filtro === "todas") {
    cuenta.textContent = `Mostrando ${especies.length} especies y 1 espacio reservado`;
  } else if (filtro === "proxima") {
    cuenta.textContent = "Mostrando el espacio de la próxima especie";
  } else {
    const n = especies.filter((e) => estadoClave(e.estado) === filtro).length;
    const label = filtro === "creado" ? (n === 1 ? "creada" : "creadas") : "en preparación";
    cuenta.textContent = `Mostrando ${n} ${n === 1 ? "especie" : "especies"} ${label}`;
  }
}

document.querySelectorAll<HTMLElement>("[data-ficha='proxima']").forEach((el) => {
  el.addEventListener("click", () => {
    if (el.classList.contains("is-dim")) return;
    abrir("proxima", { scroll: el.classList.contains("tarjeta"), enfocar: true, origen: el });
  });
});

pintarGaleria();
pintarRapidas();

enlazarFiltros('[data-filtros="mapa"]', aplicarFiltroMapa);
enlazarFiltros('[data-filtros="galeria"]', (filtro) => {
  let visibles = 0;
  document.querySelectorAll<HTMLLIElement>("#galeria-grid .gcard").forEach((li) => {
    const on = filtro === "todas" || li.dataset.estado === filtro;
    li.hidden = !on;
    if (on) visibles++;
  });
  const cuenta = document.getElementById("galeria-cuenta");
  if (cuenta) {
    cuenta.textContent = `Mostrando ${visibles} ${visibles === 1 ? "pieza" : "piezas"}`;
  }
});

mapa = iniciarMapa({
  especies,
  alAbrir: (id, origen) => abrir(id, { volar: false, scroll: false, enfocar: true, origen }),
  fichaActual: () => abierta,
});
aplicarFiltroMapa(filtroMapaActual);

window.addEventListener("resize", () => mapa?.alCambiarTamano());

const inicial = leerFicha();
if (inicial) {
  window.setTimeout(() => abrir(inicial, { volar: true, scroll: true, enfocar: false }), 400);
}
