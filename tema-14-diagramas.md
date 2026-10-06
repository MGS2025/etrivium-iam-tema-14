# Tema 14 — Catálogo de Diagramas

> **Título oficial**: Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.
>
> **Versión**: v1.0
> **Fecha**: 2026-06-11
> **Autor**: ETRIVIUM
> **Formato**: SVG inline (zero-dependencias, escalable, imprimible, accesible con role/aria-label)
> **Paleta**: Ayuntamiento de Madrid #0055a0 (primario) + #d13c3c (alertas) + #2d8659 (ventajas) + #e89822 (callouts)

---

## Índice de diagramas

| ID | Título | Sección | Tipo | Formato |
|---|---|---|---|---|
| D1 | El SO como capa: hardware, núcleo y aplicaciones | §1.1 | Capas | 640×300 |
| D2 | Modo usuario vs modo núcleo y la syscall | §1.1 | Flujo | 660×300 |
| D3 | Estados de un proceso | §2.1 | Transiciones | 680×340 |
| D4 | Planificación Round-Robin (diagrama de Gantt) | §2.1 | Gantt | 680×260 |
| D5 | Proceso vs hilo | §2.1 | Estructura | 640×300 |
| D6 | Las 4 condiciones de Coffman (interbloqueo) | §2.1 | Conceptual | 640×320 |
| D7 | Memoria virtual: paginación y MMU | §2.2 | Estructura | 680×340 |
| D8 | Arquitecturas del núcleo: monolítico, microkernel, híbrido | §1.3 | Comparativa | 700×340 |
| D9 | Arquitectura del núcleo Windows NT | §3.2 | Capas | 660×340 |
| D10 | Jerarquía de ficheros de Linux (FHS) | §4.4 | Árbol | 660×340 |
| D11 | Arquitectura de Android | §5.2 | Capas | 660×360 |
| D12 | Android vs iOS | §5.4 | Comparativa | 680×320 |

---

## D1 · El SO como capa: hardware, núcleo y aplicaciones

**Sección**: §1.1 — Definición y funciones
**Propósito**: Situar el SO entre el hardware y las aplicaciones.

```svg
<svg class="svd1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="El sistema operativo como capa entre el hardware y las aplicaciones">
  <style>.svd1 .t{font:700 15px system-ui,sans-serif;fill:#fff}.svd1 .s{font:12px system-ui,sans-serif;fill:#1a1a1a}</style>
  <rect x="80" y="40" width="480" height="48" rx="6" fill="#6ea3d2"/><text x="320" y="70" text-anchor="middle" class="t">Aplicaciones / Usuarios</text>
  <rect x="80" y="108" width="480" height="48" rx="6" fill="#0055a0"/><text x="320" y="132" text-anchor="middle" class="t">Sistema Operativo</text>
  <text x="320" y="150" text-anchor="middle" class="s" style="fill:#cfe2f3">procesos · memoria · E/S · ficheros · seguridad · interfaz</text>
  <rect x="80" y="176" width="480" height="48" rx="6" fill="#003d73"/><text x="320" y="206" text-anchor="middle" class="t">Hardware (CPU, memoria, dispositivos)</text>
  <text x="320" y="255" text-anchor="middle" class="s" fill="#666">Máquina extendida (hacia arriba) · Gestor de recursos (hacia abajo)</text>
  <text x="600" y="290" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: SILBERSCHATZ-OS, cap. 1]</text>
</svg>
```

---

## D2 · Modo usuario vs modo núcleo y la syscall

**Sección**: §1.1 — Modo núcleo y modo usuario
**Propósito**: Mostrar el cambio controlado a modo núcleo mediante la llamada al sistema.

