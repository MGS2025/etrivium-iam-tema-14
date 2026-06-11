# Tema 14 — Contenido Teórico

> **Título oficial**: Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.
>
> **Bloque**: Parte II — Técnico
> **Nivel**: C1 — Técnico Auxiliar TIC, Ayuntamiento de Madrid
> **Versión**: v1.0 — Pendiente validación
> **Fecha generación**: 2026-06-11
> **Fuentes**: Ver tema-14-fuentes.md · **Diagramas**: Ver tema-14-diagramas.md · **Cambios**: Ver tema-14-changelog.md
>
> *Extensión: ~6.100 palabras · 12 diagramas SVG embebidos · 4 tipos de callout transversales*

---

## Convenciones del documento

Este tema incluye cuatro tipos de **cajas callout** para facilitar el estudio:

> **[DATO CLAVE EXAMEN]** Información de alta densidad memorística, con alta probabilidad de aparecer en el test oficial.

> **[EJERCICIO RESUELTO]** Problema + solución paso a paso (planificación, memoria, comandos).

> **[EJEMPLO AYTO MADRID]** Aplicación real de la teoría al entorno municipal (parque informático, sede electrónica, puestos de usuario, servidores).

> **[REFERENCIA CRUZADA]** Enlace conceptual a otros temas del temario oficial.

Los comandos y términos técnicos se mantienen en su nomenclatura original (kernel, shell, syscall, PowerShell…). Las fuentes se referencian con etiquetas breves tipo `[SILBERSCHATZ-OS, cap. 3]` — el registro completo está en `tema-14-fuentes.md`.

---

## 1. Concepto y características del sistema operativo

### 1.1. Definición y funciones

Un **sistema operativo (SO)** es el conjunto de programas que **gestiona los recursos del hardware** y ofrece a las aplicaciones y a los usuarios una **interfaz** cómoda y segura para utilizarlos. Es la capa de software situada entre el hardware y las aplicaciones, y el primer programa que toma el control tras el arranque. [SILBERSCHATZ-OS, cap. 1]

Se describe desde dos puntos de vista complementarios [TANENBAUM-MOS, cap. 1]:
- **Máquina extendida (vista descendente)**: el SO oculta la complejidad del hardware y ofrece una "máquina virtual" más sencilla de programar. El programador escribe "abrir fichero", y no maneja sectores, cabezales ni controladores de disco.
- **Gestor de recursos (vista ascendente)**: el SO administra y reparte de forma ordenada los recursos (CPU, memoria, dispositivos) entre los procesos que compiten por ellos, evitando conflictos y garantizando un uso eficiente y justo.

Funciones principales del SO:
- **Gestión de procesos** (CPU): crear, planificar, sincronizar y terminar procesos.
- **Gestión de memoria**: asignar, proteger y liberar la memoria de cada proceso.
- **Gestión de entrada/salida**: controlar los dispositivos a través de los *drivers*.
- **Gestión de ficheros**: organizar la información persistente en disco (ver Tema 13).
- **Seguridad y protección**: autenticar a los usuarios y controlar el acceso a los recursos.
- **Interfaz de usuario**: ofrecer una línea de comandos (CLI) o un entorno gráfico (GUI).
- **Gestión de la comunicación y la red**: ofrecer servicios de red y comunicación entre procesos.

> **[DATO CLAVE EXAMEN]** El SO es **máquina extendida** (oculta el hardware, lo hace fácil de usar) y **gestor de recursos** (reparte CPU, memoria y dispositivos). Se sitúa entre las aplicaciones y el hardware.

**Modo núcleo y modo usuario.** El procesador distingue dos niveles de privilegio. En **modo núcleo (kernel)** se ejecuta el SO con acceso total al hardware y a todas las instrucciones. En **modo usuario**, restringido, se ejecutan las aplicaciones, que no pueden ejecutar instrucciones privilegiadas ni acceder directamente al hardware. Cuando una aplicación necesita un servicio del SO (leer un fichero, reservar memoria, crear un proceso) realiza una **llamada al sistema (system call o syscall)**, que provoca un cambio **controlado** a modo núcleo a través de una interrupción software (trap). Al terminar el servicio, el control vuelve a modo usuario. [STALLINGS-OS]

Este aislamiento es la base de la **protección**: una aplicación defectuosa o maliciosa no puede acceder directamente al hardware ni a la memoria de otro proceso ni del propio núcleo. El conjunto de syscalls forma la **API del sistema** (en POSIX: `open`, `read`, `write`, `fork`, `exec`…; en Windows, la Win32/Native API).

> **[DATO CLAVE EXAMEN]** La **llamada al sistema (syscall)** es el único mecanismo por el que una aplicación (modo usuario) solicita un servicio al núcleo (modo núcleo). El cambio de modo lo provoca un *trap* (interrupción software), no la propia aplicación directamente.

> **[REFERENCIA CRUZADA]** El modo de funcionamiento del procesador, los niveles de privilegio y los registros que los soportan se tratan en el Tema 11 (Arquitectura de ordenadores; componentes internos). La administración y el mantenimiento del SO ya instalado, en el Tema 27.

### 1.2. Características

- **Multitarea (multiprogramación)**: el SO mantiene varios procesos en memoria y alterna la CPU entre ellos, dando la sensación de simultaneidad incluso con una sola CPU. Puede ser **cooperativa** (cada proceso cede la CPU voluntariamente; un proceso colgado bloquea el sistema) o **apropiativa/preemptiva** (el SO retira la CPU mediante interrupciones del reloj; es la habitual en los SO modernos).
- **Multiusuario**: varios usuarios pueden trabajar a la vez (en sistemas servidor o de tiempo compartido), con sus permisos, ficheros y recursos separados y protegidos entre sí.
- **Multiproceso (multiprocesamiento)**: el SO aprovecha **varias CPU o núcleos físicos** para ejecutar procesos realmente **en paralelo** (SMP, multiprocesamiento simétrico).
- **Multihilo (multithreading)**: un mismo proceso ejecuta varios **hilos** concurrentes que comparten su memoria, lo que permite, por ejemplo, que una aplicación responda a la interfaz mientras calcula en segundo plano.

