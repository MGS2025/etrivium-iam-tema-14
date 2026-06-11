# Tema 14 — Test de Autoevaluación

> **Título**: Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.
> **Formato**: 60 preguntas tipo test A/B/C (formato oficial oposición)
> **Nivel**: C1 — Técnico Auxiliar TIC, Ayuntamiento de Madrid
> **Versión**: v1.0 — Pendiente validación
> **Fecha**: 2026-06-11
> **Fuentes**: ver tema-14-fuentes.md

---

## Instrucciones

- Cada pregunta tiene **3 opciones** (A, B, C). Solo una es correcta.
- Penalización en examen real: respuesta incorrecta descuenta **1/3** del valor de una correcta.
- Tiempo orientativo: 1 minuto por pregunta.
- Distribución: Concepto y características (P1-P12), Componentes (P13-P30), Windows (P31-P42), Unix/Linux (P43-P52), Móviles (P53-P60).

---

### Pregunta 1

**Las dos visiones complementarias de un sistema operativo son:**

A) Compilador y enlazador
B) Máquina extendida y gestor de recursos
C) Hardware y firmware

<details><summary>Respuesta</summary>

**Correcta: B) Máquina extendida y gestor de recursos** El SO es **máquina extendida** (oculta el hardware) y **gestor de recursos** (reparte CPU, memoria y dispositivos).

*Referencia: §1.1 [SILBERSCHATZ-OS]*
</details>

---

### Pregunta 2

**El mecanismo por el que una aplicación en modo usuario solicita un servicio al núcleo es:**

A) La interrupción de reloj
B) El cambio de contexto
C) La llamada al sistema (syscall)

<details><summary>Respuesta</summary>

**Correcta: C) La llamada al sistema (syscall)** La **syscall** provoca un cambio controlado (trap) de modo usuario a modo núcleo para solicitar un servicio.

*Referencia: §1.1 [STALLINGS-OS]*
</details>

---

### Pregunta 3

**¿Qué se ejecuta en modo núcleo (privilegiado)?**

A) Solo las aplicaciones de usuario
B) Únicamente el navegador web
C) El sistema operativo, con acceso total al hardware

<details><summary>Respuesta</summary>

**Correcta: C) El sistema operativo, con acceso total al hardware** El SO se ejecuta en **modo núcleo** con acceso total; las aplicaciones, en modo usuario restringido.

*Referencia: §1.1*
</details>

---

### Pregunta 4

**La multitarea apropiativa (preemptiva) se caracteriza por:**

A) El SO retira la CPU al proceso mediante interrupciones de reloj
B) Cada proceso cede la CPU voluntariamente
C) Solo puede ejecutarse un proceso a la vez en todo el sistema

<details><summary>Respuesta</summary>

**Correcta: A) El SO retira la CPU al proceso mediante interrupciones de reloj** En la apropiativa, **el SO retira la CPU**; en la cooperativa, el proceso la cede voluntariamente (un proceso colgado bloquearía el sistema).

*Referencia: §1.2*
</details>

---

### Pregunta 5

**¿Cuál de estos conceptos implica varias CPU o núcleos físicos ejecutando en paralelo?**

A) Multitarea
B) Multiproceso
C) Multihilo

<details><summary>Respuesta</summary>

**Correcta: B) Multiproceso** **Multiproceso** = varias CPU/núcleos en paralelo. Multitarea = procesos alternándose (aunque haya 1 CPU); multihilo = hilos dentro de un proceso.

*Referencia: §1.2*
</details>

---

### Pregunta 6

**Una arquitectura de SO en la que el núcleo es mínimo y los servicios (ficheros, drivers) corren en modo usuario es:**

A) Monolítica
B) Por lotes
C) Microkernel

<details><summary>Respuesta</summary>

**Correcta: C) Microkernel** El **microkernel** reduce el núcleo al mínimo y ejecuta los servicios en modo usuario (más robusto, más lento por mensajería). Ej.: MINIX, QNX.

*Referencia: §1.3 [TANENBAUM-MOS]*
</details>

---

### Pregunta 7

**El núcleo de Linux es:**

A) Microkernel puro
B) Monolítico modular
C) Sin núcleo

<details><summary>Respuesta</summary>