```svg
<svg class="svd2" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 300" role="img" aria-label="Cambio de modo usuario a modo núcleo mediante una llamada al sistema">
  <style>.svd2 .t{font:700 13px system-ui,sans-serif;fill:#0055a0}.svd2 .b{font:600 12px system-ui,sans-serif;fill:#fff}.svd2 .s{font:11px system-ui,sans-serif;fill:#444}</style>
  <rect x="40" y="50" width="580" height="70" rx="6" fill="#e8f0f8" stroke="#0055a0"/>
  <text x="50" y="40" class="t">Modo usuario (restringido)</text>
  <rect x="70" y="68" width="160" height="36" rx="4" fill="#6ea3d2"/><text x="150" y="91" text-anchor="middle" class="b">Aplicación</text>
  <rect x="40" y="180" width="580" height="70" rx="6" fill="#003d73"/>
  <text x="50" y="170" class="t">Modo núcleo (privilegiado)</text>
  <rect x="70" y="196" width="200" height="36" rx="4" fill="#0055a0"/><text x="170" y="219" text-anchor="middle" class="b">Núcleo del SO</text>
  <path d="M 230 78 L 430 78 L 430 196" stroke="#d13c3c" stroke-width="2" fill="none" marker-end="url(#a2)"/>
  <text x="300" y="72" class="s" style="fill:#d13c3c">syscall (trap)</text>
  <path d="M 470 196 L 470 96 L 232 96" stroke="#2d8659" stroke-width="2" fill="none" marker-end="url(#a2)"/>
  <text x="480" y="150" class="s" style="fill:#2d8659">retorno</text>
  <defs><marker id="a2" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><polygon points="0,0 10,5 0,10" fill="#444"/></marker></defs>
  <text x="640" y="290" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: STALLINGS-OS]</text>
</svg>
```

---

## D3 · Estados de un proceso

**Sección**: §2.1 — Gestor de procesos
**Propósito**: Diagrama de transiciones entre los estados de un proceso.

```svg
<svg class="svd3" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 340" role="img" aria-label="Estados de un proceso y sus transiciones">
  <style>.svd3 .n{fill:#0055a0}.svd3 .b{font:700 12px system-ui,sans-serif;fill:#fff}.svd3 .l{font:11px system-ui,sans-serif;fill:#444}</style>
  <ellipse cx="120" cy="70" rx="55" ry="28" fill="#6ea3d2"/><text x="120" y="75" text-anchor="middle" class="b">Nuevo</text>
  <ellipse cx="340" cy="70" rx="55" ry="28" class="n"/><text x="340" y="75" text-anchor="middle" class="b">Listo</text>
  <ellipse cx="340" cy="240" rx="55" ry="28" class="n"/><text x="340" y="245" text-anchor="middle" class="b">Ejecución</text>
  <ellipse cx="560" cy="240" rx="55" ry="28" fill="#e89822"/><text x="560" y="245" text-anchor="middle" class="b">Bloqueado</text>
  <ellipse cx="560" cy="70" rx="55" ry="28" fill="#2d8659"/><text x="560" y="75" text-anchor="middle" class="b">Terminado</text>
  <path d="M 175 70 L 283 70" stroke="#444" stroke-width="2" marker-end="url(#a3)"/><text x="200" y="60" class="l">admitido</text>
  <path d="M 340 98 L 340 210" stroke="#444" stroke-width="2" marker-end="url(#a3)"/><text x="334" y="160" text-anchor="end" class="l">despacho</text>
  <path d="M 360 212 Q 420 140 360 100" stroke="#444" stroke-width="2" fill="none" marker-end="url(#a3)"/><text x="392" y="130" class="l">expulsión</text><text x="392" y="143" class="l">(quantum)</text>
  <path d="M 395 240 L 503 240" stroke="#444" stroke-width="2" marker-end="url(#a3)"/><text x="410" y="230" class="l">espera E/S</text>
  <path d="M 560 212 L 410 90" stroke="#444" stroke-width="2" marker-end="url(#a3)"/><text x="532" y="180" class="l">fin E/S</text>
  <path d="M 393 230 L 510 90" stroke="#2d8659" stroke-width="2" marker-end="url(#a3)"/><text x="455" y="200" class="l" style="fill:#2d8659">termina</text>
  <defs><marker id="a3" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><polygon points="0,0 10,5 0,10" fill="#444"/></marker></defs>
  <text x="660" y="328" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: SILBERSCHATZ-OS, cap. 3]</text>
</svg>
```

---

## D4 · Planificación Round-Robin (diagrama de Gantt)

**Sección**: §2.1 — Planificación de la CPU
**Propósito**: Visualizar el reparto por turnos (quantum = 4) del ejercicio resuelto.

