/* Interacciones del wireframe: menú móvil, ficha de especie, formulario simulado. */
(function () {
  const especies = {
    barranquero: {
      comun: "Barranquero andino",
      cientifico: "Momotus aequatorialis",
      pieza: "Pieza N.º [—]",
      producto: "Postal 10 × 15 cm",
      estado: "Creado",
      estadoClase: "",
      ilustracion: "Postal 10 × 15 cm",
      nota: "Derechos: el nombre y la ilustración de este símbolo son de Nativo MDE; si quieres usarlos, escríbenos. El texto de esta ficha tiene licencia CC BY 4.0: si lo usas, cita a Nativo MDE."
    },
    titiribi: {
      comun: "Titiribí pechirrojo",
      cientifico: "Pyrocephalus rubinus",
      pieza: "Pieza N.º [—]",
      producto: "Postal 10 × 15 cm",
      estado: "Creado",
      estadoClase: "",
      ilustracion: "Postal 10 × 15 cm",
      nota: "Derechos: el nombre y la ilustración de este símbolo son de Nativo MDE; si quieres usarlos, escríbenos. El texto de esta ficha tiene licencia CC BY 4.0: si lo usas, cita a Nativo MDE."
    },
    tigrilla: {
      comun: "Tigrilla lanuda andina",
      cientifico: "Leopardus pardinoides",
      pieza: "Pieza N.º [—]",
      producto: "Postal 10 × 15 cm",
      estado: "En preparación",
      estadoClase: "estado--prep",
      ilustracion: "En preparación",
      nota: "Especie amenazada: en el mapa aparece solo como zona generalizada, nunca con un punto exacto. Cuando la pieza esté lista, su ilustración tendrá los mismos derechos que las demás: protegida, y su ficha con licencia CC BY 4.0 (si la usas, cita a Nativo MDE)."
    },
    proxima: {
      comun: "Próxima especie",
      cientifico: "Aún no activada",
      pieza: "Pieza N.º [—]",
      producto: "Postal 10 × 15 cm (previsto)",
      estado: "Hueco reservado",
      estadoClase: "estado--prep",
      ilustracion: "Aún sin ilustrar",
      nota: "Este es el hueco para la próxima especie. Todavía no está activada: no hay ficha completa ni ubicación."
    }
  };

  const cabecera = document.getElementById("cabecera");
  const btnMenu = document.getElementById("btn-menu");
  const layout = document.getElementById("mapa-layout");
  const ficha = document.getElementById("ficha");
  const btnCerrar = document.getElementById("ficha-cerrar");
  const form = document.getElementById("form-contacto");
  const aviso = document.getElementById("form-aviso");

  function setMenu(abierto) {
    cabecera.classList.toggle("menu-abierto", abierto);
    btnMenu.setAttribute("aria-expanded", abierto ? "true" : "false");
    btnMenu.textContent = abierto ? "Cerrar" : "Menú";
  }

  btnMenu.addEventListener("click", function () {
    setMenu(!cabecera.classList.contains("menu-abierto"));
  });

  document.querySelectorAll("#nav-principal a").forEach(function (a) {
    a.addEventListener("click", function () { setMenu(false); });
  });

  function pintarFicha(id) {
    const data = especies[id];
    if (!data) return;
    document.getElementById("ficha-comun").textContent = data.comun;
    document.getElementById("ficha-cientifico").textContent = data.cientifico;
    document.getElementById("ficha-pieza").textContent = data.pieza;
    document.getElementById("ficha-producto").textContent = data.producto;
    const estado = document.getElementById("ficha-estado");
    estado.textContent = data.estado;
    estado.className = "estado" + (data.estadoClase ? " " + data.estadoClase : "");
    document.getElementById("ficha-ilustracion-cap").textContent = data.ilustracion;
    document.getElementById("ficha-nota").textContent = data.nota;
    ficha.hidden = false;
    layout.classList.add("ficha-abierta");
    layout.dataset.especie = id;
  }

  function cerrarFicha() {
    ficha.hidden = true;
    layout.classList.remove("ficha-abierta");
    delete layout.dataset.especie;
  }

  function abrirDesde(el) {
    const id = el.getAttribute("data-especie");
    if (!id || !especies[id]) return;
    pintarFicha(id);
    ficha.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  document.querySelectorAll("[data-especie]").forEach(function (el) {
    if (el.tagName === "BUTTON" || el.getAttribute("role") === "button") {
      el.addEventListener("click", function (ev) {
        ev.preventDefault();
        abrirDesde(el);
      });
      el.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          abrirDesde(el);
        }
      });
    }
  });

  btnCerrar.addEventListener("click", cerrarFicha);

  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape") cerrarFicha();
  });

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    aviso.classList.add("visible");
  });

  // Permite abrir una ficha desde la URL, p. ej. ?ficha=barranquero (útil para capturas).
  const params = new URLSearchParams(window.location.search);
  const inicial = params.get("ficha");
  if (inicial && especies[inicial]) {
    pintarFicha(inicial);
  }
})();