**Correcta: B) Monolítico modular** Linux es **monolítico** (todo en el núcleo, rápido) pero **modular** (carga módulos en caliente).

*Referencia: §1.3, §4.2*
</details>

---

### Pregunta 8

**¿Qué arquitectura de núcleo usan Windows NT y macOS?**

A) Microkernel puro
B) Por capas estricta
C) Híbrida

<details><summary>Respuesta</summary>

**Correcta: C) Híbrida** Ambos son **híbridos**: combinan un núcleo amplio con cierta modularidad y servicios en espacio de usuario.

*Referencia: §1.3, §3.2*
</details>

---

### Pregunta 9

**Un sistema operativo de tiempo real estricto (hard) se caracteriza por:**

A) Ejecutar trabajos en serie sin interacción
B) Garantizar tiempos de respuesta acotados, críticos si se incumplen
C) Repartir la CPU entre muchos usuarios interactivos

<details><summary>Respuesta</summary>

**Correcta: B) Garantizar tiempos de respuesta acotados, críticos si se incumplen** El RTOS **hard** garantiza plazos cuyo incumplimiento es crítico (aviónica, control industrial). El soft tolera pequeños retrasos.

*Referencia: §1.4*
</details>

---

### Pregunta 10

**¿En qué año y por quién se publicó el núcleo Linux?**

A) 1969, por Ken Thompson
B) 1991, por Linus Torvalds
C) 1983, por Richard Stallman

<details><summary>Respuesta</summary>

**Correcta: B) 1991, por Linus Torvalds** Linus Torvalds publicó el **núcleo Linux en 1991**. Thompson/Ritchie crearon UNIX (1969); Stallman, el proyecto GNU (1983).

*Referencia: §1.5, §4.1*
</details>

---

### Pregunta 11

**¿Cuándo nació UNIX y qué lo hizo portable?**

A) 1969 en Bell Labs; su reescritura en lenguaje C
B) 1991; su licencia GPL
C) 2007; su interfaz táctil

<details><summary>Respuesta</summary>

**Correcta: A) 1969 en Bell Labs; su reescritura en lenguaje C** UNIX nació en **1969 (Bell Labs)**; su reescritura en **C** (1973) lo hizo portable.

*Referencia: §1.5, §4.1*
</details>

---

### Pregunta 12

**La interfaz de línea de comandos (CLI) frente a la gráfica (GUI):**

A) Es potente, ligera y automatizable mediante scripts
B) Es menos potente y no automatizable
C) Solo existe en sistemas móviles

<details><summary>Respuesta</summary>

**Correcta: A) Es potente, ligera y automatizable mediante scripts** La **CLI** es potente, ligera y *scriptable* (preferida en servidores). La **GUI** es más accesible para el usuario final.

*Referencia: §2.6*
</details>

---

### Pregunta 13

**La diferencia esencial entre un proceso y un hilo es:**

A) El hilo siempre es más lento que el proceso
B) No hay diferencia, son sinónimos
C) El proceso tiene espacio de memoria propio; los hilos de un proceso comparten su memoria

<details><summary>Respuesta</summary>

**Correcta: C) El proceso tiene espacio de memoria propio; los hilos de un proceso comparten su memoria** El **proceso** tiene memoria propia y aislada; los **hilos** de un proceso comparten su memoria (cada uno con su pila). Crear un hilo es más barato.

*Referencia: §2.1*
</details>

---

### Pregunta 14

**La estructura donde el SO guarda el estado, los registros y los recursos de un proceso es:**

A) La tabla de páginas
B) El PCB (Bloque de Control de Proceso)
C) El cargador de arranque

<details><summary>Respuesta</summary>

**Correcta: B) El PCB (Bloque de Control de Proceso)** El **PCB (Process Control Block)** describe cada proceso: PID, estado, registros, info de planificación, memoria y ficheros abiertos.

*Referencia: §2.1 [SILBERSCHATZ-OS]*
</details>

---

### Pregunta 15

**Cuando un proceso solicita una operación de E/S, pasa al estado:**

A) Listo
B) Bloqueado
C) En ejecución

<details><summary>Respuesta</summary>

**Correcta: B) Bloqueado** Al esperar un evento (E/S, recurso) el proceso pasa a **bloqueado**; cuando la E/S termina vuelve a **listo**.

