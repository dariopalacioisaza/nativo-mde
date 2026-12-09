/* Nativo MDE · landing. Interacciones: navegación, mapa, ficha, galería, formulario (simulado). */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;
  root.classList.add("js");
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var sheetMQ = window.matchMedia("(max-width: 1023px)");
  var DATOS = JSON.parse($("#datos-especies").textContent);

  /* ── navegación ─────────────────────────────────────────── */
  var nav = $("#nav"), btnMenu = $("#nav-menu");
  function onScroll() { nav.classList.toggle("is-scrolled", window.scrollY > 8); }
  onScroll(); window.addEventListener("scroll", onScroll, { passive: true });
  function setMenu(open) {
    nav.classList.toggle("menu-open", open);
    btnMenu.setAttribute("aria-expanded", String(open));
    btnMenu.lastElementChild.textContent = open ? "Cerrar" : "Menú";
    btnMenu.firstElementChild.firstElementChild.setAttribute("href", open ? "#i-close" : "#i-menu");
  }
  btnMenu.addEventListener("click", function () { setMenu(!nav.classList.contains("menu-open")); });
  $$("#nav-links a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  doc.addEventListener("click", function (e) { if (nav.classList.contains("menu-open") && !nav.contains(e.target)) setMenu(false); });

  var links = {};
  $$("#nav-links a").forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
  if ("IntersectionObserver" in window) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        Object.keys(links).forEach(function (id) { links[id].removeAttribute("aria-current"); });
        if (links[en.target.id]) links[en.target.id].setAttribute("aria-current", "true");
      });
    }, { rootMargin: "-42% 0px -52% 0px" });
    $$("main > section").forEach(function (s) { spy.observe(s); });
  }

  /* ── revelado suave ─────────────────────────────────────── */
  if ("IntersectionObserver" in window && !reduce.matches) {
    var targets = $$(".sec-head, .paso, .pilar, .mapa-card, .gcard, .puede, .form, .cc0__sello, .hero__copy > *");
    var rv = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("is-in"); rv.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    targets.forEach(function (t, i) {
      t.classList.add("rv");
      t.style.setProperty("--d", ((i % 4) * 0.07).toFixed(2) + "s");
      rv.observe(t);
    });
  }

  /* ── filtros ────────────────────────────────────────────── */
  function bindFiltros(grupo, onChange) {
    var btns = $$("button", grupo);
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        btns.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
        onChange(b.getAttribute("data-f"));
      });
    });
  }
  var NOMBRES_F = { creado: "creadas", preparacion: "en preparación", proxima: "próxima" };
  function aplicarMapa(f) {
    var vistos = {};
    $$(".marcador[data-estado], .slot-prox").forEach(function (el) {
      var on = f === "todas" || el.getAttribute("data-estado") === f;
      el.classList.toggle("is-dim", !on);
      el.setAttribute("tabindex", on ? "0" : "-1");
      if (!on) el.setAttribute("aria-disabled", "true"); else el.removeAttribute("aria-disabled");
      if (on) vistos[el.getAttribute("data-especie")] = 1;
    });
    var n = Object.keys(vistos).length, c = $("#mapa-cuenta");
    c.textContent = f === "todas" ? "Mostrando 3 especies y 1 espacio reservado"
      : f === "proxima" ? "Mostrando el espacio de la próxima especie"
      : "Mostrando " + n + (n === 1 ? " especie " : " especies ") + NOMBRES_F[f];
  }
  bindFiltros($('[data-filtros="mapa"]'), aplicarMapa);
  bindFiltros($('[data-filtros="galeria"]'), function (f) {
    var vis = 0;
    $$("#galeria-lista .gcard").forEach(function (li) {
      var on = f === "todas" || li.getAttribute("data-estado") === f;
      li.hidden = !on; if (on) vis++;
    });
    $("#galeria-cuenta").textContent = "Mostrando " + vis + (vis === 1 ? " pieza" : " piezas");
  });

  /* ── ficha ──────────────────────────────────────────────── */
  var ficha = $("#ficha"), cuerpo = $("#ficha-cuerpo"), vacia = $("#ficha-vacia"), scrim = $("#sheet-scrim");
  var abierta = null, opener = null;
  var el = function (id) { return $("#" + id); };

  function pintar(key) {
    var d = DATOS[key]; if (!d) return false;
    el("ficha-nombre").textContent = d.nombre;
    el("ficha-cientifico").textContent = d.cientifico;
    var est = el("ficha-estado"); est.textContent = d.estado_txt; est.className = "estado estado--" + d.estado;
    el("ficha-pieza").textContent = d.pieza; el("ficha-producto").textContent = d.producto;
    el("ficha-ubicacion").textContent = d.ubicacion;
    el("ficha-nota").textContent = d.nota;
    var fig = el("ficha-img"); fig.textContent = "";
    if (d.img) { var im = new Image(); im.src = d.img; im.alt = d.alt; im.width = 900; im.height = 1350; fig.appendChild(im); }
    else {
      var ph = doc.createElement("div"); ph.className = "ficha-ph" + (d.estado === "proxima" ? " ficha-ph--prox" : "");
      ph.setAttribute("role", "img"); ph.setAttribute("aria-label", d.alt);
      ph.textContent = d.estado === "proxima" ? "Espacio reservado" : "Ilustración en preparación"; fig.appendChild(ph);
    }
    var av = el("ficha-aviso"); av.hidden = !d.aviso; if (d.aviso) av.lastElementChild.textContent = d.aviso;
    var ul = el("ficha-datos"); ul.textContent = "";
    (d.datos || []).forEach(function (t) { var li = doc.createElement("li"); li.textContent = t; ul.appendChild(li); });
    el("ficha-datos-t").hidden = ul.hidden = !(d.datos && d.datos.length);
    el("ficha-cta").hidden = d.estado !== "proxima";
    el("ficha-scroll").scrollTop = 0;
    return true;
  }
  function marcarSeleccion(key) {
    $$("[data-especie]").forEach(function (n) {
      if (n.classList.contains("marcador") || n.classList.contains("slot-prox")) n.classList.toggle("is-selected", n.getAttribute("data-especie") === key);
    });
  }
  function abrir(key, from, opts) {
    opts = opts || {};
    if (!pintar(key)) return;
    abierta = key; if (from) opener = from;
    vacia.hidden = true; cuerpo.hidden = false;
    // reinicia la animación al cambiar de especie
    cuerpo.style.animation = "none"; void cuerpo.offsetWidth; cuerpo.style.animation = "";
    marcarSeleccion(key);
    var modal = sheetMQ.matches;
    if (modal) {
      ficha.classList.add("is-open"); ficha.style.removeProperty("--drag");
      ficha.setAttribute("role", "dialog"); ficha.setAttribute("aria-modal", "true");
      scrim.hidden = false; void scrim.offsetWidth; scrim.classList.add("is-on");
      root.style.overflow = "hidden";
    } else if (opts.scroll !== false && from && !$("#mapa").contains(from)) {
      $("#mapa-grid").scrollIntoView({ behavior: reduce.matches ? "auto" : "smooth", block: "start" });
    }
    if (!opts.silencioso) setTimeout(function () { el("ficha-nombre").focus({ preventScroll: true }); }, modal ? 60 : 0);
  }
  function cerrar(devolverFoco) {
    if (!abierta) return;
    abierta = null; marcarSeleccion(null);
    ficha.classList.remove("is-open"); ficha.removeAttribute("role"); ficha.removeAttribute("aria-modal");
    scrim.classList.remove("is-on"); root.style.removeProperty("overflow");
    setTimeout(function () { if (!abierta) scrim.hidden = true; }, 360);
    if (!sheetMQ.matches) { cuerpo.hidden = true; vacia.hidden = false; }
    else setTimeout(function () { if (!abierta) cuerpo.hidden = true; }, 450);
    if (devolverFoco !== false && opener) { try { opener.focus({ preventScroll: false }); } catch (e) {} }
  }
  $$("[data-especie]").forEach(function (n) {
    if (!(n.classList.contains("marcador") || n.classList.contains("slot-prox") || n.classList.contains("gcard__btn"))) return;
    n.addEventListener("click", function () { if (n.classList.contains("is-dim")) return; abrir(n.getAttribute("data-especie"), n); });
    if (n.getAttribute("role") === "button") n.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); n.click(); }
    });
  });
  el("ficha-cerrar").addEventListener("click", function () { cerrar(); });
  scrim.addEventListener("click", function () { cerrar(); });
  doc.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if (nav.classList.contains("menu-open")) { setMenu(false); btnMenu.focus(); return; }
      if (abierta) cerrar();
    }
    if (e.key === "Tab" && abierta && sheetMQ.matches) { // trampa de foco en la hoja
      var f = $$('button, a[href], [tabindex="0"], [tabindex="-1"]#ficha-nombre', ficha).filter(function (x) { return !x.hidden && x.offsetParent !== null; });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && (doc.activeElement === first || doc.activeElement === el("ficha-nombre"))) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && doc.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  sheetMQ.addEventListener("change", function () {
    // al cambiar de layout, deja la ficha en un estado coherente
    root.style.removeProperty("overflow"); scrim.classList.remove("is-on"); scrim.hidden = true;
    ficha.classList.remove("is-open"); ficha.removeAttribute("role"); ficha.removeAttribute("aria-modal");
    if (abierta) { if (sheetMQ.matches) { ficha.classList.add("is-open"); scrim.hidden = false; scrim.classList.add("is-on"); root.style.overflow = "hidden"; } }
  });
  $("#ficha-cta").addEventListener("click", function () { if (sheetMQ.matches) cerrar(false); });

  /* arrastre de la hoja (móvil) */
  (function () {
    var y0 = null, t0 = 0, dy = 0;
    function down(e) { if (!sheetMQ.matches || !abierta) return; y0 = e.clientY; t0 = e.timeStamp; dy = 0; ficha.classList.add("is-drag"); e.currentTarget.setPointerCapture(e.pointerId); }
    function move(e) { if (y0 === null) return; dy = Math.max(0, e.clientY - y0); ficha.style.setProperty("--drag", dy + "px"); }
    function up(e) {
      if (y0 === null) return;
      var v = dy / Math.max(1, e.timeStamp - t0);
      ficha.classList.remove("is-drag"); y0 = null;
      if (dy > 110 || v > 0.7) cerrar(); else ficha.style.setProperty("--drag", "0px");
    }
    [$("#sheet-asa"), $(".ficha__cab")].forEach(function (h) {
      h.addEventListener("pointerdown", down); h.addEventListener("pointermove", move);
      h.addEventListener("pointerup", up); h.addEventListener("pointercancel", up);
    });
  })();

  /* ── formulario (simulado: no envía nada) ───────────────── */
  var form = $("#form"), ok = $("#form-ok");
  var reglas = {
    nombre: function (v) { return v.trim().length >= 2 ? "" : "Escribe tu nombre (mínimo 2 letras)."; },
    correo: function (v) {
      v = v.trim(); if (!v) return "Escribe tu correo.";
      return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? "" : "Revisa el correo: parece incompleto (por ejemplo, nombre@dominio.com).";
    },
    mensaje: function (v) { return v.trim().length >= 10 ? "" : "Cuéntanos un poco más: escribe al menos 10 caracteres."; }
  };
  function validar(campo, forzar) {
    var wrap = $('[data-campo="' + campo + '"]'), inp = $("input, textarea", wrap);
    if (!forzar && !wrap.dataset.tocado) return true;
    var msg = reglas[campo](inp.value);
    wrap.classList.toggle("is-error", !!msg); wrap.classList.toggle("is-ok", !msg && inp.value.trim() !== "");
    $(".campo__error", wrap).textContent = msg;
    inp.setAttribute("aria-invalid", msg ? "true" : "false");
    return !msg;
  }
  Object.keys(reglas).forEach(function (c) {
    var wrap = $('[data-campo="' + c + '"]'), inp = $("input, textarea", wrap);
    inp.addEventListener("blur", function () { wrap.dataset.tocado = "1"; validar(c); });
    inp.addEventListener("input", function () { if (wrap.dataset.tocado) validar(c); });
  });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var primero = null;
    Object.keys(reglas).forEach(function (c) {
      var wrap = $('[data-campo="' + c + '"]'); wrap.dataset.tocado = "1";
      if (!validar(c, true) && !primero) primero = $("input, textarea", wrap);
    });
    if (primero) { primero.focus(); return; }
    ok.hidden = false; ok.focus(); // simulado: no se envía ni se guarda nada
  });
  $("#form-reiniciar").addEventListener("click", function () {
    form.reset(); ok.hidden = true;
    $$(".campo").forEach(function (w) { w.classList.remove("is-error", "is-ok"); delete w.dataset.tocado; $(".campo__error", w).textContent = ""; });
    $("#f-nombre").focus();
  });

  /* ── estado inicial por URL: ?ficha=barranquero (útil para capturas) ── */
  var p = new URLSearchParams(location.search).get("ficha");
  if (p && DATOS[p]) abrir(p, null, { silencioso: true, scroll: false });
})();