> **[DATO CLAVE EXAMEN]** No confundir: **multitarea** (varios procesos alternándose, aunque haya 1 sola CPU), **multiproceso** (varias CPU/núcleos físicos ejecutando en paralelo) y **multihilo** (varios hilos dentro de un mismo proceso compartiendo memoria). **Apropiativa** = el SO retira la CPU; **cooperativa** = el proceso la cede.

### 1.3. Arquitecturas del sistema operativo

La organización interna del núcleo admite varios modelos [TANENBAUM-MOS, cap. 1][SILBERSCHATZ-OS, cap. 2]:

- **Monolítica**: todo el SO (gestión de procesos, memoria, ficheros, drivers) se ejecuta en modo núcleo como un único gran programa con llamadas internas directas. Es **rápido**, pero difícil de mantener y poco robusto: un fallo en un driver puede caer todo el sistema. **Linux** es monolítico, aunque **modular** (carga y descarga módulos en caliente).
- **Microkernel (micronúcleo)**: el núcleo se reduce al mínimo imprescindible (planificación de CPU, gestión básica de memoria y comunicación entre procesos); el resto de servicios (ficheros, drivers, pila de red) se ejecutan en **modo usuario** como procesos independientes que se comunican por **paso de mensajes**. Más **robusto y seguro** (un servicio que falle no tumba el núcleo y puede reiniciarse), pero con más **sobrecarga** por la mensajería. Ejemplos: **MINIX**, **QNX**.
- **Híbrida**: combina un núcleo amplio (por rendimiento) con cierta modularidad y servicios en espacio de usuario. **Windows NT** y **macOS (XNU)** son híbridos.
- **Por capas**: el SO se estructura en niveles, cada uno apoyado solo en el inferior (modelo clásico THE de Dijkstra). Facilita el diseño, pero la rigidez de las capas penaliza el rendimiento.
- **Exokernel / máquinas virtuales**: enfoques que exponen el hardware de forma más directa o que ejecutan varios SO sobre un **hipervisor** (base de la virtualización).

> **[DATO CLAVE EXAMEN]** **Monolítico** (todo en el núcleo: Linux) vs **microkernel** (núcleo mínimo, servicios en modo usuario por mensajes: MINIX, QNX) vs **híbrido** (Windows NT, macOS). El microkernel es más robusto/seguro pero más lento por el paso de mensajes; el monolítico es más rápido pero menos aislado.

### 1.4. Tipologías de sistemas operativos

Según el tipo de procesamiento y uso [STALLINGS-OS]:
- **Por lotes (batch)**: ejecutan trabajos en serie sin interacción del usuario (históricos, procesos masivos).
- **De tiempo compartido (multiusuario interactivo)**: reparten la CPU entre usuarios interactivos mediante turnos cortos.
- **De tiempo real (RTOS)**: garantizan tiempos de respuesta **acotados**. **Estrictos (hard)**: el incumplimiento es crítico (control industrial, aviónica, frenado ABS). **Flexibles (soft)**: toleran pequeños retrasos (multimedia, streaming).
- **Distribuidos**: gestionan un conjunto de máquinas en red como si fueran un único sistema.
- **Empotrados (embedded)**: integrados en dispositivos específicos (routers, electrodomésticos, dispositivos IoT, automóviles), con recursos muy limitados.

### 1.5. Generaciones y evolución

- **1.ª generación (1945-1955)**: sin SO; programación directa en lenguaje máquina mediante paneles y tarjetas perforadas.
- **2.ª generación (1955-1965)**: sistemas **por lotes** con monitores residentes que encadenaban trabajos.
- **3.ª generación (1965-1980)**: **multiprogramación** y **tiempo compartido** (CTSS, MULTICS). Nace **UNIX** (1969, Thompson y Ritchie en Bell Labs).
- **4.ª generación (1980-…)**: ordenadores personales; SO con **interfaz gráfica** (MS-DOS 1981, Apple Macintosh 1984, Windows). Aparece **Linux** (1991, Linus Torvalds).
- **Actualidad**: SO **móviles** (iOS 2007, Android 2008), **virtualización**, **contenedores** (Docker, Kubernetes) y **computación en la nube**.

> **[REFERENCIA CRUZADA]** La virtualización de sistemas y de puestos de usuario se desarrolla en el Tema 28; los paradigmas de computación distribuida y los servicios en la nube (IaaS/PaaS/SaaS), en el Tema 31.

---

## 2. Componentes y elementos constitutivos

### 2.1. Gestor de procesos

Un **proceso** es un **programa en ejecución**, con su propio espacio de memoria (código, datos, pila y montículo), sus registros y su estado. El SO representa cada proceso mediante un **PCB (Process Control Block / Bloque de Control de Proceso)**, una estructura que guarda su identificador (PID), su estado, el contenido de sus registros, la información de planificación, de memoria y de los ficheros abiertos. [SILBERSCHATZ-OS, cap. 3]

Un **hilo (thread)** es un flujo de ejecución **dentro** de un proceso. Los hilos de un mismo proceso **comparten** su memoria y recursos, pero cada uno tiene su **propia pila y su contador de programa**. Crear un hilo es mucho más ligero que crear un proceso, y la comunicación entre hilos es inmediata (memoria compartida).

