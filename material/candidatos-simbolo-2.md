# Nativo MDE — Candidatos a segundo símbolo (ficha comparativa)

**Consulta:** miércoles 2 de diciembre de 2026, hora de Bogotá (UTC−5). Investigador: Nativo MDE, para Darío Palacio.
**Alcance:** animales **nativos** que se ven en Medellín o en el valle de Aburrá. No se propone ninguna especie introducida, escapada ni de presencia dudosa.
**Convenciones:** los hechos llevan fuente. **(Inferencia)** = deducción mía sin fuente directa. **(Criterio mío)** = juicio de diseño o de comunicación. **«no encontrado»** = lo busqué y no apareció.
**Datos crudos:** `/workspace/nativo-mde/work2/` (`inat.json`, `gbif.json`, `titi_obs.json`, `amva_simpl.wkt`).

---

## 0. Recomendación

**Guacharaca colombiana (*Ortalis columbiana*).** Va primero por esto:

1. Es **endémica de Colombia** (CCRO, julio 2026: «Residente Endémica»). Hace el trío "endémica + vecina de barrio + se oye antes de verse".
2. Es muy visible: **1.199 observaciones de grado investigación (RG) en iNaturalist dentro del AMVA**, de **530 observadores**. Tiene 584 en Medellín y 266 en Envigado. En eBird/GBIF hay más de 7.700 registros en el polígono.
3. El AMVA y el Instituto Humboldt la incluyeron entre las 14 especies del proyecto de telemetría de fauna urbana (2022), junto con el tití gris, la ardilla y la zarigüeya.
4. Está en Preocupación Menor (UICN) y no aparece en la Resolución 0126 de 2024. **(Criterio mío)** No exige un mensaje de alarma ni tiene el riesgo de tráfico como mascota que sí tiene el tití.
5. **(Criterio mío)** Contrasta con el barranquero: tonos tierra, gris y rufo con escamas blancas y una mancha roja en la garganta, frente al verde y turquesa del barranquero. Los sexos son iguales, así que basta una lámina. Hace serie con él: dos aves ruidosas de borde de bosque.

**Debilidad:** su plumaje es sobrio. Tiene menos "golpe de color" que el titiribí o el barranquero. La lámina depende de dibujar bien el escamado del pecho, el rojo de la garganta y la banda rufa de la cola.

**Alternativas (Criterio mío):**
- **Ardilla de cola roja:** la más observada por número de personas (679 observadores) y el mejor contraste de color con el barranquero. No es endémica, y como mamífero rompe la serie de aves.
- **Tití gris:** la mejor historia de conservación. Está Vulnerable, es endémica de Colombia y su localidad tipo es Medellín. Es la menos visible en la ciudad y exige cuidado con la ubicación de los datos.

---

## 1. Método y límites de los datos

- **iNaturalist:** lugar **AMVA, place_id 144768** (nombre exacto: «Área Metropolitana del Valle de Aburrá»). Solo observaciones de **grado investigación**. API `api.inaturalist.org/v1`, consulta del 2 dic 2026.
  - El polígono incluye los 10 municipios, también los rurales y de bosque (Barbosa, Girardota, Copacabana), no solo la ciudad.
  - Las cifras por municipio y por sitio son recuentos con lugares de iNat. Un sitio puede anidarse dentro de otro y los lugares no cubren todo.
  - **Sesgo de esfuerzo:** hay un pico en abril en todos los taxones. **(Inferencia)** coincide con el City Nature Challenge. Las cifras miden dónde y cuándo se observa, no abundancia real.
- **GBIF:** conté ocurrencias dentro del mismo polígono (simplificado a 136 vértices). Cada registro es una ocurrencia, **no un individuo**. Las cámaras trampa (`MACHINE_OBSERVATION`) inflan mucho a los mamíferos. Los datos de **eBird llegan vía GBIF** (dataset EOD – eBird Observation Dataset).
- **eBird directo:** la API pide clave y las páginas de hotspot bloquean la consulta automática. Por eso uso eBird solo a través de GBIF. Los códigos de hotspot salen con coordenadas. **Solo puedo nombrar con seguridad** L2078942 (El Volador) y L8084393 (Pueblito Paisa–Cerro Nutibara), que ya verifiqué en la ficha del barranquero. Los demás los dejo como «nombre no verificado».
- **Resolución 0126 de 2024:** consulté el dataset abierto en datos.gov.co (`wizt-zh64`, última actualización 8 abr 2024) por nombre científico y vernáculo.
- **UICN:** salvo el tití gris (leí la ficha UICN directamente), las categorías de las demás especies las tomé del espejo de la UICN en el taxón de iNaturalist (todas LC) y de las referencias UICN que citan Wikipedia y las fichas. No abrí cada ficha de la UICN.

---

## 2. Tabla comparativa

Cifras de iNaturalist (AMVA, RG) y GBIF (polígono AMVA), 2 dic 2026. Los dos últimos renglones son comparación con el barranquero y no son candidatos.

