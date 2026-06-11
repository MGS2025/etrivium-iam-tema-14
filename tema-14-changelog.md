# Tema 14 — Changelog

> **Título oficial**: Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.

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