> **[DATO CLAVE EXAMEN]** **Proceso** = programa en ejecución con espacio de memoria propio y aislado, descrito por su **PCB**. **Hilo** = flujo dentro de un proceso que comparte su memoria. Crear/cambiar un hilo es más barato que crear/cambiar un proceso.

**Estados de un proceso** [SILBERSCHATZ-OS, cap. 3]:
- **Nuevo**: se está creando.
- **Listo (ready)**: preparado, esperando en la cola que el planificador le asigne la CPU.
- **En ejecución (running)**: usando la CPU (solo uno por núcleo a la vez).
- **Bloqueado/En espera (waiting)**: esperando un evento (fin de una E/S, un recurso, una señal).
- **Terminado (terminated)**: ha finalizado.

Transiciones clave: el planificador despacha un proceso de *listo* a *en ejecución*; una interrupción de reloj lo expulsa de *en ejecución* a *listo*; una solicitud de E/S lo pasa a *bloqueado*; al completarse la E/S vuelve a *listo*. El **cambio de contexto (context switch)** —guardar el PCB del proceso saliente y cargar el del entrante— tiene un coste que conviene minimizar.

**Planificación de la CPU (scheduling).** El **planificador (scheduler)** decide qué proceso de la cola de listos usa la CPU; el **despachador (dispatcher)** realiza el cambio de contexto. Algoritmos clásicos [SILBERSCHATZ-OS, cap. 5]:
- **FCFS (First Come First Served)**: por orden de llegada (no apropiativo). Simple, pero penaliza a los procesos cortos que llegan tras uno largo (**efecto convoy**).
- **SJF (Shortest Job First)**: primero el trabajo de **ráfaga más corta**. Óptimo en tiempo de espera medio, pero requiere estimar la duración; su versión apropiativa es **SRTF**.
- **Round-Robin (turno rotatorio)**: cada proceso recibe un **quantum** de tiempo fijo; al agotarlo, pasa al final de la cola de listos. Es la base del **tiempo compartido**. Un quantum muy pequeño dispara los cambios de contexto; uno muy grande lo acerca a FCFS.
- **Por prioridades**: se ejecuta el de mayor prioridad. Riesgo de **inanición (starvation)** de los de baja prioridad, mitigado con **envejecimiento (aging)** (subir la prioridad con el tiempo de espera).
- **Colas multinivel con realimentación**: varias colas con distinta prioridad y quantum; los procesos migran entre colas según su comportamiento. Es el modelo de los SO reales.

> **[EJERCICIO RESUELTO]** Round-Robin con quantum = 4 y tres procesos que llegan a la vez con ráfagas P1=8, P2=4, P3=9: el reparto es P1(4) → P2(4) → P3(4) → P1(4) → P3(4) → P3(1). P2 termina en t=8, P1 en t=16, P3 en t=21. Ningún proceso monopoliza la CPU: ese es el objetivo del turno rotatorio frente a FCFS.

**Comparativa de algoritmos de planificación:**

| Algoritmo | Apropiativo | Criterio | Ventaja | Inconveniente |
|---|---|---|---|---|
| FCFS | No | Orden de llegada | Simple, justo | Efecto convoy |
| SJF / SRTF | No / Sí | Ráfaga más corta | Mínimo tiempo de espera medio | Hay que estimar la ráfaga; inanición de los largos |
| Round-Robin | Sí | Quantum por turnos | Buen tiempo de respuesta interactivo | Muchos cambios de contexto si el quantum es bajo |
| Prioridades | Sí/No | Prioridad | Atiende lo urgente | Inanición (mitigada con aging) |
| Multinivel realimentada | Sí | Varias colas | Se adapta al comportamiento | Compleja de afinar |

Conviene distinguir **tres niveles de planificador**: el **planificador a largo plazo** (admisión de trabajos al sistema), el **de medio plazo** (suspende/reanuda procesos intercambiándolos a disco, *swapping*) y el **de corto plazo** (el *dispatcher*, que elige el proceso de la cola de listos en cada turno; es el que ejecutan los algoritmos anteriores). Métricas que se buscan optimizar: **uso de CPU**, **productividad (throughput)**, **tiempo de retorno**, **tiempo de espera** y **tiempo de respuesta**.

**Concurrencia y sincronización.** Cuando varios procesos o hilos acceden simultáneamente a recursos compartidos pueden producirse **condiciones de carrera** (el resultado depende del orden de ejecución). El SO ofrece mecanismos de sincronización para proteger las **secciones críticas**: **semáforos** (contadores con operaciones `wait`/`signal`), **mutex** (exclusión mutua binaria), **monitores** y **variables de condición**. Problemas clásicos: productor-consumidor, lectores-escritores y la cena de los filósofos. [SILBERSCHATZ-OS, cap. 6]

**Interbloqueo (deadlock).** Situación en la que un conjunto de procesos queda bloqueado **indefinidamente**, cada uno esperando un recurso que retiene otro del conjunto. Requiere las **cuatro condiciones de Coffman** simultáneamente: **exclusión mutua**, **retención y espera** (hold and wait), **no apropiación** y **espera circular**. Estrategias: **prevención** (negar alguna condición), **evitación** (algoritmo del banquero de Dijkstra, que solo concede recursos si el estado resultante es seguro), **detección y recuperación**, o **ignorarlo** (algoritmo del avestruz) y reiniciar, opción habitual en SO de propósito general. [TANENBAUM-MOS, cap. 6]

> **[DATO CLAVE EXAMEN]** Las **4 condiciones de Coffman** del interbloqueo: exclusión mutua, retención y espera, no apropiación y espera circular. **Romper cualquiera** de ellas evita el deadlock. El **algoritmo del banquero** (Dijkstra) es de **evitación**. No confundir interbloqueo (deadlock) con inanición (starvation, esperar indefinidamente por baja prioridad).

