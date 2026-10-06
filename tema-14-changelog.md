# Tema 14 — Changelog

> **Título oficial**: Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.

---

## v1.4 — 2026-10-06 — Revisión de diagramas

**Motivo**: barrido de los diagramas de los 40 temas tras la revisión jurídica y de normas.

### Cambios

- Los estilos de cada diagrama se aíslan (`.svdN`): las clases del último SVG se aplicaban a todos.
- Revisión visual de todos los diagramas, captura a captura (la medición automática no detecta contraste, flechas mal dirigidas ni textos pegados al borde): corregidos textos que se salían de su caja o del lienzo, cajas que se tocaban, flechas que no llegaban a su destino y textos con poco contraste. Sin cambios de contenido.

---

## v1.3 — 2026-10-01 — Normas vigentes y correcciones comunes de la revisión

**Motivo**: revisión de la serie del 01-10-2026 (decisiones de Joan y María): normas caducadas con el patrón de dos filas en Fuentes y correcciones comunes (referencias al cliente y al origen del material, promesas sobre el examen, AP → AAPP).

### Cambios

- Leyenda de las cajas: se quita «con alta probabilidad de aparecer en el test oficial».
- Títulos de las cajas homogeneizados con los temas 1-10 (revisión jurídica): «Dato clave», «Ejemplo de aplicación en el Ayto» y «Relación con otros temas»; las cajas «Ejercicio resuelto» no cambian.

---

## v1.2 — 2026-09-06 — Ficha de extensión y tiempo de estudio

**Estado**: sin cambios de contenido. Solo se añade información sobre el propio tema.

**Motivo**: petición del IAM (Jesús Cuadrado, 02-09-2026) al validar el Tema 30. Acepta la extensión de los temas «compuestos» a condición de que se informe de «su extensión en palabras y tiempo estimado de estudio». Al revisarlo se vio que ese dato solo aparecía en 16 de los 40 temas, y que faltaba justo en los más largos.

### Alcance

- Ficha bajo la cabecera del tema, y al final de la pestaña Índice donde esa pestaña existe:
  - **Extensión**: ~6.500 palabras · 12 diagramas · 60 preguntas de test
  - **Tiempo estimado de estudio**: 8-10 horas (primera vuelta completa, sin contar repasos)
- La cifra de palabras de la tabla de entregables se sincroniza con la ficha, para que el tema no muestre dos recuentos distintos.
- Las horas salen de una fórmula común a los 40 temas, para que sean comparables entre sí: contenido a 1.500 palabras/hora (ritmo de estudio activo), diagramas a una hora por cada cinco y test a dos minutos por pregunta. Se publica como intervalo de dos horas.
- Generado con `_tools-qa/ficha_estudio.py`, idempotente y reejecutable tras cualquier regeneración con `build_tNN.py`.

---

## v1.0 — 2026-06-11 — Primera versión

**Estado**: pendiente de validación por María y Ana, y de revisión técnica del IAM (Jesús Cuadrado).

**Motivo**: desarrollo del Tema 14, segundo tema generado desde cero en la serie (tras el Tema 13), replicando la estructura y el formato de los Temas 1 y 11 ya validados.

### Alcance de la v1.0

| Entregable | Cantidad |
|---|---|
| Contenido teórico | ~6.100 palabras · 5 secciones (concepto/características, componentes, Windows, Unix/Linux, móviles) |
| Diagramas SVG inline | 12 (accesibles con `role`/`aria-label`) |
| Banco de preguntas tipo test | 60 preguntas A/B/C con explicación y referencia |
| Casos prácticos | 3 (puestos Windows, servidor Linux, móviles corporativos) · 10 puntos cada uno |
| Fuentes Tier 1 | 22 referencias canónicas (Silberschatz, Tanenbaum, Stallings, Windows Internals, Love, POSIX, AOSP, Apple, ENS/CCN-STIC…) |

### Decisiones de generación

1. **Sin material de cliente**: como en T13, solo el esqueleto `Test_Prompting/temas junio/14.md`. Desarrollado desde fuentes canónicas de sistemas operativos, todas referenciadas.
2. **Contexto Ayuntamiento de Madrid** en los casos prácticos (parque de puestos con Active Directory, servidores Linux de la sede, dispositivos móviles con MDM).
3. **Frontera con el Tema 27** (Administración del SO) cuidada: aquí se tratan características y elementos constitutivos; la administración, actualización y mantenimiento se remiten al Tema 27.
4. **Referencias cruzadas validadas contra BOAM 10.032**: T11 (arquitectura), T13 (organización de ficheros), T27 (administración SO), T28 (virtualización), T31 (cloud), T32 (seguridad). Todas comprobadas.

### Nota de longitud

El contenido quedó en ~6.100 palabras, por debajo del Tema 13 (~10.500). Cubre el temario oficial completo de forma densa; al ser un tema más descriptivo, se ha priorizado precisión sobre extensión. Pendiente de expandir puntualmente las secciones que María/Ana o el IAM consideren cortas en la revisión.

### Pendientes para QA / próxima iteración

- **Rebalanceo del test** a una distribución equilibrada de la opción correcta (~20/20/20).
- **Verificación ortográfica** con corrector es_ES (tildes y ñ; cuidado con falsos positivos por términos técnicos en inglés).

### Origen

Generado el 2026-06-11 en el flujo de trabajo de eTrivium, replicando el patrón de los Temas 1 (v2.1), 11 (v3.2) y 13 (v1.0).