| Especie | iNat RG AMVA | Observadores | Medellín (mun.) | Jardín Botánico | Volador / Nutibara / Asomadera | Arví | GBIF (de ellos eBird) | UICN | Res. 0126/2024 | Endemismo |
|---|---|---|---|---|---|---|---|---|---|---|
| **Guacharaca** *O. columbiana* | 1.199 | 530 | 584 | 0 | 10 / 35 / 4 | 3 | 11.201 (7.742) | LC | no aparece | **Endémica de Colombia** |
| **Ardilla de cola roja** *S. granatensis* | 1.292 | 679 | 921 | 50 | 32 / 36 / 11 | 0 | 2.886 (cámaras 2.067) | LC | no aparece | Nativa, no endémica |
| **Tití gris** *O./S. leucopus* | 100 (todas ofuscadas) | 73 | 64 (no confiable) | 0 | 0 / 0 / 0 | 0 | 107 | **VU A4cd** | **VU** | **Endémica de Colombia** |
| **Titiribí pechirrojo** *P. rubinus* | 1.498 | 513 | 1.043 | 98 | 60 / 68 / 32 | 1 | 9.188 (5.507) | LC | no aparece | Nativa, residente |
| **Tángara rastrojera** *S. vitriolina* | 613 | 162 | 204 | 0 | 28 / 6 / 2 | 1 | 5.833 (4.212) | LC | no aparece | **Casi endémica** (Colombia–Ecuador) |
| Azulejo *T. episcopus* | 1.503 | 500 | 863 | 28 | 14 / 22 / 9 | 1 | 21.798 (14.167) | LC | no aparece | Nativa, amplia |
| Mirla patinaranja *T. fuscater* | 445 | 176 | 136 | 0 | 0 / 0 / 0 | 20 | 6.109 (3.890) | LC | no aparece | Nativa, de altura |
| Colibrí rutilante *C. coruscans* | 24 | 21 | 11 | 0 | 0 / 0 / 0 | 1 | 1.012 (857) | LC | no aparece | Nativa |
| Zarigüeya *D. marsupialis* | 229 | 128 | 133 | 8 | 1 / 0 / 0 | 0 | 4.465 (cámaras 4.074) | LC | no aparece | Nativa |
| *(Tucancito esmeralda)* *A. albivitta* | 374 | 205 | 115 | 0 | 0 / 0 / 0 | 13 | 2.738 (2.169) | LC | no aparece | Nativa |
| *(Barranquero, comparación)* *M. aequatorialis* | 1.398 | 676 | 417 | 0 | 34 / 2 / 2 | 67 | 7.200 (4.764) | LC | no aparece | Nativa |

**Veredicto resumido:**
- **Finalistas (5):** guacharaca, ardilla, tití gris, titiribí pechirrojo (**añadido por mí**), tángara rastrojera.
- **No finalistas, con motivo:** azulejo, colibrí, zarigüeya y mirla (sección 4).
- **Descartados por la regla de nativas:** ninguno de los ocho candidatos iniciales es introducido ni de presencia dudosa.
- **Nombre vigente de algunos:** *Pyrocephalus rubinus* y *Stilpnia vitriolina* son los nombres vigentes en CCRO julio 2026 y AviList v2025. El tití gris y la ardilla tienen disputa de género (secciones 3.2 y 3.3).

**Puntaje de ilustración y serie (Criterio mío, 1 a 5):**

| Especie | Reconocible | Visible en ciudad | Historia propia | Color/silueta | Contraste con el barranquero | Hace serie |
|---|---|---|---|---|---|---|
| Guacharaca | 4 | 4 | 5 | 3 | 4 | 4 |
| Ardilla | 5 | 5 | 2 | 4 | 5 | 3 |
| Tití gris | 4 | 2 | 5 | 4 | 3 | 3 |
| Titiribí | 3 | 5 | 2 | 5 | 5 | 4 |
| Tángara rastrojera | 2 | 4 | 4 | 4 | 2 | 4 |

---

## 3. Fichas de los finalistas

### 3.1 Guacharaca colombiana — *Ortalis columbiana* Hellmayr, 1906 (recomendada)

**1. Nombres y taxonomía**
- Local: **guacharaca** (nombre cotidiano en Antioquia). Variantes: guacharaca colombiana, chachalaca colombiana (iNaturalist en español).
- Inglés: Colombian Chachalaca.
- Científico vigente: *Ortalis columbiana* (Cracidae, Galliformes). Es especie propia en las cuatro autoridades que cita Wikipedia. Antes se trataba como subespecie de *O. guttata* (Coraves, que cita una propuesta SACC).
- **Dos posturas sobre subespecies:** la mayoría la trata como monotípica. Algunas autoridades reconocen *O. c. columbiana* (alto Magdalena) y *O. c. caucae* (valle del Cauca). **(Inferencia)** El valle de Aburrá drena al Cauca (Porce→Nechí→Cauca), así que correspondería *caucae* si se aceptan las subespecies. No lo encontré dicho para el valle.

**2. Estatus en el valle**
- **Endémica de Colombia**, residente. CCRO julio 2026: «Residente Endémica». Rango altitudinal 100–2.500 m (Coraves; Wikipedia; Simply Birding).
- Está en el valle todo el año (iNat con registros en los 12 meses). La tesis de la U. CES (Syro Posada, 2020) la describe como una especie que «parece estar incursionando con éxito en las zonas periurbanas del Valle».

**3. Dónde se ve y qué tan común es** (consulta 2 dic 2026)
- iNat RG AMVA: **1.199** obs., 530 observadores, desde 2012. Crecimiento fuerte: 118 en 2019, 176 en 2024 y 170 en 2026 hasta hoy.
- Por municipio: Medellín 584; Envigado 266; Copacabana 70; Bello 54; Girardota 51; Sabaneta 49; Itagüí 44; La Estrella 11.
- Por sitio: Cerro Nutibara 35; Volador 10; Asomadera 4; Arví 3; Santa Elena (reserva) 2. **Jardín Botánico: 0 en iNat.**
- GBIF: **11.201** registros, de ellos 7.742 eBird, 1.466 del dataset oficial de aves de Medellín, 612 de iNat RG, 576 del monitoreo de fauna de Envigado y 193 de fototrampeo del AMVA.
- eBird, hotspots con más registros (nombres no verificados salvo los dos señalados):
  - L2328561, 1.009 registros, sur del valle (6,1266 N; −75,6008 O).
  - L3133247, 341 (6,1385; −75,5710).
  - L7922101, 195 (6,2079; −75,5527).
  - L2078942 (**Cerro El Volador**), 130.
  - L8084393 (**Pueblito Paisa–Cerro Nutibara**), 110.
- Patrón: la concentración está en el **sur del valle** (El Poblado y Envigado), donde se mencionan como «vecinas» (gente.com.co, 2020). En el Nutibara aparece «en menor proporción» (El Colombiano, 20 ago 2023).