### 2.2. Gestor de memoria

El gestor de memoria asigna memoria a los procesos, la protege para que ninguno invada la de otro, y permite que muchos convivan aunque no quepan todos en la RAM. [SILBERSCHATZ-OS, cap. 9-10]

- **Memoria real (física)**: el proceso usa direcciones físicas directas. Técnicas históricas de **particiones fijas y variables**, que sufren **fragmentación** interna (espacio desperdiciado dentro de una partición) y externa (huecos libres no contiguos).
- **Memoria virtual**: cada proceso "ve" un espacio de direcciones **lógico** propio y mayor que la RAM física. La **MMU (Memory Management Unit)**, hardware del procesador, traduce en cada acceso la dirección lógica a física. Las partes no usadas se mantienen en disco (**swap / área de intercambio**) y se cargan **bajo demanda**. Ventajas: ejecutar programas mayores que la RAM, aislar y proteger los espacios de cada proceso, y compartir páginas comunes.

Dos técnicas de organización del espacio:
- **Paginación**: divide la memoria **lógica** en **páginas** y la **física** en **marcos (frames)** del **mismo tamaño** (típicamente 4 KB). Una **tabla de páginas** por proceso mapea cada página a su marco. Elimina la fragmentación externa (cualquier página va en cualquier marco). La **TLB (Translation Lookaside Buffer)** es una caché de traducciones que acelera el acceso.
- **Segmentación**: divide la memoria en **segmentos** de **tamaño variable** según la lógica del programa (código, datos, pila), lo que respeta la visión del programador, pero reintroduce fragmentación externa. Suele combinarse con paginación (segmentación paginada).

Cuando se accede a una página que no está en RAM se produce un **fallo de página (page fault)**: el SO la trae de disco y, si no hay marcos libres, elige una **víctima** a expulsar con un algoritmo de **reemplazo**: **óptimo** (teórico), **LRU (Least Recently Used)**, **FIFO** (sufre la anomalía de Belady) o aproximaciones (segunda oportunidad/reloj). Un exceso de fallos por falta de RAM provoca **hiperpaginación (thrashing)**: el sistema pasa más tiempo intercambiando páginas que ejecutando, y el rendimiento se desploma; se controla con el modelo del **conjunto de trabajo (working set)**.

> **[DATO CLAVE EXAMEN]** **Memoria virtual** = espacio lógico mayor que la RAM, con la **MMU** traduciendo direcciones y el disco (swap) como respaldo. **Paginación** = bloques de **tamaño fijo** (página↔marco), sin fragmentación externa; **segmentación** = bloques de **tamaño variable** según la lógica del programa. **Fallo de página** = la página solicitada no está en RAM. **Thrashing** = degradación por exceso de fallos al faltar memoria.

> **[EJERCICIO RESUELTO]** Con páginas de **4 KB** (4.096 bytes), la dirección lógica se divide en **número de página** (bits altos) y **desplazamiento** (12 bits bajos, porque 2¹² = 4.096). Para la dirección lógica 9.000: página = 9.000 / 4.096 = **2**, desplazamiento = 9.000 mod 4.096 = **808**. Si la tabla de páginas indica que la página 2 está en el marco 5, la dirección física es 5 × 4.096 + 808 = **21.288**. La MMU hace este cálculo en cada acceso, acelerado por la TLB.

**Paginación frente a segmentación:**

| Aspecto | Paginación | Segmentación |
|---|---|---|
| Tamaño de bloque | Fijo (página = marco) | Variable (según la lógica) |
| Fragmentación | Interna (poca) | Externa |
| Visión del programador | Lineal, transparente | Lógica (código, datos, pila) |
| Traducción | Nº página + desplazamiento | Nº segmento + desplazamiento (con base y límite) |

> **[REFERENCIA CRUZADA]** La jerarquía de memoria física (registros, caché, RAM, ROM) sobre la que se apoya esta gestión, y la propia MMU, se introducen en el Tema 11.

### 2.3. Gestor de entrada/salida y recursos hardware

El SO controla todos los dispositivos a través de los **controladores (drivers)**, módulos de software específicos que traducen las órdenes genéricas del SO al protocolo concreto de cada dispositivo, ofreciendo al resto del sistema una interfaz uniforme. [SILBERSCHATZ-OS, cap. 12][TANENBAUM-MOS, cap. 5]

Mecanismos clave:
- **Interrupciones**: el dispositivo **avisa** a la CPU cuando termina una operación, en lugar de que la CPU pregunte continuamente (**polling**, espera activa que desperdicia ciclos). La CPU atiende la interrupción ejecutando su **rutina de servicio (ISR)**.
- **DMA (Direct Memory Access)**: un controlador especializado transfiere bloques de datos entre el dispositivo y la memoria **sin** intervención continua de la CPU, que solo es avisada al terminar. Imprescindible para discos y red de alta velocidad.
- **Spooling**: para dispositivos compartidos y lentos (impresoras), el SO almacena los trabajos en una **cola en disco** y los sirve en orden, permitiendo que las aplicaciones no esperen.
- **Buffering y caché de disco**: amortiguan la diferencia de velocidad entre la CPU y los dispositivos, y reducen los accesos físicos.

### 2.4. Gestor de ficheros

El SO organiza la información persistente en **ficheros** y **directorios** sobre el almacenamiento, gestionando la asignación de espacio, los metadatos, el montaje de volúmenes y los permisos. Es uno de los componentes esenciales del SO, pero se desarrolla en profundidad en otro tema.