*Referencia: §2.1*
</details>

---

### Pregunta 16

**El algoritmo de planificación que asigna a cada proceso un quantum y lo pasa al final de la cola al agotarlo es:**

A) Round-Robin
B) FCFS
C) SJF

<details><summary>Respuesta</summary>

**Correcta: A) Round-Robin** **Round-Robin** reparte la CPU por turnos (quantum); es la base del tiempo compartido.

*Referencia: §2.1 [SILBERSCHATZ-OS]*
</details>

---

### Pregunta 17

**El "efecto convoy" (procesos cortos esperando tras uno largo) es típico del algoritmo:**

A) Round-Robin
B) Colas multinivel
C) FCFS (orden de llegada)

<details><summary>Respuesta</summary>

**Correcta: C) FCFS (orden de llegada)** **FCFS** (First Come First Served) penaliza a los procesos cortos que llegan tras uno largo: efecto convoy.

*Referencia: §2.1*
</details>

---

### Pregunta 18

**La inanición (starvation) de los procesos de baja prioridad se mitiga con:**

A) El efecto convoy
B) El envejecimiento (aging)
C) El thrashing

<details><summary>Respuesta</summary>

**Correcta: B) El envejecimiento (aging)** El **envejecimiento (aging)** sube la prioridad de un proceso conforme espera, evitando la inanición.

*Referencia: §2.1*
</details>

---

### Pregunta 19

**¿Cuántas condiciones de Coffman deben darse simultáneamente para que haya interbloqueo?**

A) Dos
B) Cuatro
C) Seis

<details><summary>Respuesta</summary>

**Correcta: B) Cuatro** Las **4 condiciones de Coffman**: exclusión mutua, retención y espera, no apropiación y espera circular. Romper cualquiera evita el deadlock.

*Referencia: §2.1 [TANENBAUM-MOS]*
</details>

---

### Pregunta 20

**El algoritmo del banquero (Dijkstra) es una estrategia de:**

A) Planificación de CPU
B) Reemplazo de páginas
C) Evitación del interbloqueo

<details><summary>Respuesta</summary>

**Correcta: C) Evitación del interbloqueo** El **algoritmo del banquero** es de **evitación**: solo concede recursos si el estado resultante es seguro.

*Referencia: §2.1*
</details>

---

### Pregunta 21

**La memoria virtual permite que:**

A) Un proceso use solo la RAM física disponible
B) Cada proceso disponga de un espacio lógico mayor que la RAM, con disco como respaldo
C) Se elimine por completo el uso de disco

<details><summary>Respuesta</summary>

**Correcta: B) Cada proceso disponga de un espacio lógico mayor que la RAM, con disco como respaldo** La **memoria virtual** da a cada proceso un espacio lógico mayor que la RAM; la MMU traduce direcciones y el disco (swap) actúa de respaldo.

*Referencia: §2.2 [SILBERSCHATZ-OS]*
</details>

---

### Pregunta 22

**En la paginación, las páginas y los marcos tienen:**

A) Tamaño variable según la lógica del programa
B) Tamaño siempre de 1 byte
C) Tamaño fijo e igual

<details><summary>Respuesta</summary>

**Correcta: C) Tamaño fijo e igual** En **paginación** página y marco son de **tamaño fijo** (p. ej. 4 KB), lo que elimina la fragmentación externa. La segmentación usa bloques de tamaño variable.

*Referencia: §2.2*
</details>

---

### Pregunta 23

**El componente hardware que traduce direcciones lógicas a físicas es:**

A) La MMU (Memory Management Unit)
B) La ALU
C) El spooler

<details><summary>Respuesta</summary>

**Correcta: A) La MMU (Memory Management Unit)** La **MMU** traduce en cada acceso la dirección lógica a física; la TLB cachea traducciones recientes.

*Referencia: §2.2*
</details>

---

### Pregunta 24

**La hiperpaginación (thrashing) ocurre cuando:**

A) Hay demasiados fallos de página por falta de RAM y el rendimiento se desploma
B) El disco está cifrado
C) La CPU tiene demasiados núcleos

<details><summary>Respuesta</summary>

**Correcta: A) Hay demasiados fallos de página por falta de RAM y el rendimiento se desploma** El **thrashing** es la degradación por exceso de fallos de página al faltar memoria: el sistema intercambia más de lo que ejecuta.