**4. Reconocimiento y afecto**
- **Con fuente:**
  - El AMVA y el Humboldt la incluyen en el proyecto de telemetría de fauna urbana (82 animales, 14 especies, anunciado en 2022) (Vivir en El Poblado, 26 sep 2022).
  - La Secretaría de Medio Ambiente de Envigado la cita como dispersora de semillas (gente.com.co, 12 ago 2020).
  - Es una de las aves del humedal El Trianón (El Colombiano, 2023).
  - Aparece en comunicaciones de Calidris como especie endémica carismática (19 may 2026; esa pieza habla de Cali).
  - Wikipedia dice que es «una de las especies representativas» de Medellín; es una fuente secundaria.
- **Campañas del AMVA o la Alcaldía dedicadas a ella: no encontrado.**
- **(Inferencia)** «Guacharaca» es también una palabra de uso popular en Antioquia (por su escándalo). **No encontré fuente que lo documente.** Verifícalo con Darío antes de usarlo en un texto.

**5. Conservación**
- **UICN:** Preocupación Menor (LC) (Butchart y Symes 2012, según Wikipedia; espejo UICN en iNaturalist).
- **Resolución 0126 de 2024:** **no aparece** (búsqueda por *Ortalis*, *chachalaca*, *guacharaca*).

**6. Ilustración o postal (Criterio mío)**
- Silueta muy legible: cuerpo grande, cuello largo, cabeza pequeña, cola larga y ancha, patas rosadas.
- Contraste fuerte con el barranquero por paleta (tierra frente a verde) y por textura (escamado). La mancha roja de la garganta da un acento de color.
- Riesgo: queda "apagada" si no se trabajan la escama blanca y la banda rufa de la cola. Los sexos son iguales, lo que simplifica el diseño. Encaja en postal con la vegetación de borde de bosque que ya usaste.

**7. Rasgos que hay que dibujar bien**
1. **Escamado blanco en cuello y pecho** (festones, no puntos). Es lo que la separa de *O. guttata*, que tiene punteado (BoW; Coraves).
2. **Cabeza gris clara con frente blanquecina**; piel gris desnuda alrededor del ojo; **piel roja desnuda en la garganta** (papada) (eBird; Wikipedia en; Coraves).
3. **Dorso y alas pardos; cola parda con las rectrices externas rufas** (la banda roja visible al abrir la cola) (BoW).
4. **Vientre ante (buff), flancos y subcaudales rufos** (BoW).
5. **Patas rosadas; pico gris oscuro con punta blanca; iris pardo oscuro** (Wikipedia en).
6. **Proporciones y postura:** 45–60 cm; 500–600 g (BoW); cuello largo, cabeza pequeña, tarsos robustos; arbórea. Sexos similares (BoW; machos algo más grandes: ala 22,5 cm y cola 25 cm frente a 19,6 y 24 cm en hembras, según Wikipedia en).

**8. Dato curioso verificado**
- Es **la única chachalaca de su rango** limitado en Colombia (eBird), y el nombre *Ortalis* viene del griego y significa «gallina» (Calidris, 19 may 2026; Coraves). Su canto en grupo, al amanecer y al caer la tarde, sirve para marcar territorio (gente.com.co).

**9. Fuentes** (consulta 2 dic 2026)
- iNaturalist AMVA: https://www.inaturalist.org/observations?place_id=144768&taxon_id=107936&quality_grade=research
- GBIF: https://www.gbif.org/species/5229460
- CCRO julio 2026: https://ccro.asociacioncolombianadeornitologia.org/lista-oficial-de-aves-de-colombia/ (archivo `ccro-julio-2026.xlsx`, hoja `Listado_total_compilado`)
- Birds of the World (Acosta-Rojas y Barragán 2020): https://birdsoftheworld.org/bow/species/colcha1/cur/identification
- eBird: https://ebird.org/species/colcha1
- Wikipedia en: https://en.wikipedia.org/wiki/Colombian_chachalaca
- Syro Posada 2020, U. CES: http://hdl.handle.net/10946/4983
- gente.com.co 2020: https://gente.com.co/guacharacas-en-Envigado-y-El-Poblado-Medellin
- Telemetría AMVA–Humboldt (Vivir en El Poblado, 2022): https://vivirenelpoblado.com/monitorean-de-la-fauna-silvestre-en-medellin-y-el-valle-de-aburra/
- El Colombiano 2023: https://www.elcolombiano.com/medio-ambiente/fauna-silvestre-valle-de-aburra-proteger-y-conectar-con-corredores-verdes-la-biodiversidad-NH22075686
- Calidris 2026: https://calidris.org.co/2026/05/19/guacharaca-colombiana-la-alarma-natural-de-nuestras-montanas/
- Coraves: https://www.coravesbirdingtours.com/colombian-chachalaca-ortalide-de-colombie-ortalis-columbiana/
- Res. 0126/2024 (datos.gov.co): https://www.datos.gov.co/en/en/Environment-and-Sustainable-Development/Listado-oficial-de-las-especies-silvestres-amenaza/wizt-zh64

---

### 3.2 Ardilla de cola roja — *Sciurus granatensis* Humboldt, 1811

**1. Nombres y taxonomía**
- Local: **ardilla**, **ardilla colorada** (AMVA, publicación de redes del CAV-R), **ardilla de cola roja**. iNaturalist en español añade «ardilla común» y «ardilla roja».
- **Tres posturas sobre el nombre científico:**
  1. ***Sciurus granatensis***: Mammal Diversity Database, UICN, GBIF, Wikipedia. El MDD anota que la propuesta de mover la especie a otro género «tentatively not followed».
  2. ***Notosciurus granatensis***: Vivo y Carmignotto (2015, *Mammals of South America*) y la tesis de la UIS. Es el nombre que usa el AMVA en el proyecto de telemetría (Vivir en El Poblado, 2022).
  3. ***Syntheosciurus granatensis***: Corantioquia (Nación Paisa, 21 ene 2025) y la propuesta de Abreu-Júnior et al. (2020) que cita el MDD.
