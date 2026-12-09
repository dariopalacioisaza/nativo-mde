export type Estado = "creado" | "en preparación";

export type Punto = {
  /** Centro de una celda agrupada. No es la coordenada de un individuo. */
  lat: number;
  lng: number;
  municipio?: string;
  destacado?: boolean;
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

export type AudioEspecie = {
  archivo: string;
  credito: string;
  fuente?: string;
  nota?: string;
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
  medallon?: string;
  reverso?: string;
  reversoAlt?: string;
  /** Color del marcador. No se usa si el mapa es una zona. */
  color: string;
  licenciaNota: string;
  audio?: AudioEspecie;
  /**
   * Si es true, el mapa no dibuja puntos aunque el archivo los traiga.
   * Sirve para especies amenazadas o de ubicación sensible.
   */
  sensible?: boolean;
  mapa: MapaPuntos | MapaZona;
};

export type FichaId = string;