> **[REFERENCIA CRUZADA]** La organización de ficheros, los sistemas de ficheros (FAT, NTFS, ext4…), los métodos de asignación (contigua, enlazada, indexada con inodos) y los esquemas de permisos se desarrollan en el Tema 13 (Organización de ficheros; seguridad de la información).

### 2.5. Seguridad y actualizaciones

El SO es responsable de la **protección** (mecanismos internos: aislamiento de procesos, control de acceso a los recursos) y participa en la **seguridad** frente a amenazas externas. Elementos esenciales:
- **Autenticación** de usuarios: contraseña, biometría, token, doble factor.
- **Autorización / control de acceso**: permisos, ACL, roles; principio de **mínimo privilegio**.
- **Registro y auditoría (logging)**: trazas de los accesos y eventos del sistema.
- **Cifrado**: de ficheros y de disco completo.
- **Actualizaciones de seguridad (parcheado)**: corrección periódica de vulnerabilidades; el SO sin parchear es la principal vía de ataque.

En el sector público, el **Esquema Nacional de Seguridad** y las **guías CCN-STIC** del Centro Criptológico Nacional definen el **bastionado (hardening)** obligatorio de los sistemas operativos. [ENS-RD311][CCN-STIC]

> **[REFERENCIA CRUZADA]** Los conceptos de seguridad de los sistemas de información (amenazas, criptografía, firma digital) se desarrollan en el Tema 32; la administración, actualización y mantenimiento del SO ya en explotación, en el Tema 27.

### 2.6. Interfaz de usuario

El SO ofrece dos formas de interacción:
- **CLI (Command Line Interface)**: intérprete de comandos (**shell**). Potente, automatizable mediante *scripts*, ligera y reproducible; preferida en servidores y administración. Ejemplos: **Bash** (Linux), **PowerShell** (Windows).
- **GUI (Graphical User Interface)**: entorno gráfico con ventanas, iconos, menús y puntero (paradigma WIMP). Más accesible e intuitiva para el usuario final.

> **[DATO CLAVE EXAMEN]** **CLI** (línea de comandos: potente, scriptable, ligera, servidores) vs **GUI** (gráfica: accesible, usuario final). La **shell** es el intérprete de comandos: **Bash** en Linux, **PowerShell** (orientada a objetos) en Windows.

---

## 3. Sistemas Windows

### 3.1. Evolución e historia

Microsoft Windows pasó de ser un **entorno gráfico sobre MS-DOS** (Windows 1.0 en 1985; la serie 3.x) a un **sistema operativo completo**. Dos linajes confluyeron: la línea **doméstica** (95, 98, ME), aún apoyada en DOS, y la línea profesional **NT** (Windows NT, 1993), un SO nuevo de 32 bits con núcleo propio. Ambas se unificaron en **Windows XP** (2001). Hitos posteriores: **7** (2009), **8** (2012), **10** (2015) y **11** (2021). En el lado servidor, **Windows Server** (2003, 2008, 2012, 2016, 2019, 2022) es la base de la infraestructura corporativa, con **Active Directory** como pieza central. [WININTERNALS]

### 3.2. El núcleo (arquitectura NT)

Windows moderno se basa en el núcleo **NT**, de arquitectura **híbrida**: un núcleo amplio por rendimiento, pero con servicios modulares. Distingue **modo núcleo** —que contiene el **Executive** (gestores de procesos, memoria, E/S, seguridad), el **Kernel** (planificación y sincronización de bajo nivel), los **drivers** y la **HAL**— y **modo usuario** —procesos del sistema, subsistemas de entorno (Win32), servicios y aplicaciones—. La **HAL (Hardware Abstraction Layer)** aísla el núcleo de las particularidades del hardware concreto, lo que facilita la portabilidad entre plataformas. La configuración del sistema se centraliza en el **Registro de Windows** (base de datos jerárquica). [WININTERNALS]

> **[DATO CLAVE EXAMEN]** El núcleo de Windows (**NT**) es **híbrido**; separa modo núcleo (Executive, Kernel, HAL, drivers) y modo usuario (subsistemas, servicios, apps). La **HAL** abstrae el hardware. La configuración vive en el **Registro**. No es un microkernel puro ni un monolítico puro.

### 3.3. PowerShell y línea de comandos

Windows ofrece la consola clásica (`cmd`) y, sobre todo, **PowerShell**: una shell y lenguaje de *scripting* orientado a **objetos** (no a texto plano como las shells Unix), construido sobre .NET. Sus comandos son **cmdlets** con la forma `Verbo-Nombre` (`Get-Process`, `Set-Service`, `Get-ChildItem`), y al encadenarlos por tubería se pasan **objetos** (con sus propiedades), no cadenas de texto. Es la herramienta estándar de automatización y administración de Windows, también en servidores. [MS-PWSH]

### 3.4. Sistema de ficheros

El sistema de ficheros nativo es **NTFS** (journaling, ACL granulares, compresión, cifrado **EFS**, cuotas, enlaces, instantáneas). Para escenarios de gran volumen y resiliencia existe **ReFS (Resilient File System)**, con integridad por checksums. **FAT32/exFAT** se reservan para compatibilidad y soportes extraíbles. [MS-NTFS]

> **[REFERENCIA CRUZADA]** El detalle interno de NTFS, ext4 y demás sistemas de ficheros, el journaling y los permisos/ACL se desarrolla en el Tema 13.

### 3.5. Interfaz gráfica

Windows **integra de forma nativa** su entorno gráfico (escritorio, menú Inicio, barra de tareas, explorador de archivos), gestionado por subsistemas del propio SO. A diferencia de Linux, la GUI **no es separable ni opcional**: forma parte indisociable del sistema (salvo ediciones específicas como Server Core, orientadas a línea de comandos).

### 3.6. Seguridad y actualizaciones