- Recomendación para la lámina: **«Sciurus granatensis (= Notosciurus granatensis)»**, con nota de sinonimia.

**2. Estatus en el valle**
- **Nativa, no endémica** (MDD: Colombia, Costa Rica, Ecuador, Panamá, Trinidad y Tobago, Venezuela; rango 0–3.000 m, ADW y Wikipedia). La introducción en Cuba no afecta al valle.
- Corantioquia reconoce **tres ardillas nativas** en su jurisdicción: la de cola roja, la andina (*S. pucheranii* / *Leptosciurus pucheranii*) y la cusca (*otinus*). **Ojo:** en iNat hay 93 RG de *S. pucheranii* en el AMVA, así que no confundas ambas.

**3. Dónde se ve y qué tan común es**
- iNat RG AMVA: **1.292** obs., **679 observadores** (el mayor número de observadores de todos los candidatos y más que el barranquero), desde 2006. Cifras recientes: 144 en 2025 y 149 en 2026.
- Por municipio: Medellín 921; Envigado 158; Itagüí 93; Bello 63; Copacabana 40; Girardota 13; Sabaneta 9; La Estrella 4.
- Por sitio: **Jardín Botánico 50**; Cerro Nutibara 36; Volador 32; Asomadera 11; Arví 0.
- GBIF: **2.886** registros, 2.067 de cámaras trampa (monitoreo de Envigado 1.539; iNat 734; dataset de mamíferos de Medellín 510).
- Es **la más fácil de ver en parques y cerros urbanos** de los candidatos. Es **diurna** y arbórea (AMVA).

**4. Reconocimiento y afecto**
- **Con fuente:**
  - El AMVA la presenta como «muy común verla en nuestro Valle de Aburrá» (publicación en redes del AMVA; fecha exacta no recuperada).
  - Dice que el CAV-R, con la U. CES, había atendido «más de 160 ardillas coloradas» a la fecha de esa publicación.
  - Las ardillas están entre los animales que más ingresan al CAV-R (Vivir en El Poblado, 3 ene 2025).
  - Corantioquia le dedicó una pieza en el Día Mundial de las Ardillas (21 ene 2025): la llama «jardineras del bosque». En 2024 liberó 27 ejemplares, 17 de ellos desde el CAV-R del AMVA.
  - Está en el proyecto de telemetría AMVA–Humboldt (2022).
- **(Inferencia)** Es probablemente el animal silvestre más "querido y visto" del valle por su carácter diurno y su presencia en parques.

**5. Conservación**
- **UICN:** Preocupación Menor (Koprowski et al. 2016). Una nota de la UICN sugiere que, si la especie se dividiera, algunas partes podrían ser amenazadas (Wikipedia en, citando la ficha).
- **Resolución 0126 de 2024:** **no aparece** (búsqueda por *Sciurus*, *Notosciurus*, *Syntheosciurus*, *Leptosciurus*, «ardilla»).

**6. Ilustración o postal (Criterio mío)**
- Silueta icónica y de lectura inmediata: cuerpo compacto y cola abundante.
- Mejor contraste cromático con el barranquero: naranja-rojizo y pardo frente al verde-turquesa. Es la candidata que más "pide" una escena de bosque de parque.
- Debilidad: rompe la serie de aves. La **gran variación de color** de la especie (Wikipedia: 6 subespecies, coloración «extremely variable») exige elegir un morfo de referencia y decir cuál es.

**7. Rasgos que hay que dibujar bien**
1. **Coloración variable:** dorso pardo oscuro a naranja, a veces con raya oscura dorsal; **garganta, pecho y vientre de rojizo-naranja a blanco, a veces con pintas blancas** (Wikipedia, citando a Vivo y Carmignotto 2015; ADW).
2. **Parche claro (naranja) detrás de las orejas.** Es prominente en la subespecie *S. g. granatensis* y característico de *S. granatensis* y *S. pucheranii* (Wikipedia). **(Inferencia)** La población del valle (cordillera Central) corresponde a la subespecie nominal; no lo encontré confirmado.
3. **Cola tupida, con puntas de pelo rojizas o anaranjadas** (a veces con banda roja y punta negra, según la subespecie) (Wikipedia; ADW).
4. **Anillo amarillo-pardo alrededor del ojo** (ADW).
5. **Postura:** arbórea y diurna; **mueve la cola en vertical para impulsarse** al saltar entre árboles (AMVA).
6. **Tamaño:** ADW da 228–520 g, pero sus longitudes parecen estar cruzadas (cuerpo 330–520 mm y cola 140–280 mm); no las uses. Tamaño fiable para la lámina: **no encontrado**. Es mayor que *S. pucheranii* donde conviven en los Andes orientales (Wikipedia). Los sexos son iguales (ADW).

**8. Dato curioso verificado**
- Entierran semillas y frutos como despensa y son «jardineras del bosque» porque muchas de esas semillas germinan (Corantioquia, 21 ene 2025; AMVA).

**9. Fuentes** (consulta 2 dic 2026)
- iNat: https://www.inaturalist.org/observations?place_id=144768&taxon_id=46010&quality_grade=research
- GBIF: https://www.gbif.org/species/5219666
- MDD: https://www.mammaldiversity.org/taxon/1001685/
- Wikipedia en: https://en.wikipedia.org/wiki/Red-tailed_squirrel
- ADW: https://animaldiversity.org/accounts/Sciurus_granatensis/
- Corantioquia en Nación Paisa: https://www.nacionpaisa.com/importancia-ardillas-ecosistemas-antioquia/
- Vivir en El Poblado (CAV-R): https://vivirenelpoblado.com/acciones-conjuntas-en-favor-de-los-animales-silvestres/
- AMVA, publicación sobre ardilla colorada (fecha no recuperada): https://www.facebook.com/reel/1125577434983715/
- Telemetría AMVA–Humboldt: https://vivirenelpoblado.com/monitorean-de-la-fauna-silvestre-en-medellin-y-el-valle-de-aburra/

---