*Referencia: §2.2*
</details>

---

### Pregunta 25

**Un fallo de página (page fault) significa que:**

A) El disco está lleno
B) La página solicitada no está en la RAM y hay que traerla de disco
C) El proceso ha terminado

<details><summary>Respuesta</summary>

**Correcta: B) La página solicitada no está en la RAM y hay que traerla de disco** El **fallo de página** indica que la página no está en RAM; el SO la trae de disco, expulsando otra si es necesario (LRU, FIFO…).

*Referencia: §2.2*
</details>

---

### Pregunta 26

**El mecanismo por el que un dispositivo avisa a la CPU al terminar una operación, evitando la espera activa, es:**

A) La interrupción
B) El polling
C) El swapping

<details><summary>Respuesta</summary>

**Correcta: A) La interrupción** La **interrupción** permite que el dispositivo avise a la CPU, en lugar de que esta pregunte continuamente (polling, espera activa).

*Referencia: §2.3*
</details>

---

### Pregunta 27

**El DMA (Direct Memory Access) sirve para:**

A) Transferir datos entre dispositivo y memoria sin intervención continua de la CPU
B) Cifrar el disco
C) Planificar procesos

<details><summary>Respuesta</summary>

**Correcta: A) Transferir datos entre dispositivo y memoria sin intervención continua de la CPU** El **DMA** transfiere bloques entre dispositivo y memoria sin que la CPU intervenga continuamente; solo se le avisa al terminar.

*Referencia: §2.3*
</details>

---

### Pregunta 28

**El spooling se utiliza típicamente para:**

A) Gestionar la cola de trabajos de dispositivos compartidos como la impresora
B) Cifrar contraseñas
C) Acelerar la CPU

<details><summary>Respuesta</summary>

**Correcta: A) Gestionar la cola de trabajos de dispositivos compartidos como la impresora** El **spooling** encola en disco los trabajos de dispositivos lentos y compartidos (impresoras) y los sirve en orden.

*Referencia: §2.3*
</details>

---

### Pregunta 29

**El módulo de software que traduce las órdenes genéricas del SO al lenguaje de un dispositivo concreto es:**

A) El planificador
B) El intérprete de comandos
C) El controlador (driver)

<details><summary>Respuesta</summary>

**Correcta: C) El controlador (driver)** El **driver (controlador)** traduce las órdenes del SO al protocolo de cada dispositivo, ofreciendo una interfaz uniforme.

*Referencia: §2.3*
</details>

---

### Pregunta 30

**El principio de seguridad que recomienda conceder a cada usuario o proceso solo los permisos imprescindibles es:**

A) El máximo privilegio
B) El mínimo privilegio
C) La espera circular

<details><summary>Respuesta</summary>

**Correcta: B) El mínimo privilegio** El **mínimo privilegio** otorga solo los permisos necesarios, reduciendo el impacto de un fallo o ataque. Es base del ENS.

*Referencia: §2.5 [ENS-RD311]*
</details>

---

### Pregunta 31

**El núcleo de Windows moderno se denomina:**

A) XNU, microkernel puro
B) Linux
C) NT, de arquitectura híbrida

<details><summary>Respuesta</summary>

**Correcta: C) NT, de arquitectura híbrida** Windows se basa en el núcleo **NT**, híbrido, con Executive, Kernel, drivers y la HAL en modo núcleo.

*Referencia: §3.2 [WININTERNALS]*
</details>

---

### Pregunta 32

**La capa de Windows que aísla el núcleo de las particularidades del hardware es:**

A) La HAL (Hardware Abstraction Layer)
B) El Registro
C) PowerShell

<details><summary>Respuesta</summary>

**Correcta: A) La HAL (Hardware Abstraction Layer)** La **HAL** abstrae el hardware, facilitando la portabilidad del núcleo NT.

*Referencia: §3.2*
</details>

---

### Pregunta 33

**¿Qué caracteriza a PowerShell frente a las shells Unix clásicas?**

A) Está orientada a objetos (pasa objetos por la tubería, no texto)
B) Solo funciona con ratón
C) No permite scripting

<details><summary>Respuesta</summary>