```svg
<svg class="svd4" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 260" role="img" aria-label="Diagrama de Gantt de planificación Round-Robin con quantum 4">
  <style>.svd4 .b{font:700 12px system-ui,sans-serif;fill:#fff}.svd4 .t{font:700 13px system-ui,sans-serif;fill:#0055a0}.svd4 .x{font:11px system-ui,sans-serif;fill:#444}</style>
  <text x="40" y="40" class="t">Quantum = 4 · P1=8, P2=4, P3=9</text>
  <g>
    <rect x="40" y="70" width="80" height="46" fill="#0055a0"/><text x="80" y="98" text-anchor="middle" class="b">P1</text>
    <rect x="120" y="70" width="80" height="46" fill="#6ea3d2"/><text x="160" y="98" text-anchor="middle" class="b">P2</text>
    <rect x="200" y="70" width="80" height="46" fill="#e89822"/><text x="240" y="98" text-anchor="middle" class="b">P3</text>
    <rect x="280" y="70" width="80" height="46" fill="#0055a0"/><text x="320" y="98" text-anchor="middle" class="b">P1</text>
    <rect x="360" y="70" width="80" height="46" fill="#e89822"/><text x="400" y="98" text-anchor="middle" class="b">P3</text>
    <rect x="440" y="70" width="20" height="46" fill="#e89822"/><text x="450" y="98" text-anchor="middle" class="b">P3</text>
  </g>
  <g class="x">
    <text x="40" y="135">0</text><text x="116" y="135">4</text><text x="196" y="135">8</text><text x="276" y="135">12</text><text x="356" y="135">16</text><text x="436" y="135">20</text><text x="456" y="135">21</text>
  </g>
  <text x="40" y="175" class="x">P2 termina en t=8 · P1 en t=16 · P3 en t=21</text>
  <text x="40" y="198" class="x">Ningún proceso monopoliza la CPU (frente a FCFS)</text>
  <text x="660" y="248" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: SILBERSCHATZ-OS, cap. 5]</text>
</svg>
```

---

## D5 · Proceso vs hilo

**Sección**: §2.1 — Gestor de procesos
**Propósito**: Mostrar que los hilos comparten la memoria del proceso pero tienen su propia pila.

```svg
<svg class="svd5" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Comparación entre proceso de un solo hilo y proceso multihilo">
  <style>.svd5 .t{font:700 13px system-ui,sans-serif;fill:#0055a0}.svd5 .b{font:600 11px system-ui,sans-serif;fill:#fff}.svd5 .l{font:11px system-ui,sans-serif;fill:#444}</style>
  <text x="150" y="34" text-anchor="middle" class="t">Proceso monohilo</text>
  <rect x="60" y="50" width="180" height="150" rx="6" fill="#e8f0f8" stroke="#0055a0"/>
  <rect x="75" y="65" width="150" height="28" fill="#0055a0"/><text x="150" y="84" text-anchor="middle" class="b">Código + Datos</text>
  <rect x="75" y="100" width="150" height="28" fill="#3378b9"/><text x="150" y="119" text-anchor="middle" class="b">Montículo</text>
  <rect x="75" y="150" width="150" height="40" fill="#e89822"/><text x="150" y="174" text-anchor="middle" class="b">Pila + registros (1 hilo)</text>
  <text x="450" y="34" text-anchor="middle" class="t">Proceso multihilo</text>
  <rect x="340" y="50" width="260" height="150" rx="6" fill="#e8f0f8" stroke="#0055a0"/>
  <rect x="355" y="65" width="230" height="28" fill="#0055a0"/><text x="470" y="83" text-anchor="middle" class="b" style="font-size:10px">Código + Datos + Montículo (compartidos)</text>
  <rect x="355" y="150" width="70" height="40" fill="#e89822"/><text x="390" y="174" text-anchor="middle" class="b">Pila h1</text>
  <rect x="435" y="150" width="70" height="40" fill="#e89822"/><text x="470" y="174" text-anchor="middle" class="b">Pila h2</text>
  <rect x="515" y="150" width="70" height="40" fill="#e89822"/><text x="550" y="174" text-anchor="middle" class="b">Pila h3</text>
  <text x="60" y="235" class="l">Los hilos comparten código, datos y montículo; cada uno tiene su propia pila y registros.</text>
  <text x="630" y="288" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: SILBERSCHATZ-OS, cap. 4]</text>
</svg>
```

