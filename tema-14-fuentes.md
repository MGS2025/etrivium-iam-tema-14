# Tema 14 — Registro de Fuentes

> **Tema**: 14 — Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.
>
> **Bloque**: Parte II — Técnico
> **Estado**: v1.0 — Pendiente validación
> **Fecha**: 2026-06-11
> **Criterio**: todo contenido teórico, diagrama y pregunta de test debe ser trazable a una fuente Tier 1. Las fuentes se citan inline con su ID (p. ej. `[SILBERSCHATZ-OS, cap. 3]`).

---

## Fuentes Tier 1 (primarias)

### Teoría general de sistemas operativos

| ID | Título | Autor / Origen | Edición / Año | Secciones usadas | Referencia |
|---|---|---|---|---|---|
| SILBERSCHATZ-OS | Operating System Concepts | Silberschatz, Galvin, Gagne | 10.ª ed., Wiley, 2018 | Estructura del SO, procesos e hilos, planificación, sincronización, interbloqueo, memoria, memoria virtual, E/S, sistemas de ficheros (cap. 1-15) | ISBN 978-1118063330 |
| TANENBAUM-MOS | Modern Operating Systems | Andrew Tanenbaum, Herbert Bos | 4.ª ed., Pearson, 2014 | Procesos e hilos, gestión de memoria, E/S, interbloqueos, casos Windows/Linux/Android (cap. 1-11) | ISBN 978-0133591620 |
| STALLINGS-OS | Operating Systems: Internals and Design Principles | William Stallings | 9.ª ed., Pearson, 2017 | Arquitectura, planificación, concurrencia, memoria virtual, seguridad | ISBN 978-0134670959 |
| POSIX | IEEE Std 1003.1 (POSIX.1-2017) — Base Specifications | IEEE / The Open Group | 2018 (Issue 7) | Norma de portabilidad Unix: API de sistema, shell, utilidades, hilos POSIX | pubs.opengroup.org/onlinepubs/9699919799 |

### Windows

| ID | Título | Autor / Origen | Edición / Año | Secciones usadas | Referencia |
|---|---|---|---|---|---|
| WININTERNALS | Windows Internals, Part 1 | Russinovich, Solomon, Ionescu, Yosifovich | 7.ª ed., Microsoft Press, 2017 | Arquitectura NT, modo núcleo/usuario, procesos, HAL, registro | ISBN 978-0735684188 |
| MS-NTFS | NTFS / ReFS overview | Microsoft Learn | 2024 | Sistemas de ficheros de Windows, MFT, journaling, ACL | learn.microsoft.com/windows-server/storage |
| MS-PWSH | PowerShell Documentation | Microsoft Learn | 2024 | Shell y automatización de Windows | learn.microsoft.com/powershell |
| MS-WINSEC | Windows security (UAC, Defender, BitLocker, Windows Update) | Microsoft Learn | 2024 | Seguridad y actualizaciones de Windows | learn.microsoft.com/windows/security |
| MS-AD | Active Directory Domain Services | Microsoft Learn | 2024 | Directorio, autenticación Kerberos, GPO | learn.microsoft.com/windows-server/identity |

### Unix / Linux

| ID | Título | Autor / Origen | Edición / Año | Secciones usadas | Referencia |
|---|---|---|---|---|---|
| LOVE-LKD | Linux Kernel Development | Robert Love | 3.ª ed., Addison-Wesley, 2010 | Arquitectura del kernel Linux, módulos, planificador, gestión de memoria | ISBN 978-0672329463 |
| BOVET-CESATI | Understanding the Linux Kernel | Bovet, Cesati | 3.ª ed., O'Reilly, 2005 | Internals del kernel, procesos, memoria, VFS | ISBN 978-0596005658 |
| KERNEL-DOC | The Linux Kernel documentation | kernel.org | 2024 | Módulos cargables, subsistemas, sistemas de ficheros | kernel.org/doc/html/latest |
| FHS | Filesystem Hierarchy Standard 3.0 | Linux Foundation | 2015 | Jerarquía de directorios de Linux (/bin, /etc, /var…) | refspecs.linuxfoundation.org/FHS_3.0 |
| GNU-BASH | GNU Bash Reference Manual | Free Software Foundation | 2024 | Shell Bash, scripting | gnu.org/software/bash/manual |
| GPL | GNU General Public License v3 | Free Software Foundation | 2007 | Modelo de licencia del software libre | gnu.org/licenses/gpl-3.0 |

