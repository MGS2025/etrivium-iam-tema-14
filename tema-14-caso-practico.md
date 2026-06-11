# Tema 14 — Casos Prácticos

> **Título oficial**: Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.
> **Nivel**: C1 — Técnico Auxiliar TIC, Ayuntamiento de Madrid
> **Versión**: v1.0 — Pendiente validación
> **Fecha**: 2026-06-11
> **Formato**: 3 casos prácticos contextualizados al Ayuntamiento de Madrid · cada caso vale 10 puntos
> **Fuentes**: ver tema-14-fuentes.md

---

## Caso 1 — Gestión del parque de puestos de trabajo (Windows)

### Enunciado

El Ayuntamiento dispone de varios miles de puestos de trabajo con **Windows**. Se requiere: autenticar a cada empleado de forma centralizada, aplicar de manera uniforme la configuración de seguridad (bloqueo de pantalla, cifrado de disco, ventana de actualizaciones), restringir los privilegios de administrador local y mantener el sistema parcheado. Como técnico TIC, debe proponer la arquitectura de gestión.

### Cuestiones

**Cuestión 1 — Autenticación y gestión centralizada (3 puntos).** ¿Qué servicio de Windows usaría para centralizar la autenticación y la administración de los puestos, y qué protocolo de autenticación emplea?

**Cuestión 2 — Configuración uniforme (3 puntos).** ¿Mediante qué mecanismo aplicaría la misma política de seguridad (bloqueo, cifrado, restricciones) a todos los puestos del dominio?

**Cuestión 3 — Privilegios y actualizaciones (2 puntos).** ¿Cómo limitaría que los usuarios instalen software o cambien la configuración del sistema, y cómo distribuiría los parches de seguridad de forma controlada?

**Cuestión 4 — Cifrado (2 puntos).** Para proteger los datos ante el robo físico de un portátil, ¿qué tecnología de Windows aplicaría y de qué se apoya?

### Solución orientativa

- **C1**: **Active Directory** (AD), que centraliza usuarios, equipos y autenticación mediante el protocolo **Kerberos**, organizando los recursos en un **dominio**. *(§3.6)*
- **C2**: **políticas de grupo (GPO)** aplicadas desde AD: imponen de forma centralizada el bloqueo de pantalla, el cifrado, las restricciones de software y la ventana de actualizaciones a todos los puestos del dominio, conforme a las guías **CCN-STIC**. *(§3.6)*
- **C3**: aplicando el **mínimo privilegio** (los usuarios sin derechos de administrador local; **UAC** activo) y centralizando el parcheado con **WSUS** o **Intune** para aprobar y distribuir las actualizaciones de forma controlada. *(§2.5, §3.6)*
- **C4**: **BitLocker** (cifrado de disco completo), apoyado en el chip **TPM**: aunque roben el portátil, sin las credenciales el disco es ilegible. *(§3.6)*

### Criterios de evaluación

| Aspecto | Puntos |
|---|---|
| Identifica Active Directory y el protocolo Kerberos | 3 |
| Propone GPO para la configuración uniforme | 3 |
| Aplica mínimo privilegio/UAC y parcheado centralizado (WSUS/Intune) | 2 |
| Propone BitLocker apoyado en TPM | 2 |

---

## Caso 2 — Diagnóstico de un servidor Linux de la sede electrónica

### Enunciado

Un servidor **Linux** que aloja un servicio de la sede electrónica responde con lentitud. El técnico debe diagnosticar si el problema es de **procesos** (CPU), de **memoria** o de un **servicio** caído, usando la línea de comandos, y conocer los conceptos del SO implicados.

### Cuestiones

**Cuestión 1 — Procesos y CPU (3 puntos).** ¿Qué comando usaría para ver en tiempo real los procesos que más CPU consumen? Si un proceso monopoliza la CPU, ¿qué concepto de planificación explica que los demás se ralenticen, y cómo reparte la CPU un SO de tiempo compartido?

**Cuestión 2 — Memoria (3 puntos).** El servidor tiene poca RAM libre y mucho uso de *swap*. Explique qué es la memoria virtual y qué fenómeno degrada el rendimiento cuando hay demasiados fallos de página por falta de RAM.

**Cuestión 3 — Servicios (2 puntos).** ¿Qué componente gestiona el arranque y los servicios en Linux moderno (PID 1) y con qué comando comprobaría y reiniciaría el servicio web?

**Cuestión 4 — Permisos (2 puntos).** El técnico necesita ejecutar una acción administrativa puntual sin trabajar permanentemente como root. ¿Qué comando emplea y qué principio de seguridad respeta?

### Solución orientativa