### 3.3 Tití gris — *Oedipomidas leucopus* (Günther, 1877) = *Saguinus leucopus*

**1. Nombres y taxonomía**
- Local: **tití gris**; en Antioquia también **mico tití** (es.wikipedia, citando a Defler). También «tití de pies blancos» / «tamarino de manos blancas». Inglés: Silvery-brown Tamarin.
- **Dos posturas sobre el género:**
  - ***Oedipomidas leucopus***: la ficha UICN actual («formerly as *Saguinus leucopus*», cita un cambio taxonómico de 2022) e ITIS. En 2026 también lo usa IFM Noticias («tití gris (*Oedipomidas leucopus*)») y la nota de Mammalogy Notes (2025).
  - ***Saguinus leucopus***: la mayor parte de la literatura colombiana previa, la Resolución 0126 de 2024 (dataset), iNaturalist, GBIF, Wikipedia.
- Recomendación para la lámina: **«Oedipomidas leucopus (= *Saguinus leucopus*)»**. Fuentes en conflicto; que Darío elija la forma.

**2. Estatus en el valle**
- **Endémica de Colombia** (UICN: Colombia continental). **Nativa**. Habita bosque, hasta unos 1.500 m según la UICN (hasta 1.600 según es.wikipedia).
- **Su localidad tipo es Medellín («Bella Villa»)**. Cuartas-Calle (2001) escribe que la especie «era muy numerosa en dicho poblado» y que «los últimos grupos» se vieron en Medellín en la década de 1930–1940, tras lo cual «no se volvió a saber de la especie» allí.
- **Dos posturas sobre su presencia hoy en el valle:**
  - Ese artículo de 2001 la da por extinta localmente.
  - Hay **registros recientes con coordenadas reales**: datos de la U. de Antioquia de 2013–2014 (Robledo, campus UdeA, Salsipuedes), el estudio de conectividad del AMVA de 2019 (UdeA–Jardín Botánico, Sabaneta, Club Campestre) y fototrampeo en Envigado (2021–2024). También Mammalogy Notes 2025 documenta Copacabana periurbano.
- **(Inferencia)** Parte de los registros urbanos podría involucrar animales rehabilitados, liberados o escapados. El CAV-R del AMVA ha recibido 20 titíes grises desde 2024 y los libera en el Oriente antioqueño. No encontré un estudio que separe esos casos de poblaciones silvestres del valle.

**3. Dónde se ve y qué tan común es**
- **Advertencia crítica sobre iNaturalist:** las **100 observaciones RG del AMVA están todas con coordenadas ofuscadas** (precisión pública de unos 31 km, taxón amenazado). Que «caigan» en el polígono **no prueba** que se vieron dentro del valle. Los recuentos por municipio de la tabla (Medellín 64, Envigado 25, etc.) **no son confiables**. Sí sirven para decir que hay observadores en la región (73 observadores, 2016–2026).
- **Datos con coordenadas reales (GBIF, fuera de iNat):** unos 80 registros en el polígono.
  - Envigado (Vereda El Escobero, El Dorado, Las Antillas, El Vallano, Parque El Salado, Cerro Tutelar), en su mayoría cámaras de dosel, 2021–2024. Es el grueso.
  - Medellín: Quebrada La Gómez (Robledo), 10 registros en 2020; UdeA–Jardín Botánico, abril de 2019; Club Campestre, 2019; Robledo 2013; campus UdeA 2013.
  - Sabaneta 2019; Copacabana 2020 (Altos de la Trinidad); Barbosa 2019; Salsipuedes 2014.
  - Dos ejemplares de museo con localidad «Medellín» (MCZ 6203 y Field Museum).
  - Altitud de los registros: 1.400–1.880 m. El valor de 1.879 m (El Escobero, cámaras) **supera el límite superior de 1.500 m de la UICN**; el campo de altitud puede ser derivado de un modelo de elevación.
- Los registros se concentran en **sur del valle (Envigado) y laderas del noroccidente de Medellín**. **No hay evidencia de que se vea en el centro de la ciudad** (Volador, Nutibara, Asomadera: 0).

**4. Reconocimiento y afecto**
- **Con fuente:**
  - Presente en el proyecto de telemetría AMVA–Humboldt (2022).
  - Noticia de **liberación de cuatro titíes grises** rehabilitados por el CAV-R del AMVA (13–19 ene 2026: EFE, Caracol Radio, El Colombiano, IFM, Ecoticias).
  - Se vende como mascota en mercados de Medellín (UICN, citando a Defler 2004). El AMVA insiste en que «la fauna silvestre no es una mascota».
- **Campaña del AMVA o la Alcaldía dedicada a esta especie como símbolo: no encontrado.**
- **(Inferencia)** Reconocible por la gente, pero se confunde con otros "titíes" (el cabeciblanco, que no es del valle y también ingresa al CAV-R).

**5. Conservación**
- **UICN (versión enmendada, publicada 2021, evaluada 26 ene 2020): Vulnerable A4cd** (tendencia decreciente). Historial según la propia UICN: VU 2020/2021, EN 2008, VU 2000–2003. Aparece en **CITES Apéndice I** (ficha UICN).
- **Dos posturas:** es.wikipedia y Therya 2018 aún dicen «En Peligro» (la categoría de 2008). **La vigente es VU.**
- **Resolución 0126 de 2024: VU (Vulnerable)**, dataset datos.gov.co (*Saguinus leucopus*, «Tití gris»).

**6. Ilustración o postal (Criterio mío)**
- Es el candidato con **mayor carga narrativa**: endémica, Vulnerable y con localidad tipo en Medellín. Visualmente, pelaje plateado con cara casi desnuda, patas blancas y vientre naranja, sobre follaje. Es un diseño muy "enciclopédico".
- Debilidades: paleta más apagada (plata y pardo) que contrasta menos con el barranquero. Es poco visible en el centro. La postal podría fomentar el interés en tenerlo como mascota (riesgo de comunicación; Criterio mío): conviene un texto de reverso con el mensaje «no es mascota».