---

## D6 · Las 4 condiciones de Coffman (interbloqueo)

**Sección**: §2.1 — Interbloqueo
**Propósito**: Recordar las cuatro condiciones necesarias y el grafo de espera circular.

```svg
<svg class="svd6" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320" role="img" aria-label="Las cuatro condiciones de Coffman y un ciclo de espera circular">
  <style>.svd6 .t{font:700 13px system-ui,sans-serif;fill:#0055a0}.svd6 .c{font:12px system-ui,sans-serif;fill:#1a1a1a}.svd6 .b{font:700 12px system-ui,sans-serif;fill:#fff}.svd6 .l{font:11px system-ui,sans-serif;fill:#444}</style>
  <text x="40" y="40" class="t">4 condiciones (todas a la vez):</text>
  <text x="40" y="70" class="c">1 · Exclusión mutua</text>
  <text x="40" y="94" class="c">2 · Retención y espera</text>
  <text x="40" y="118" class="c">3 · No apropiación</text>
  <text x="40" y="142" class="c">4 · Espera circular</text>
  <text x="40" y="180" class="l" fill="#d13c3c">Romper cualquiera evita el deadlock</text>
  <circle cx="470" cy="100" r="30" fill="#0055a0"/><text x="470" y="105" text-anchor="middle" class="b">P1</text>
  <circle cx="560" cy="200" r="30" fill="#0055a0"/><text x="560" y="205" text-anchor="middle" class="b">P2</text>
  <circle cx="380" cy="200" r="30" fill="#0055a0"/><text x="380" y="205" text-anchor="middle" class="b">P3</text>
  <path d="M 492 122 L 540 178" stroke="#d13c3c" stroke-width="2" marker-end="url(#a6)"/>
  <path d="M 533 218 L 405 218" stroke="#d13c3c" stroke-width="2" marker-end="url(#a6)"/>
  <path d="M 400 178 L 450 122" stroke="#d13c3c" stroke-width="2" marker-end="url(#a6)"/>
  <text x="470" y="270" text-anchor="middle" class="l">espera circular: P1→P2→P3→P1</text>
  <defs><marker id="a6" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><polygon points="0,0 10,5 0,10" fill="#d13c3c"/></marker></defs>
  <text x="630" y="308" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: TANENBAUM-MOS, cap. 6]</text>
</svg>
```

---

## D7 · Memoria virtual: paginación y MMU

**Sección**: §2.2 — Gestor de memoria
**Propósito**: Mostrar la traducción de dirección lógica a física mediante la tabla de páginas.

```svg
<svg class="svd7" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 340" role="img" aria-label="Paginación: traducción de dirección lógica a física mediante la MMU y la tabla de páginas">
  <style>.svd7 .t{font:700 12px system-ui,sans-serif;fill:#0055a0}.svd7 .b{font:600 11px system-ui,sans-serif;fill:#fff}.svd7 .m{font:12px monospace;fill:#1a1a1a}.svd7 .l{font:11px system-ui,sans-serif;fill:#444}</style>
  <text x="90" y="40" text-anchor="middle" class="t">Memoria lógica</text>
  <rect x="40" y="55" width="100" height="30" fill="#6ea3d2"/><text x="90" y="75" text-anchor="middle" class="b">Página 0</text>
  <rect x="40" y="85" width="100" height="30" fill="#6ea3d2"/><text x="90" y="105" text-anchor="middle" class="b">Página 1</text>
  <rect x="40" y="115" width="100" height="30" fill="#0055a0"/><text x="90" y="135" text-anchor="middle" class="b">Página 2</text>
  <text x="320" y="40" text-anchor="middle" class="t">MMU + Tabla de páginas</text>
  <rect x="250" y="60" width="140" height="120" rx="6" fill="#e8f0f8" stroke="#0055a0"/>
  <text x="260" y="82" class="m">pág 0 → marco 3</text>
  <text x="260" y="104" class="m">pág 1 → marco 7</text>
  <text x="260" y="126" class="m" fill="#d13c3c">pág 2 → marco 5</text>
  <text x="320" y="200" text-anchor="middle" class="l">dir. lógica = nº pág + desplazamiento</text>
  <text x="560" y="40" text-anchor="middle" class="t">Memoria física</text>
  <rect x="510" y="55" width="100" height="26" fill="#e8ecf0" stroke="#888"/><text x="620" y="73" class="l">marco 3</text>
  <rect x="510" y="111" width="100" height="26" fill="#0055a0"/><text x="560" y="129" text-anchor="middle" class="b">marco 5</text>
  <rect x="510" y="165" width="100" height="26" fill="#e8ecf0" stroke="#888"/><text x="620" y="183" class="l">marco 7</text>
  <path d="M 140 130 L 248 120" stroke="#444" stroke-width="2" marker-end="url(#a7)"/>
  <path d="M 390 126 L 508 124" stroke="#d13c3c" stroke-width="2" marker-end="url(#a7)"/>
  <text x="40" y="250" class="l">La TLB cachea las traducciones recientes · página fija = marco (sin fragmentación externa)</text>
  <text x="40" y="272" class="l" fill="#d13c3c">Si la página no está en RAM → fallo de página (se trae de disco/swap)</text>
  <defs><marker id="a7" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><polygon points="0,0 10,5 0,10" fill="#444"/></marker></defs>
  <text x="660" y="326" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: SILBERSCHATZ-OS, cap. 9-10]</text>
</svg>
```