**Correcta: A) Está orientada a objetos (pasa objetos por la tubería, no texto)** **PowerShell** es orientada a **objetos**: los cmdlets (`Verbo-Nombre`) pasan objetos con propiedades, no cadenas de texto.

*Referencia: §3.3 [MS-PWSH]*
</details>

---

### Pregunta 34

**El servicio de directorio que centraliza autenticación, usuarios y políticas en un dominio Windows es:**

A) BitLocker
B) Windows Defender
C) Active Directory

<details><summary>Respuesta</summary>

**Correcta: C) Active Directory** **Active Directory** centraliza la autenticación (Kerberos), los usuarios, los equipos y las **GPO** del dominio.

*Referencia: §3.6 [MS-AD]*
</details>

---

### Pregunta 35

**Las políticas que aplican configuración y seguridad de forma uniforme a los equipos de un dominio se llaman:**

A) Cmdlets
B) GPO (políticas de grupo)
C) Inodos

<details><summary>Respuesta</summary>

**Correcta: B) GPO (políticas de grupo)** Las **GPO (Group Policy Objects)** aplican configuración y seguridad de forma centralizada en un dominio Active Directory.

*Referencia: §3.6*
</details>

---

### Pregunta 36

**El mecanismo de Windows que solicita confirmación para acciones con privilegios de administrador es:**

A) WSUS
B) ReFS
C) UAC (User Account Control)

<details><summary>Respuesta</summary>

**Correcta: C) UAC (User Account Control)** El **UAC** pide confirmación para las acciones que requieren privilegios elevados, aplicando el mínimo privilegio.

*Referencia: §3.6*
</details>

---

### Pregunta 37

**El cifrado de disco completo integrado en Windows es:**

A) EFS
B) BitLocker
C) FileVault

<details><summary>Respuesta</summary>

**Correcta: B) BitLocker** **BitLocker** cifra el disco completo (apoyado en TPM). EFS cifra ficheros sueltos; FileVault es de macOS.

*Referencia: §3.6*
</details>

---

### Pregunta 38

**El sistema de ficheros nativo de Windows es:**

A) ext4
B) NTFS
C) APFS

<details><summary>Respuesta</summary>

**Correcta: B) NTFS** **NTFS** (journaling, ACL, EFS) es el nativo de Windows. ReFS para resiliencia; ext4 es de Linux; APFS de Apple.

*Referencia: §3.4*
</details>

---

### Pregunta 39

**La edición de Windows Server que prescinde de la GUI completa para reducir recursos y superficie de ataque es:**

A) Server Core
B) Home
C) Enterprise

<details><summary>Respuesta</summary>

**Correcta: A) Server Core** **Server Core** prescinde de la GUI completa, administrándose por línea de comandos (PowerShell) y de forma remota.

*Referencia: §3.8*
</details>

---

### Pregunta 40

**El protocolo de autenticación usado por Active Directory es:**

A) HTTP
B) SMTP
C) Kerberos

<details><summary>Respuesta</summary>

**Correcta: C) Kerberos** Active Directory autentica con **Kerberos** (tickets), el protocolo estándar de autenticación en dominios Windows.

*Referencia: §3.6*
</details>

---

### Pregunta 41

**La configuración del sistema en Windows se centraliza en:**

A) El Registro (base de datos jerárquica)
B) El directorio /etc
C) El fichero hosts

<details><summary>Respuesta</summary>

**Correcta: A) El Registro (base de datos jerárquica)** El **Registro de Windows** es la base de datos jerárquica que centraliza la configuración del sistema y las aplicaciones.

*Referencia: §3.2*
</details>

---

### Pregunta 42

**En cuanto a la interfaz gráfica, Windows se diferencia de Linux en que:**

A) Windows no tiene interfaz gráfica
B) La GUI de Windows es siempre opcional
C) La GUI de Windows está integrada y no es separable del sistema

<details><summary>Respuesta</summary>

**Correcta: C) La GUI de Windows está integrada y no es separable del sistema** En Windows la **GUI está integrada** en el SO; en Linux es modular y opcional (un servidor puede funcionar solo con CLI).

*Referencia: §3.5, §4.5*
</details>

---

### Pregunta 43

**El estándar que normaliza la API, la shell y las utilidades entre sistemas Unix es:**