- **UAC (User Account Control)**: solicita confirmación explícita para las acciones que requieren privilegios de administrador, aplicando el mínimo privilegio.
- **Microsoft Defender**: antivirus y antimalware integrado.
- **BitLocker**: cifrado de disco completo (apoyado en el chip **TPM**).
- **Windows Update**: distribución de parches; en entornos corporativos se centraliza con **WSUS** o **Microsoft Intune**.
- **Active Directory (AD)**: servicio de **directorio** que centraliza, en un **dominio**, la autenticación (protocolo **Kerberos**), los usuarios, los equipos y las **políticas de grupo (GPO)** que aplican configuración y seguridad de forma uniforme a miles de puestos. [MS-AD][MS-WINSEC]

> **[EJEMPLO AYTO MADRID]** El parque de puestos de trabajo del Ayuntamiento se administra típicamente con un **dominio Active Directory**: la autenticación de cada empleado, los permisos sobre las carpetas compartidas y la configuración de seguridad (bloqueo de pantalla, cifrado BitLocker, ventana de actualizaciones, restricción de software) se aplican de forma centralizada mediante **GPO**, siguiendo las guías **CCN-STIC** de bastionado.

### 3.7. Procesos, servicios y arranque

Windows ejecuta **procesos** (`.exe`) y, en segundo plano, **servicios** (procesos sin interfaz que arrancan con el sistema: spooler de impresión, actualizaciones, etc.), gestionados por el **Administrador de Control de Servicios**. El arranque moderno parte de **UEFI** → cargador `bootmgr`/`winload` → núcleo NT → sesión de usuario. Herramientas de administración: Administrador de tareas, `services.msc`, el **Registro** (`regedit`) y el **Visor de eventos** para la auditoría.

> **[REFERENCIA CRUZADA]** El firmware **UEFI** y el arranque seguro (Secure Boot) sobre el que se apoya este proceso se tratan en el Tema 11.

### 3.8. Ediciones y distribución

Windows se ofrece en **ediciones** según el uso: **Home, Pro y Enterprise** (cliente), y **Windows Server** en ediciones Standard y Datacenter. Es **software propietario** con licencia de pago (por equipo, o por usuario/dispositivo mediante CAL en servidor). La edición **Server Core** prescinde de la GUI completa para reducir recursos y superficie de ataque en servidores.

---

## 4. Sistemas Unix y Linux

### 4.1. Historia de UNIX y el estándar POSIX

**UNIX** nació en 1969 en los **Bell Labs** (Ken Thompson, Dennis Ritchie). Su reescritura en lenguaje **C** (1973) lo hizo **portable** entre máquinas, algo decisivo para su difusión en universidades y empresas. De UNIX derivan dos grandes familias: **System V** (AT&T) y **BSD** (Berkeley). Ante la proliferación de "Unix" incompatibles surgió el estándar **POSIX** (IEEE 1003), que normaliza la **API del sistema**, la **shell** y las **utilidades**, garantizando que el software portátil funcione en cualquier sistema conforme. [POSIX]

**GNU y Linux.** En 1983, Richard Stallman inicia el proyecto **GNU** ("GNU's Not Unix"), un sistema Unix **libre** con la licencia **GPL**, del que solo faltaba un núcleo maduro. En **1991, Linus Torvalds** publica el **núcleo Linux**. La combinación del núcleo Linux con las herramientas GNU dio lugar a **GNU/Linux**, un sistema operativo libre y completo. [LOVE-LKD][GPL]

> **[DATO CLAVE EXAMEN]** **UNIX**: 1969, Bell Labs (Thompson y Ritchie), reescrito en **C** en 1973 (lo hizo portable). **POSIX**: norma **IEEE 1003** de portabilidad entre sistemas Unix. **Linux**: Linus Torvalds publica el **núcleo** en **1991**; combinado con las herramientas **GNU** (Stallman, licencia GPL) forma **GNU/Linux**. Linux, en rigor, es solo el **núcleo**.

### 4.2. El kernel Linux

El núcleo de Linux es **monolítico pero modular**: todos los servicios principales (procesos, memoria, red, sistemas de ficheros) se ejecutan en modo núcleo por rendimiento, pero pueden cargarse y descargarse **módulos** en caliente (drivers, sistemas de ficheros) sin reiniciar. Una pieza clave es el **VFS (Virtual File System)**, que ofrece una **interfaz común** a los muy distintos sistemas de ficheros (ext4, XFS, Btrfs, NFS), de modo que las aplicaciones los usan de forma uniforme. El arranque y la gestión de servicios modernos se apoyan en **systemd** (el `init` actual de la mayoría de distribuciones). [LOVE-LKD][KERNEL-DOC]

> **[DATO CLAVE EXAMEN]** El kernel Linux es **monolítico modular**: núcleo único en modo privilegiado, con **módulos cargables en caliente**. El **VFS** ofrece una interfaz única para ext4, XFS, etc. El gestor de arranque y servicios habitual es **systemd**.

### 4.3. La shell y la línea de comandos

La **shell** es el intérprete de comandos; la más extendida es **Bash** (Bourne Again SHell). Sobre los principios de Unix —"**todo es un fichero**", y "programas pequeños que hacen una cosa bien y se combinan"— se construye una administración muy potente mediante **tuberías (pipes `|`)**, **redirecciones** (`>`, `<`) y *scripts*. [GNU-BASH]

> **[EJERCICIO RESUELTO]** El comando `ps aux | grep apache | wc -l` encadena tres programas con tuberías: `ps aux` lista todos los procesos, `grep apache` filtra los que contienen "apache" y `wc -l` cuenta las líneas resultantes → número de procesos de Apache en ejecución. Esta composición de herramientas simples es la esencia de la filosofía Unix.