---

## D8 · Arquitecturas del núcleo

**Sección**: §1.3 — Arquitecturas del sistema operativo
**Propósito**: Contrastar monolítico, microkernel e híbrido por lo que va en modo núcleo.

```svg
<svg class="svd8" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 340" role="img" aria-label="Comparación de arquitecturas monolítica, microkernel e híbrida">
  <style>.svd8 .t{font:700 13px system-ui,sans-serif;fill:#0055a0}.svd8 .b{font:600 11px system-ui,sans-serif;fill:#fff}.svd8 .l{font:10px system-ui,sans-serif;fill:#444}.svd8 .u{fill:#6ea3d2}.svd8 .k{fill:#0055a0}</style>
  <text x="110" y="30" text-anchor="middle" class="t">Monolítico</text>
  <rect x="30" y="45" width="160" height="30" class="u"/><text x="110" y="65" text-anchor="middle" class="b">Aplicaciones</text>
  <rect x="30" y="80" width="160" height="120" class="k"/><text x="110" y="110" text-anchor="middle" class="b">Núcleo:</text>
  <text x="110" y="130" text-anchor="middle" class="b">procesos+memoria</text><text x="110" y="148" text-anchor="middle" class="b">+ficheros+drivers</text><text x="110" y="166" text-anchor="middle" class="b">+red</text>
  <text x="110" y="220" text-anchor="middle" class="l">Linux · rápido</text>

  <text x="350" y="30" text-anchor="middle" class="t">Microkernel</text>
  <rect x="270" y="45" width="160" height="30" class="u"/><text x="350" y="65" text-anchor="middle" class="b">Apps</text>
  <rect x="270" y="80" width="46" height="30" class="u"/><rect x="320" y="80" width="46" height="30" class="u"/><rect x="370" y="80" width="60" height="30" class="u"/>
  <text x="293" y="99" text-anchor="middle" class="b" style="font-size:9px">ficheros</text><text x="343" y="99" text-anchor="middle" class="b" style="font-size:9px">drivers</text><text x="400" y="99" text-anchor="middle" class="b" style="font-size:9px">red</text>
  <rect x="270" y="150" width="160" height="50" class="k"/><text x="350" y="180" text-anchor="middle" class="b">Micronúcleo (mínimo)</text>
  <text x="350" y="220" text-anchor="middle" class="l">MINIX/QNX · robusto</text>

  <text x="590" y="30" text-anchor="middle" class="t">Híbrido</text>
  <rect x="510" y="45" width="160" height="30" class="u"/><text x="590" y="65" text-anchor="middle" class="b">Apps + subsistemas</text>
  <rect x="510" y="80" width="160" height="120" class="k"/><text x="590" y="120" text-anchor="middle" class="b">Núcleo amplio</text><text x="590" y="140" text-anchor="middle" class="b">+ HAL</text>
  <text x="590" y="220" text-anchor="middle" class="l">Windows NT / macOS</text>
  <text x="30" y="270" class="l">Azul oscuro = modo núcleo · Azul claro = modo usuario</text>
  <text x="690" y="328" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: TANENBAUM-MOS, cap. 1]</text>
</svg>
```