A) NTFS
B) POSIX (IEEE 1003)
C) HTTP

<details><summary>Respuesta</summary>

**Correcta: B) POSIX (IEEE 1003)** **POSIX (IEEE 1003)** garantiza la portabilidad del software entre los distintos sistemas Unix.

*Referencia: §4.1 [POSIX]*
</details>

---

### Pregunta 44

**La combinación del núcleo de Torvalds con las herramientas de Stallman se denomina:**

A) Windows NT
B) GNU/Linux
C) Android puro

<details><summary>Respuesta</summary>

**Correcta: B) GNU/Linux** **GNU/Linux**: el núcleo **Linux** (Torvalds) más las herramientas **GNU** (Stallman, GPL) forman el sistema completo. Linux, en rigor, es solo el núcleo.

*Referencia: §4.1*
</details>

---

### Pregunta 45

**El componente del kernel Linux que ofrece una interfaz común a los distintos sistemas de ficheros es:**

A) El VFS (Virtual File System)
B) La HAL
C) El planificador

<details><summary>Respuesta</summary>

**Correcta: A) El VFS (Virtual File System)** El **VFS** abstrae ext4, XFS, NFS… tras una interfaz única, de modo que las aplicaciones los usan igual.

*Referencia: §4.2*
</details>

---

### Pregunta 46

**En Linux moderno, el proceso con PID 1 que gestiona el arranque y los servicios es:**

A) bootmgr
B) systemd
C) explorer

<details><summary>Respuesta</summary>

**Correcta: B) systemd** **systemd** es el PID 1 actual (sustituye al init System V); gestiona *units* y *targets* y se controla con `systemctl`.

*Referencia: §4.3*
</details>

---

### Pregunta 47

**En Linux, los discos y particiones:**

A) Reciben letras de unidad (C:, D:)
B) No se pueden usar
C) Se montan en directorios bajo la raíz única "/"

<details><summary>Respuesta</summary>

**Correcta: C) Se montan en directorios bajo la raíz única "/"** En Linux todo cuelga de la **raíz única `/`**; los discos se **montan** en directorios (no hay letras de unidad como en Windows).

*Referencia: §4.4 [FHS]*
</details>

---

### Pregunta 48

**Según el FHS, ¿dónde se ubican los ficheros de configuración del sistema en Linux?**

A) /etc
B) /home
C) /dev

<details><summary>Respuesta</summary>

**Correcta: A) /etc** **`/etc`** contiene la configuración del sistema. `/home` son las carpetas de usuario; `/dev`, los dispositivos.

*Referencia: §4.4*
</details>

---

### Pregunta 49

**El comando que ejecuta una orden puntual con privilegios elevados de forma controlada y auditada es:**

A) chmod
B) grep
C) sudo

<details><summary>Respuesta</summary>

**Correcta: C) sudo** **`sudo`** ejecuta comandos con privilegios de root de forma controlada, en lugar de trabajar siempre como superusuario.

*Referencia: §4.6*
</details>

---

### Pregunta 50

**SELinux y AppArmor son mecanismos de:**

A) Control de acceso obligatorio (MAC) que refuerzan los permisos
B) Cifrado de disco
C) Planificación de CPU

<details><summary>Respuesta</summary>

**Correcta: A) Control de acceso obligatorio (MAC) que refuerzan los permisos** **SELinux** (Red Hat) y **AppArmor** (Debian/Ubuntu) son **MAC**: refuerzan el control de acceso por encima de los permisos discrecionales.

*Referencia: §4.6*
</details>

---

### Pregunta 51

**El gestor de paquetes de las distribuciones Debian/Ubuntu es:**

A) APT/dpkg
B) DNF/RPM
C) PowerShell

<details><summary>Respuesta</summary>

**Correcta: A) APT/dpkg** **APT/dpkg** es de Debian/Ubuntu; **DNF/RPM** es de Red Hat/Fedora. Actualizan desde repositorios firmados.

*Referencia: §4.7*
</details>

---

### Pregunta 52

**El software libre (licencia GPL) garantiza las libertades de:**

A) Solo usar, nunca modificar
B) Solo para empresas privadas
C) Usar, estudiar, modificar y distribuir

<details><summary>Respuesta</summary>