**7. Rasgos que hay que dibujar bien** (es.wikipedia, citando a Defler y otras fuentes)
1. **Cara casi desnuda** con pelos blancos finos y **frente blanquecina**.
2. **Corona y cuello oscuros** (pelos pardo oscuro, contrastantes) y orejas con pelos finos oscuros.
3. **Dorso pardo plateado pálido**, abigarrado.
4. **Cola parda más oscura que el cuerpo, plateada hacia la punta, con el extremo usualmente blanco**. Larga: 389 mm (machos) y 375 mm (hembras).
5. **Patas y pies blanquecinos o plateados** (de ahí «pies blancos»).
6. **Vientre naranja de oscuro a rojizo brillante.** Tamaño: cabeza y cuerpo 244 mm (machos) y 241 mm (hembras); 440 g.

**8. Dato curioso verificado**
- La especie fue **descrita a partir de ejemplares de Medellín («Bella Villa»)** (Günther 1877, según Cuartas-Calle 2001). Hoy está de vuelta en las laderas del valle, aunque con la advertencia de la sección 2.

**9. Fuentes** (consulta 2 dic 2026)
- UICN (Link et al. 2021): https://www.iucnredlist.org/species/19819/192550769 (PDF: https://www.iucnredlist.org/species/pdf/192550769)
- Cuartas-Calle 2001, *Neotropical Primates* 9(3): https://primate.socgen.ucla.edu/index.php/multivitaminic/article/download/490/443 (DOI 10.62015/np.2001.v9.490)
- Mammalogy Notes 2025 (Copacabana): https://mammalogynotes.org/ojs/index.php/mn/article/view/539
- Therya 2018: https://www.redalyc.org/journal/4023/402358292007/
- es.wikipedia: https://es.wikipedia.org/wiki/Saguinus_leucopus
- ARKive (archivo): https://web.archive.org/web/20121014092526/http:/www.arkive.org/silvery-brown-bare-face-tamarin/saguinus-leucopus/
- Liberación 2026: https://ifmnoticias.com/valle-de-aburra/autoridades-ambientales-liberaron-cuatro-tities-grises-tras-proceso-de-rehabilitacion-en-antioquia/ y https://www.ecoticias.com/eco-america/monos-tities-grises-liberados-en-colombia-medellin
- Res. 0126/2024: https://www.datos.gov.co/en/en/Environment-and-Sustainable-Development/Listado-oficial-de-las-especies-silvestres-amenaza/wizt-zh64
- iNat: https://www.inaturalist.org/observations?place_id=144768&taxon_id=43385&quality_grade=research
- GBIF: https://www.gbif.org/species/2436476

---

### 3.4 Titiribí pechirrojo — *Pyrocephalus rubinus* (Boddaert, 1783) (**añadido por mí**)

**Por qué lo añado:** es el ave **más visible en parques y jardines del centro de Medellín** (98 RG en el Jardín Botánico, 68 en Nutibara, 60 en Volador), de color contrastante con el barranquero. No estaba en tu lista.

**1. Nombres y taxonomía**
- Local (Colombia): **titiribí pechirrojo** (Birds of Colombia). Otros: **atrapamoscas pechirrojo** (Catálogo de la Vida/GBIF en español), «mosquero cardenal» (México), «churrinche» (Argentina). iNaturalist en español incluye «titiribí».
- Inglés: Vermilion Flycatcher.
- **Dos posturas:**
  - **Una especie, *P. rubinus***: CCRO julio 2026 y AviList v2025 (en la hoja de CCRO figura una sola especie, «Residente»), GBIF, Catálogo de la Vida.
  - **Partida:** Avibase lista un grupo *[obscurus]* (= *Pyrocephalus obscurus*) y llama «Scarlet Flycatcher» a *P. rubinus* en sentido estricto. **No verifiqué qué lista adopta la partición ni a qué grupo pertenece la población del valle** (las subespecies colombianas *saturatus* y *piurae* figuran en el grupo *obscurus* en la lista de Wikipedia/Birds of Colombia). **Estado: sin resolver.** Si Darío quiere esta especie, hay que resolver esto antes de rotular.

**2. Estatus en el valle**
- Nativo y **residente** (CCRO). Birds of Colombia lo da como «residente común en gran parte de Colombia»; existen migrantes australes, pero llegan al sureste del país (no los esperaría en el valle: **inferencia**). Hasta 3.000 m.

**3. Dónde se ve y qué tan común es**
- iNat RG AMVA: **1.498** obs., 513 observadores, desde 2007; 218 en 2019 y 155 en 2025.
- Por municipio: **Medellín 1.043**; Itagüí 176; Bello 114; Copacabana 76; Envigado 59; Girardota 24; Sabaneta 15.
- Por sitio: **Jardín Botánico 98**; Cerro Nutibara 68; Volador 60; Asomadera 32; Parque Norte 4; Arví 1.
- GBIF: **9.188** registros, 5.507 de eBird. Hotspots eBird con más registros: L1119406 (538; coordenadas 6,2698 N, −75,5640 O, junto al Jardín Botánico; nombre no verificado), El Volador (306), Cerro Nutibara (260).
- Es un ave de **espacios abiertos urbanos**, la más "de ciudad" de los candidatos.

**4. Reconocimiento y afecto**
- **Con fuente:** tiene muchos nombres populares en América (Birds of Colombia). En Colombia es titiribí pechirrojo.
- **Presencia en campañas del AMVA o la Alcaldía: no encontrado.**
- **(Inferencia)** Es muy llamativa y fotografiada, pero su nombre común en Colombia es poco conocido para el público general.

**5. Conservación**
- **UICN:** Preocupación Menor (espejo en iNat; Wikipedia: población grande, en descenso global). **Resolución 0126 de 2024:** no aparece.

**6. Ilustración o postal (Criterio mío)**
- Es **la mejor opción cromática**: rojo carmesí frente al verde-turquesa del barranquero. Admite una lámina de **macho y hembra** juntos.
- Debilidades: es muy pequeña (13–14 cm) y la «historia local» es débil (no endémica, nombre ambiguo, taxonomía discutida).