---

## D9 · Arquitectura del núcleo Windows NT

**Sección**: §3.2 — El núcleo
**Propósito**: Capas de modo usuario y modo núcleo, con la HAL.

```svg
<svg class="svd9" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 340" role="img" aria-label="Arquitectura por capas del núcleo Windows NT">
  <style>.svd9 .t{font:700 12px system-ui,sans-serif;fill:#0055a0}.svd9 .b{font:600 12px system-ui,sans-serif;fill:#fff}.svd9 .l{font:11px system-ui,sans-serif;fill:#444}</style>
  <text x="50" y="40" class="t">Modo usuario</text>
  <rect x="50" y="50" width="560" height="40" rx="4" fill="#6ea3d2"/><text x="330" y="75" text-anchor="middle" class="b">Aplicaciones · Subsistema Win32 · Servicios</text>
  <text x="50" y="125" class="t">Modo núcleo</text>
  <rect x="50" y="135" width="560" height="36" rx="4" fill="#0055a0"/><text x="330" y="158" text-anchor="middle" class="b">Executive (gestores de procesos, memoria, E/S, seguridad)</text>
  <rect x="50" y="175" width="270" height="36" rx="4" fill="#003d73"/><text x="185" y="198" text-anchor="middle" class="b">Kernel (planificación, sincronización)</text>
  <rect x="340" y="175" width="270" height="36" rx="4" fill="#003d73"/><text x="475" y="198" text-anchor="middle" class="b">Drivers de dispositivo</text>
  <rect x="50" y="215" width="560" height="36" rx="4" fill="#e89822"/><text x="330" y="238" text-anchor="middle" class="b">HAL (Hardware Abstraction Layer)</text>
  <rect x="50" y="255" width="560" height="36" rx="4" fill="#2d3748"/><text x="330" y="278" text-anchor="middle" class="b">Hardware</text>
  <text x="650" y="328" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: WININTERNALS]</text>
</svg>
```

---

## D10 · Jerarquía de ficheros de Linux (FHS)

**Sección**: §4.4 — Sistemas de ficheros y jerarquía
**Propósito**: Mostrar la raíz única y los directorios principales del FHS.

```svg
<svg class="svd10" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 340" role="img" aria-label="Árbol de directorios de Linux según el FHS desde la raíz">
  <style>.svd10 .n{fill:#0055a0}.svd10 .b{font:700 12px monospace;fill:#fff}.svd10 .l{font:11px system-ui,sans-serif;fill:#444}</style>
  <rect x="300" y="40" width="60" height="32" rx="4" class="n"/><text x="330" y="62" text-anchor="middle" class="b">/</text>
  <g>
    <line x1="330" y1="72" x2="80" y2="120" stroke="#888"/><line x1="330" y1="72" x2="200" y2="120" stroke="#888"/><line x1="330" y1="72" x2="320" y2="120" stroke="#888"/><line x1="330" y1="72" x2="440" y2="120" stroke="#888"/><line x1="330" y1="72" x2="560" y2="120" stroke="#888"/>
  </g>
  <g font="700 12px monospace" fill="#fff">
    <rect x="45" y="120" width="70" height="30" rx="4" class="n"/><text x="80" y="140" text-anchor="middle">/bin</text>
    <rect x="160" y="120" width="80" height="30" rx="4" class="n"/><text x="200" y="140" text-anchor="middle">/etc</text>
    <rect x="280" y="120" width="80" height="30" rx="4" class="n"/><text x="320" y="140" text-anchor="middle">/home</text>
    <rect x="400" y="120" width="80" height="30" rx="4" class="n"/><text x="440" y="140" text-anchor="middle">/var</text>
    <rect x="520" y="120" width="80" height="30" rx="4" class="n"/><text x="560" y="140" text-anchor="middle">/dev</text>
  </g>
  <g class="l">
    <text x="80" y="172" text-anchor="middle">binarios</text>
    <text x="200" y="172" text-anchor="middle">configuración</text>
    <text x="320" y="172" text-anchor="middle">usuarios</text>
    <text x="440" y="172" text-anchor="middle">logs/datos</text>
    <text x="560" y="172" text-anchor="middle">dispositivos</text>
  </g>
  <text x="40" y="230" class="l">Raíz única: no hay letras de unidad (C:, D:). Los discos se MONTAN en directorios.</text>
  <text x="40" y="252" class="l">Otros: /proc y /sys (kernel), /tmp (temporales), /boot (arranque), /mnt y /media (montajes).</text>
  <text x="650" y="328" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: FHS 3.0]</text>
</svg>
```