Comandos habituales de administración: `ls`, `cd`, `cp`, `mv`, `rm` (ficheros); `chmod`, `chown` (permisos); `ps`, `top`, `kill` (procesos); `df`, `du`, `mount` (almacenamiento); `apt`/`dnf` (paquetes); `systemctl` (servicios); `man` (ayuda).

**Arranque y servicios con systemd.** El primer proceso del sistema (PID 1) es **systemd**, que sustituyó al `init` tradicional de System V (con sus *runlevels* 0-6). systemd gestiona los servicios como **units** y agrupa estados en **targets** (p. ej. `multi-user.target` ≈ modo consola multiusuario, `graphical.target` ≈ con entorno gráfico). Se administra con `systemctl start/stop/enable/status <servicio>` y los registros con `journalctl`.

> **[DATO CLAVE EXAMEN]** En Linux moderno el proceso **PID 1** es **systemd** (sustituye al `init` System V y sus *runlevels*). Gestiona servicios (*units*) y estados del sistema (*targets*); se controla con `systemctl`. La shell sigue la filosofía "todo es un fichero" y compone programas con tuberías.

### 4.4. Sistemas de ficheros y jerarquía (FHS)

Linux usa principalmente **ext4** (con journaling), y también **XFS** (alto rendimiento en servidores) y **Btrfs/ZFS** (copy-on-write, snapshots, checksums). La organización de directorios sigue el **FHS (Filesystem Hierarchy Standard)**, con una **raíz única `/`** de la que cuelga todo (no hay letras de unidad: los discos se **montan** en directorios):
- `/` raíz · `/bin`, `/usr/bin` binarios · `/etc` configuración · `/home` carpetas de usuarios · `/var` datos variables (logs, colas) · `/tmp` temporales · `/dev` dispositivos · `/proc` y `/sys` información del kernel en tiempo real · `/mnt`, `/media` puntos de montaje · `/boot` arranque. [FHS]

> **[DATO CLAVE EXAMEN]** En Linux todo cuelga de una **raíz única `/`** (sin letras de unidad C:, D:…); los discos y particiones se **montan** en directorios. El **FHS** estandariza la jerarquía: `/etc` (configuración), `/home` (usuarios), `/var` (logs y datos variables), `/bin` (binarios), `/dev` (dispositivos), `/proc` (kernel).

### 4.5. Interfaces gráficas

A diferencia de Windows, la GUI de Linux es **modular y opcional**: se compone de un **servidor gráfico** (**X11/X.Org** o el más moderno **Wayland**) más un **entorno de escritorio** (GNOME, KDE Plasma, XFCE…). Un servidor puede funcionar perfectamente **sin entorno gráfico** (solo CLI), lo que ahorra recursos y reduce la superficie de ataque. [WAYLAND-DOC]

### 4.6. Seguridad y actualizaciones

- **Modelo de permisos POSIX** (usuario/grupo/otros, `rwx`) y **ACL**; el superusuario es **root** (UID 0).
- **sudo**: ejecuta comandos puntuales con privilegios elevados de forma **controlada y auditada**, en lugar de trabajar permanentemente como root (principio de mínimo privilegio).
- **MAC (Control de Acceso Obligatorio)**: **SELinux** (Red Hat) y **AppArmor** (Debian/Ubuntu) refuerzan el control de acceso por encima de los permisos discrecionales.
- **Gestores de paquetes**: actualizan el sistema desde **repositorios firmados**: **APT/dpkg** (Debian/Ubuntu) y **DNF/RPM** (Red Hat/Fedora). Centralizan la instalación y el parcheado.

> **[REFERENCIA CRUZADA]** El detalle del esquema de permisos POSIX (`rwx`, notación octal, bits setuid/setgid/sticky) y las ACL se desarrolla en el Tema 13 (seguridad de la información).

### 4.7. Distribuciones y software libre

Una **distribución** empaqueta el kernel Linux, las herramientas GNU, un gestor de paquetes, un instalador y software seleccionado, con su propia política de versiones y soporte. Familias principales: **Debian** (y su derivada **Ubuntu**, con APT), **Red Hat/RHEL** (y **Fedora/Rocky/Alma**, con RPM/DNF), **SUSE** y **Arch**. El **software libre** (GPL y licencias afines) garantiza las cuatro libertades —usar, estudiar, modificar y distribuir— y encaja con el principio de **estándares abiertos** y reutilización del sector público. [GPL][ENI-RD4-2010]

> **[EJEMPLO AYTO MADRID]** En los servidores de la Administración es habitual emplear distribuciones **Linux empresariales** (Debian, Ubuntu Server, RHEL) por su estabilidad, seguridad, ausencia de coste de licencia y alineamiento con la política de **fuentes abiertas** del sector público. Conviven con servidores Windows según la aplicación y el proveedor del software.

---

## 5. Sistemas operativos para dispositivos móviles

### 5.1. Factores diferenciadores

Los SO móviles se diseñan bajo restricciones específicas frente a los de escritorio [TANENBAUM-MOS, cap. 10]:
- **Energía**: la duración de la batería es crítica; el SO gestiona de forma agresiva la suspensión de aplicaciones, el escalado de frecuencia y el consumo.
- **Recursos limitados**: menos RAM y CPU que un equipo de escritorio; gestión de memoria muy ajustada, con cierre automático de apps en segundo plano cuando falta memoria.
- **Interfaz táctil** y **sensores** integrados (GPS, acelerómetro, giroscopio, cámara, NFC, lector de huella/rostro).
- **Conectividad** permanente (datos móviles, Wi-Fi, Bluetooth) y modelo centralizado de **tienda de aplicaciones (app store)**.
- **Seguridad por aislamiento (sandboxing)**: cada aplicación se ejecuta **aislada**, con acceso solo a sus propios datos y a los **permisos** que el usuario le concede explícitamente.