- **C1**: `top` (o `htop`/`ps aux --sort=-%cpu`) muestra los procesos por consumo de CPU. Si uno la monopoliza, los demás esperan en la cola de listos; un SO de **tiempo compartido** reparte la CPU por turnos con **Round-Robin** (quantum), evitando que un proceso la acapare. *(§2.1)*
- **C2**: la **memoria virtual** da a cada proceso un espacio lógico mayor que la RAM, usando disco (**swap**) como respaldo; cuando faltan marcos y se disparan los **fallos de página**, el sistema entra en **hiperpaginación (thrashing)** y el rendimiento se desploma. La solución suele ser ampliar RAM o reducir la carga. *(§2.2)*
- **C3**: **systemd** (PID 1) gestiona los servicios; se comprueba con `systemctl status apache2` y se reinicia con `systemctl restart apache2`; los registros, con `journalctl`. *(§4.3)*
- **C4**: **`sudo`**, que ejecuta la orden con privilegios elevados de forma controlada y auditada, respetando el **mínimo privilegio** (no trabajar siempre como root). *(§4.6)*

### Criterios de evaluación

| Aspecto | Puntos |
|---|---|
| Usa top/ps y explica el reparto de CPU (Round-Robin, tiempo compartido) | 3 |
| Define memoria virtual y el thrashing por fallos de página | 3 |
| Identifica systemd y los comandos systemctl/journalctl | 2 |
| Propone sudo y el principio de mínimo privilegio | 2 |

---

## Caso 3 — Dispositivos móviles corporativos

### Enunciado

El Ayuntamiento dota a los inspectores de la vía pública de **tabletas y móviles** (Android e iOS) con aplicaciones municipales que manejan datos de ciudadanos. Se exige proteger la información, controlar las apps instaladas y poder actuar si se pierde un dispositivo.

### Cuestiones

**Cuestión 1 — Aislamiento de apps (2 puntos).** Explique el mecanismo por el que, tanto en Android como en iOS, una app no puede acceder a los datos de otra, y cómo se controla su acceso a recursos sensibles.

**Cuestión 2 — Diferencias de plataforma (3 puntos).** Indique en qué núcleo se basa cada uno (Android e iOS) y una diferencia clave en su modelo de distribución de aplicaciones.

**Cuestión 3 — Gestión centralizada (3 puntos).** ¿Qué tipo de solución usaría para administrar de forma centralizada el cifrado, las políticas, la distribución de apps y el borrado remoto de los dispositivos?

**Cuestión 4 — Pérdida de un dispositivo (2 puntos).** Un inspector pierde una tableta con datos de ciudadanos. ¿Qué medida técnica permite proteger la información, y qué normativa lo exige?

### Solución orientativa

- **C1**: el **sandboxing** aísla cada aplicación (en Android, con un **UID** Linux propio; en iOS, con el sandbox del sistema), de modo que solo accede a sus datos; el acceso a recursos sensibles (cámara, ubicación, contactos) se concede mediante **permisos por app**, en Android revocables en tiempo de ejecución. *(§5.1, §5.2, §5.3)*
- **C2**: **Android** se basa en el **kernel Linux** y es abierto (AOSP), con apps de Play Store y tiendas alternativas; **iOS** se basa en **Darwin/XNU** (Unix) y es cerrado, con apps **solo** del App Store. *(§5.2, §5.3, §5.4)*
- **C3**: una solución **MDM (Mobile Device Management)**: inscribe los dispositivos y aplica de forma centralizada el cifrado, el PIN, las restricciones, la distribución de las apps municipales y la separación del perfil corporativo. *(§5.4)*
- **C4**: el **borrado remoto** desde la plataforma MDM (además del cifrado del dispositivo) protege los datos del ciudadano; lo exigen el **ENS** y la normativa de **protección de datos**. *(§5.4 [ENS-RD311])*

### Criterios de evaluación

| Aspecto | Puntos |
|---|---|
| Explica el sandboxing y los permisos por app | 2 |
| Indica los núcleos (Linux/Darwin) y la diferencia de tiendas | 3 |
| Propone una solución MDM con sus funciones | 3 |
| Propone borrado remoto + cifrado y cita ENS/protección de datos | 2 |

---

## Nota pedagógica

Los tres casos recorren los SO en el entorno real del Ayuntamiento: el **Caso 1** aplica **Windows** y su gestión centralizada (AD, GPO, BitLocker); el **Caso 2**, los **componentes del SO** (procesos, planificación, memoria virtual, servicios) sobre **Linux** y su línea de comandos; y el **Caso 3**, los **sistemas móviles** (Android/iOS, sandboxing, MDM). Todos enlazan con los requisitos de **seguridad (ENS, CCN-STIC)** del sector público y con la parte práctica del examen del Grupo II.