---

## D11 · Arquitectura de Android

**Sección**: §5.2 — Android
**Propósito**: Capas desde el kernel Linux hasta las aplicaciones.

```svg
<svg class="svd11" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 360" role="img" aria-label="Arquitectura por capas de Android sobre el kernel Linux">
  <style>.svd11 .b{font:600 12px system-ui,sans-serif;fill:#fff}.svd11 .l{font:11px system-ui,sans-serif;fill:#444}</style>
  <rect x="80" y="40" width="500" height="40" rx="4" fill="#6ea3d2"/><text x="330" y="65" text-anchor="middle" class="b">Aplicaciones (Play Store)</text>
  <rect x="80" y="90" width="500" height="40" rx="4" fill="#3378b9"/><text x="330" y="115" text-anchor="middle" class="b">Framework de aplicaciones (servicios del sistema)</text>
  <rect x="80" y="140" width="240" height="40" rx="4" fill="#0055a0"/><text x="200" y="165" text-anchor="middle" class="b">Bibliotecas nativas (C/C++)</text>
  <rect x="340" y="140" width="240" height="40" rx="4" fill="#0055a0"/><text x="460" y="165" text-anchor="middle" class="b">ART (Android Runtime)</text>
  <rect x="80" y="190" width="500" height="36" rx="4" fill="#e89822"/><text x="330" y="213" text-anchor="middle" class="b">HAL (Hardware Abstraction Layer)</text>
  <rect x="80" y="236" width="500" height="40" rx="4" fill="#003d73"/><text x="330" y="261" text-anchor="middle" class="b">Kernel Linux (drivers, procesos, memoria, energía) · SELinux</text>
  <text x="80" y="305" class="l">Cada app: sandbox con UID propio · permisos en tiempo de ejecución · código abierto (AOSP)</text>
  <text x="650" y="348" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: AOSP · ANDROID-SEC]</text>
</svg>
```

---

## D12 · Android vs iOS

**Sección**: §5.4 — Comparativa
**Propósito**: Contraste de base, modelo y seguridad de los dos SO móviles.

```svg
<svg class="svd12" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 320" role="img" aria-label="Comparación entre Android e iOS">
  <style>.svd12 .t{font:700 14px system-ui,sans-serif;fill:#fff}.svd12 .h{font:700 12px system-ui,sans-serif;fill:#0055a0}.svd12 .c{font:12px system-ui,sans-serif;fill:#1a1a1a}</style>
  <rect x="40" y="40" width="290" height="240" rx="8" fill="#2d8659"/>
  <rect x="350" y="40" width="290" height="240" rx="8" fill="#003d73"/>
  <text x="185" y="70" text-anchor="middle" class="t">ANDROID</text>
  <text x="495" y="70" text-anchor="middle" class="t">iOS</text>
  <g fill="#fff" font="12px system-ui,sans-serif">
    <text x="60" y="110">Base: kernel Linux</text>
    <text x="60" y="140">Abierto (AOSP), multifabricante</text>
    <text x="60" y="170">Apps: Play + alternativas</text>
    <text x="60" y="200">Sandbox por UID</text>
    <text x="60" y="230">SELinux</text>
    <text x="60" y="260">Permisos en tiempo de ejecución</text>
    <text x="370" y="110">Base: Darwin/XNU (Mach+BSD)</text>
    <text x="370" y="140">Cerrado, solo hardware Apple</text>
    <text x="370" y="170">Apps: solo App Store</text>
    <text x="370" y="200">Sandbox + arranque seguro</text>
    <text x="370" y="230">Secure Enclave (biometría)</text>
    <text x="370" y="260">Permisos en tiempo de ejecución</text>
  </g>
  <text x="670" y="308" text-anchor="end" font="11px system-ui,sans-serif" fill="#666">[Fuente: AOSP · APPLE-PSEC]</text>
</svg>
```