**7. Rasgos que hay que dibujar bien** (Birds of Colombia; Wikipedia en)
1. **Macho:** copete, garganta, pecho y abdomen **rojo carmesí**; antifaz negro que cruza el ojo; dorso pardo oscuro-grisáceo; alas y cola negro-pardo; pico negro.
2. **Hembra y jóvenes:** gris ceniza con vetas, **abdomen anaranjado o durazno**; pico negro.
3. **Tamaño:** 13–14 cm y 11–14 g.
4. **Postura:** posado erguido en una percha baja o expuesta, con cresta eriza; caza insectos en vuelo con saltos cortos desde la percha (Wikipedia en).
5. **Dimorfismo marcado:** hacen falta dos figuras.
6. Subespecie del valle: **no encontrado**. El color varía entre subespecies (tono y saturación del macho), así que fija un morfo y cítalo.

**8. Dato curioso verificado**
- El macho hace un vuelo de exhibición: remonta y cierne en el aire repitiendo una frase musical («pi-d'd'd'riít»), antes del amanecer y de día (Birds of Colombia, fuente secundaria que replica Wikipedia). Fuera del cautiverio los machos conservan el rojo; en cautiverio tienden a perderlo (Wikipedia en).

**9. Fuentes** (consulta 2 dic 2026)
- iNat: https://www.inaturalist.org/observations?place_id=144768&taxon_id=16447&quality_grade=research
- GBIF: https://www.gbif.org/species/2483647
- Birds of Colombia: https://birdscolombia.com/2016/08/10/titiribi-pechirrojo-pyrocephalus-rubinus/
- CCRO julio 2026 (hoja `Listado_total_compilado`).
- Avibase: https://avibase.bsc-eoc.org/species.jsp?lang=EN&avibaseid=1456993D48B01C82 (el servidor agotó el tiempo al abrirla; solo vi el resumen del buscador).
- Catálogo de la Vida: https://www.checklistbank.org/dataset/316441/taxon/6X2J3

---

### 3.5 Tángara rastrojera — *Stilpnia vitriolina* (Cabanis, 1851)

**1. Nombres y taxonomía**
- Local: **tángara rastrojera**; también tángara matorralera y tángara fosforito (bioexploradores). Inglés: Scrub Tanager.
- **Dos nombres en uso:** ***Stilpnia vitriolina*** (vigente en CCRO julio 2026, AviList v2025, BoW) y el antiguo ***Tangara vitriolina***. El cambio de género se debe a Burns et al. (2014), que mostraron que *Tangara* era un grupo no natural. Monotípica.

**2. Estatus en el valle**
- **Casi endémica** (exclusiva de Colombia y Ecuador, al norte de los Andes; en Colombia, en las tres cordilleras, 300–2.500 m) (bioexploradores, citando a Ayerbe-Quiñones 2018; BoW: «Colombian and Ecuadorian Andes»). CCRO julio 2026: «Residente» (no figura como endémica porque también está en Ecuador).
- Prefiere matorral y rastrojo; **«se expande hacia zonas más húmedas tras la perturbación humana»** (BoW, Hilty 2020).

**3. Dónde se ve y qué tan común es**
- iNat RG AMVA: **613** obs., 162 observadores, desde 2002; la mayoría desde 2015 (102 en 2025).
- Por municipio: Medellín 204; Girardota 84; Bello 72; Envigado 65; Copacabana 55; Sabaneta 54; Itagüí 53.
- Por sitio: **Volador 28**; Nutibara 6; Asomadera 2; Arví 1; Jardín Botánico 0.
- GBIF: **5.833** registros, 4.212 de eBird. Hotspot eBird con más registros: El Volador (306).
- Es de **bordes, rastrojos y laderas secas del valle**, más que del núcleo urbano arbolado.

**4. Reconocimiento y afecto**
- **Con fuente:** no encontré presencia en campañas del AMVA o la Alcaldía.
- **(Inferencia)** Es la menos conocida de los finalistas. BoW la describe como «bastante apagada en comparación con otras *Stilpnia*» pero atractiva.

**5. Conservación**
- **UICN:** Preocupación Menor (eBird la marca LC; espejo en iNat). **Resolución 0126 de 2024:** no aparece (la única *Tangara* del listado es *T. fucosa*).

**6. Ilustración o postal (Criterio mío)**
- Tiene identidad propia (corona naranja y máscara negra), pero **su paleta turquesa-crema y la máscara negra son muy parecidas a las del barranquero**, así que el contraste es el más bajo de los finalistas. Funciona como "serie" por familia de color, no como contraste. Es pequeña (14 cm).

**7. Rasgos que hay que dibujar bien** (BoW; bioexploradores)
1. **Coronilla naranja encendido** (rufa).
2. **Máscara negra** que cubre oreja y ojo hasta la base del pico.
3. **Manto y espalda crema claro con tinte azulado-verdoso.**
4. **Alas y cola azul turquesa.**
5. **Partes inferiores crema con tonos azules.**
6. **Tamaño 14 cm; sexos iguales**; el juvenil tiene la coronilla más clara. Suelen verse en pareja.

**8. Dato curioso verificado**
- Come frutos de nigüito (*Miconia minutiflora*), frambuesa silvestre (*Rubus rosifolius*) y yarumo (*Cecropia*), y se atrae fácilmente a comederos con plátano (bioexploradores, Farallones del Citará, Antioquia).

**9. Fuentes** (consulta 2 dic 2026)
- iNat: https://www.inaturalist.org/observations?place_id=144768&taxon_id=979968&quality_grade=research
- GBIF: https://www.gbif.org/species/11081628
- Birds of the World (Hilty 2020): https://birdsoftheworld.org/bow/species/scrtan1/cur/introduction
- Bioexploradores: https://farallonesdelcitara.bioexploradores.com/biodiversidad/aves/passeriformes/thraupidae/stilpnia-vitriolina/
- CCRO julio 2026 (hoja `Listado_total_compilado`).

---

## 4. Candidatos iniciales que no pasan a finalistas

| Candidato | Motivo (con datos) |
|---|---|
| **Azulejo** (*Thraupis episcopus*; «azulejo común», El Colombiano 2023) | Es la más ubicua: iNat 1.503 RG, 500 observadores, GBIF 21.798 (la cifra más alta), y está en el Jardín Botánico (28), Nutibara (22) y Volador (14). LC y fuera de la Res. 0126. **No pasa por criterio mío:** plumaje azul-gris que no contrasta con el barranquero y la menor carga de historia propia (nativa, de amplia distribución). Es la **mejor reserva** si Darío quiere "la más común". |
| **Mirla** (*Turdus fuscater*) | **Corrección de nombre:** en iNaturalist en español *T. fuscater* es **«mirla patinaranja»** (también mirla negra, siote, mirlo grande). **«Patiamarilla» no aparece** entre sus nombres: no encontrado. Se ve más en zonas altas: Arví 20, Envigado 84, Medellín 136, y **0 en Jardín Botánico, Nutibara, Volador y Asomadera**. iNat 445 RG. **(Inferencia)** No es un ave del núcleo urbano bajo. |
| **Colibrí «chillón»** (*Colibri coruscans*) | **Corrección de nombre:** el nombre principal en iNat en español es **«colibrí rutilante»**; «colibrí chillón» figura como nombre alterno. **Es raro en iNat:** 24 RG en todo el AMVA (11 en Medellín, 1 en Arví). GBIF 1.012, 857 de eBird, así que se ve más en listas de aves que en fotos. LC y fuera de la Res. 0126. No hay evidencia de ser un colibrí urbano y común. |
| **Zarigüeya** (*Didelphis marsupialis*) | iNat 229 RG, 128 observadores. GBIF 4.465, el 91 % de cámaras. **Problema de identidad:** en el valle hay también *Didelphis pernigra* (14 RG; GBIF 149), especie andina, y la separación a partir de fotos o cámaras no es segura. Hay una revisión de 2024 sobre *D. pernigra* en Colombia y un estudio genético UdeA sobre *D. marsupialis* en el AMVA (títulos vistos; no lo leí). Es la que más ingresa al CAV-R del AMVA. **Descartada por criterio mío:** nocturna, con identificación de especie discutible. |
| **Tucancito esmeralda** (*Aulacorhynchus albivitta*), añadido y descartado | iNat 374 RG, 205 observadores; Envigado 104, Medellín 115, Arví 13; **0 en Jardín Botánico y en los cerros urbanos**. **(Criterio mío)** Llamativo, pero se registra en laderas y bosque, no en el núcleo de la ciudad. Reserva si Darío quiere un ave de bosque nublado. |

**Nombres científicos:** *Thraupis episcopus*, *Turdus fuscater* y *Colibri coruscans* figuran sin cambio en CCRO julio 2026 y AviList v2025. En *Didelphis marsupialis* no revisé disputas de nombre, solo la de identidad frente a *D. pernigra* (arriba).

---

## 5. Hallazgos y contradicciones que conviene decirle a Darío

1. **Tití gris:** su localidad tipo es Medellín, la literatura de 2001 lo daba por desaparecido allí, y hoy hay registros reales en Envigado, Robledo, Sabaneta y Copacabana. **Ninguno de los datos de iNat sirve para ubicarlo**, porque están ofuscados. Ojo con tratar el 100 de iNat como "100 avistamientos urbanos".
2. **Categoría del tití:** es **Vulnerable** (UICN 2020/2021 y Res. 0126/2024), no «En Peligro», como todavía dice es.wikipedia.
3. **Nombres científicos en disputa** (conviene decidir uno por lámina): tití (*Oedipomidas*/*Saguinus*), ardilla (*Sciurus*/*Notosciurus*/*Syntheosciurus*), titiribí (una especie o partida), tángara (*Stilpnia*/*Tangara*).
4. **Nombres de tu lista:** «mirla patiamarilla» y «colibrí chillón» no coinciden con el nombre principal de la especie en las fuentes en español que consulté (mirla patinaranja; colibrí rutilante).
5. **Ninguna de las especies está en la Resolución 0126 de 2024, salvo el tití gris (VU).**
6. **Fotos:** para dibujar usa material propio o con licencia CC0/CC-BY. No copies fotos de BoW, eBird ni Birds of Colombia, y revisa la licencia de cada foto de iNaturalist (varía por observador).
7. **Sin fuente (Inferencias):** subespecie de la ardilla y de la guacharaca en el valle; la parte de los registros del tití que sea de animales liberados; el uso popular de «guacharaca»; el reconocimiento del titiribí.

---

## 6. Índice de fuentes comunes (consulta 2 dic 2026, hora de Bogotá)

- iNaturalist API: https://api.inaturalist.org/v1/ (lugar AMVA: https://www.inaturalist.org/places/144768)
- GBIF API: https://api.gbif.org/v1/ (conteos con geometría del AMVA)
- CCRO julio 2026: https://ccro.asociacioncolombianadeornitologia.org/lista-oficial-de-aves-de-colombia/
- Res. 0126 de 2024, dataset: https://www.datos.gov.co/en/en/Environment-and-Sustainable-Development/Listado-oficial-de-las-especies-silvestres-amenaza/wizt-zh64 · DOI del listado: https://doi.org/10.15472/frowz3
- UICN, tití gris: https://www.iucnredlist.org/species/19819/192550769
- Birds of the World: Ortalis (colcha1), Stilpnia (scrtan1).
- AMVA/Humboldt, telemetría de fauna: https://vivirenelpoblado.com/monitorean-de-la-fauna-silvestre-en-medellin-y-el-valle-de-aburra/
- El Colombiano, 20 ago 2023: https://www.elcolombiano.com/medio-ambiente/fauna-silvestre-valle-de-aburra-proteger-y-conectar-con-corredores-verdes-la-biodiversidad-NH22075686