> **[DATO CLAVE EXAMEN]** Los dos grandes SO móviles: **Android** (Google, basado en el **kernel Linux**) e **iOS** (Apple, basado en **Darwin/Unix-BSD**). Ambos aíslan cada app en un **sandbox** y aplican **permisos por aplicación**; priorizan la **energía** y operan con recursos limitados.

### 5.2. Android

**Android** (Google, 2008) se construye sobre el **kernel Linux**. Su arquitectura por capas, de abajo arriba, comprende: el **kernel Linux** (drivers, gestión de procesos, memoria y energía); la **HAL** y las **bibliotecas nativas** (C/C++); el entorno de ejecución **ART (Android Runtime)**, que ejecuta las apps; el **framework de aplicaciones** (servicios del sistema: actividades, notificaciones, localización); y las **aplicaciones**. Cada app se ejecuta **aislada**, con su propio **UID** de Linux, y desde Android 6 los **permisos** sensibles (ubicación, cámara, micrófono, contactos) se conceden **en tiempo de ejecución** y son revocables. El refuerzo de seguridad obligatorio se realiza con **SELinux**. Es de **código abierto** (**AOSP**) y lo adaptan numerosos fabricantes. [AOSP][ANDROID-SEC]

### 5.3. iOS

**iOS** (Apple, 2007) se basa en **Darwin**, el núcleo Unix de Apple, cuyo corazón es **XNU** (híbrido: micronúcleo **Mach** + componentes **BSD**), compartido con macOS. Es un sistema **cerrado/propietario**, con control estricto del hardware y de la única vía de instalación, el **App Store**. Su seguridad se apoya en el **sandboxing** de cada app, el **cifrado** del dispositivo por defecto, el **arranque seguro** encadenado y el **Secure Enclave**, un coprocesador aislado que custodia las claves y los datos biométricos (Touch ID / Face ID). [APPLE-PSEC][APPLE-DARWIN]

> **[DATO CLAVE EXAMEN]** **Android**: kernel **Linux**, abierto (AOSP), cada app con **UID** propio en sandbox, permisos **en tiempo de ejecución**, MAC con **SELinux**. **iOS**: núcleo **Darwin/XNU** (Mach + BSD), **cerrado/propietario**, sandboxing, **Secure Enclave** para credenciales y biometría. Ambos derivan de Unix por vías distintas.

### 5.4. Comparativa y gestión de dispositivos móviles (MDM)

| Aspecto | Android | iOS |
|---|---|---|
| Base | Kernel Linux | Darwin/XNU (Mach + BSD) |
| Modelo | Abierto (AOSP), multifabricante | Cerrado, solo hardware Apple |
| Apps | Google Play + tiendas alternativas | Solo App Store |
| Permisos | En tiempo de ejecución, revocables | En tiempo de ejecución |
| Seguridad reforzada | SELinux, sandbox por UID | Sandbox, Secure Enclave, arranque seguro |

En el entorno corporativo, los móviles y tabletas se administran de forma centralizada con soluciones **MDM (Mobile Device Management)** / EMM: inscripción de dispositivos, aplicación de políticas de seguridad (cifrado obligatorio, PIN, restricciones), distribución de aplicaciones, separación del **perfil corporativo** del personal y **borrado remoto**.

> **[EJEMPLO AYTO MADRID]** Los dispositivos móviles corporativos del Ayuntamiento (tabletas de inspección de la vía pública, móviles de servicios) se gestionan con una plataforma **MDM**: permite forzar el cifrado y el bloqueo, distribuir y actualizar las apps municipales, separar lo corporativo de lo personal y **borrar remotamente** un terminal perdido o robado para proteger los datos, en cumplimiento del ENS y de la normativa de protección de datos.

---

## Resumen final

Este tema describe el **sistema operativo** como la capa que convierte el hardware en una máquina utilizable, segura y compartida, en cinco planos:

1. **Concepto y características** — el SO como **máquina extendida** y **gestor de recursos**, con la separación **modo núcleo/usuario** y la **syscall** como frontera; multitarea/multiproceso/multihilo; **arquitecturas** (monolítica, microkernel, híbrida, capas) y **tipologías** (lotes, tiempo compartido, tiempo real, distribuido, empotrado).
2. **Componentes** — gestor de **procesos** (PCB, estados, planificación, concurrencia, interbloqueo de Coffman), de **memoria** (virtual, paginación, segmentación, fallo de página, thrashing), de **E/S** (drivers, interrupciones, DMA, spooling), de **ficheros**, **seguridad** e **interfaz** (CLI/GUI).
3. **Windows** — núcleo **NT híbrido**, HAL, Registro, **PowerShell**, **NTFS**, **Active Directory** y un ecosistema **propietario** centralizado.
4. **Unix/Linux** — **UNIX/POSIX**, kernel **monolítico modular** con VFS y systemd, shell **Bash**, **FHS** con raíz única, **sudo**/SELinux y software **libre** en múltiples distribuciones.
5. **Móviles** — **Android** (sobre kernel Linux, abierto) e **iOS** (sobre Darwin/Unix, cerrado), con **sandboxing**, permisos por aplicación, **Secure Enclave** y gestión corporativa **MDM**.

La idea transversal para el C1: el SO **media entre las aplicaciones y el hardware**, repartiendo CPU, memoria y dispositivos con **eficiencia, aislamiento y seguridad**; y en la Administración, su configuración debe ajustarse a los requisitos de **seguridad (ENS, guías CCN-STIC)** y al uso de **estándares abiertos (ENI)**.