**Correcta: C) Usar, estudiar, modificar y distribuir** El **software libre** (GPL) garantiza usar, estudiar, modificar y distribuir; encaja con los estándares abiertos del sector público.

*Referencia: §4.7 [GPL]*
</details>

---

### Pregunta 53

**El sistema operativo Android está basado en:**

A) El kernel Linux
B) El núcleo NT de Windows
C) El núcleo Darwin

<details><summary>Respuesta</summary>

**Correcta: A) El kernel Linux** **Android** se construye sobre el **kernel Linux**; iOS, sobre Darwin/Unix.

*Referencia: §5.2 [AOSP]*
</details>

---

### Pregunta 54

**iOS se basa en el núcleo:**

A) Darwin/XNU (Mach + BSD)
B) Linux
C) Windows NT

<details><summary>Respuesta</summary>

**Correcta: A) Darwin/XNU (Mach + BSD)** **iOS** se basa en **Darwin**, cuyo núcleo XNU combina el micronúcleo **Mach** con componentes **BSD**.

*Referencia: §5.3 [APPLE-DARWIN]*
</details>

---

### Pregunta 55

**El mecanismo por el que cada app móvil se ejecuta aislada, con acceso solo a sus datos, es:**

A) El spooling
B) El sandboxing
C) El polling

<details><summary>Respuesta</summary>

**Correcta: B) El sandboxing** El **sandboxing** aísla cada aplicación; combinado con los **permisos por app** es la base de la seguridad móvil.

*Referencia: §5.1*
</details>

---

### Pregunta 56

**En Android, desde la versión 6, los permisos sensibles (cámara, ubicación) se conceden:**

A) Solo al comprar el dispositivo
B) Nunca se piden
C) En tiempo de ejecución, de forma revocable

<details><summary>Respuesta</summary>

**Correcta: C) En tiempo de ejecución, de forma revocable** Desde Android 6 los permisos sensibles se conceden **en tiempo de ejecución** y son revocables por el usuario.

*Referencia: §5.2 [ANDROID-SEC]*
</details>

---

### Pregunta 57

**El coprocesador aislado de iOS que custodia claves y datos biométricos es:**

A) La HAL
B) El spooler
C) El Secure Enclave

<details><summary>Respuesta</summary>

**Correcta: C) El Secure Enclave** El **Secure Enclave** es un coprocesador aislado que guarda las claves y los datos biométricos (Touch ID / Face ID).

*Referencia: §5.3 [APPLE-PSEC]*
</details>

---

### Pregunta 58

**¿Cuál es una diferencia correcta entre Android e iOS?**

A) Android es cerrado; iOS es de código abierto
B) Ambos usan el mismo núcleo
C) Android es abierto (AOSP, multifabricante); iOS es cerrado (solo hardware Apple)

<details><summary>Respuesta</summary>

**Correcta: C) Android es abierto (AOSP, multifabricante); iOS es cerrado (solo hardware Apple)** **Android** es abierto (AOSP) y multifabricante; **iOS** es cerrado y exclusivo del hardware de Apple.

*Referencia: §5.4*
</details>

---

### Pregunta 59

**Una solución MDM (Mobile Device Management) permite:**

A) Compilar el kernel
B) Administrar centralizadamente los dispositivos: cifrado, políticas, distribución de apps y borrado remoto
C) Sustituir a la CPU

<details><summary>Respuesta</summary>

**Correcta: B) Administrar centralizadamente los dispositivos: cifrado, políticas, distribución de apps y borrado remoto** El **MDM** gestiona de forma centralizada los móviles corporativos: políticas de seguridad, apps, separación de perfiles y **borrado remoto**.

*Referencia: §5.4*
</details>

---

### Pregunta 60

**El factor de diseño más diferenciador de un SO móvil frente a uno de escritorio es:**

A) La gestión agresiva de la energía (batería) y de los recursos limitados
B) La ausencia total de seguridad
C) Que no admiten aplicaciones

<details><summary>Respuesta</summary>

**Correcta: A) La gestión agresiva de la energía (batería) y de los recursos limitados** Los SO móviles priorizan la **gestión de energía** (batería) y operan con **recursos limitados**, además del táctil, los sensores y el sandboxing.

*Referencia: §5.1*
</details>