### Sistemas móviles

| ID | Título | Autor / Origen | Edición / Año | Secciones usadas | Referencia |
|---|---|---|---|---|---|
| AOSP | Android Open Source Project — Architecture | Google | 2024 | Arquitectura Android (kernel Linux, ART, framework), modelo de permisos | source.android.com/docs/core/architecture |
| ANDROID-SEC | Android Security Model / Application Sandbox | Google | 2024 | Sandboxing, permisos en tiempo de ejecución, SELinux en Android | source.android.com/docs/security |
| APPLE-PSEC | Apple Platform Security Guide | Apple Inc. | 2024 | Arquitectura iOS, Secure Enclave, sandboxing, cifrado | support.apple.com/guide/security |
| APPLE-DARWIN | Darwin / XNU Kernel | Apple Inc. (open source) | 2024 | Base Unix/BSD de iOS y macOS (XNU = Mach + BSD) | opensource.apple.com |

### Normativa aplicable (sector público)

| ID | Título | Origen | Año | Uso |
|---|---|---|---|---|
| ENS-RD311 | Esquema Nacional de Seguridad (Real Decreto 311/2022) | BOE | 2022 | Requisitos de seguridad, control de acceso y actualización de los sistemas (§2.5, §3.6, §4.6) | boe.es/buscar/doc.php?id=BOE-A-2022-7191 |
| CCN-STIC | Guías CCN-STIC de seguridad (series 500/600 Windows, Linux, móviles) | CCN-CERT | vigentes | Bastionado (hardening) de sistemas operativos en la AAPP | ccn-cert.cni.es |
| ENI-RD4-2010 | Esquema Nacional de Interoperabilidad (Real Decreto 4/2010) | BOE | 2010 | Uso de estándares abiertos (relevante para software libre, §4.7) | boe.es/eli/es/rd/2010/01/08/4 |

---

## Fuentes Tier 2 (secundarias — contraste y referencia rápida)

| ID | Título | Origen | Uso |
|---|---|---|---|
| DEBIAN-DOC | Debian Reference / Ubuntu Docs | Debian / Canonical | Distribuciones, gestores de paquetes (APT) |
| RHEL-DOC | Red Hat Enterprise Linux Documentation | Red Hat | Distribución empresarial, RPM/DNF, SELinux |
| WAYLAND-DOC | Wayland / X.Org documentation | freedesktop.org | Servidores gráficos de Linux |
| DATOS-MADRID | Portal de datos abiertos y sede del Ayuntamiento de Madrid | Ayto. Madrid | Contexto real (parque informático municipal) para los casos prácticos | datos.madrid.es |

---

## Fuentes Tier 3 — NO utilizadas como cita

- Wikipedia (consultada para orientación, NO citada como fuente).
- Blogs técnicos, Medium, foros, Stack Overflow.
- Contenido generado por IA sin fuente verificable.
- Prensa tecnológica de consumo (Xataka, etc.).

---

## Notas de validación

- [ ] María/Ana revisa correspondencia contenido ↔ fuentes Tier 1.
- [ ] Verificar vigencia del ENS (RD 311/2022) y de las guías CCN-STIC citadas.
- [ ] Confirmar datos históricos (fechas de Windows, UNIX, Linux 1991, Android 2008, iOS 2007).
- [ ] Validar que el nivel (arquitecturas de núcleo, planificación, memoria virtual) es adecuado para C1.
- [ ] Revisar la frontera con el Tema 27 (Administración del SO) para no solapar: aquí características y elementos; allí, administración/mantenimiento.
- [ ] Revisar refs cruzadas a otros temas vs BOAM 10.032 (ver changelog).
