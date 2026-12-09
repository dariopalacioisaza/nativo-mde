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
