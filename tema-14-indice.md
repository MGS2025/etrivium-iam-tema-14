# Tema 14 — Índice

> **Título oficial**: Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.
>
> **Bloque**: Parte II — Técnico (Temas 11-40)
> **Nivel**: C1 — Técnico Auxiliar TIC, Ayuntamiento de Madrid

---

## Estructura del tema

1. **Concepto y características del sistema operativo**
   1.1. Definición y funciones (máquina extendida y gestor de recursos)
   1.2. Características (multitarea, multiusuario, multiproceso, multihilo)
   1.3. Arquitecturas del SO (monolítica, microkernel, híbrida, por capas)
   1.4. Tipologías (por lotes, tiempo compartido, tiempo real, distribuido, empotrado)
   1.5. Generaciones y evolución histórica

2. **Componentes y elementos constitutivos**
   2.1. Gestor de procesos (proceso, hilo, estados, planificación, concurrencia, interbloqueo)
   2.2. Gestor de memoria (real, virtual, paginación, segmentación)
   2.3. Gestor de entrada/salida y recursos hardware (drivers, interrupciones, spooling)
   2.4. Gestor de ficheros (relación con el Tema 13)
   2.5. Seguridad y actualizaciones (autenticación, control de acceso, parcheado)
   2.6. Interfaz de usuario (CLI vs GUI)

3. **Sistemas Windows**
   3.1. Evolución e historia (de MS-DOS a Windows 11; Windows Server)
   3.2. Núcleo (arquitectura híbrida NT, modo núcleo/usuario, HAL)
   3.3. PowerShell y línea de comandos
   3.4. Sistema de ficheros (NTFS, ReFS)
   3.5. Interfaz gráfica
   3.6. Seguridad y actualizaciones (UAC, Defender, BitLocker, Windows Update, Active Directory)
   3.7. Ediciones y distribuciones

4. **Sistemas Unix y Linux**
   4.1. Historia de UNIX y el estándar POSIX
   4.2. El kernel Linux (monolítico modular)
   4.3. La shell (Bash) y la línea de comandos
   4.4. Sistemas de ficheros (ext4, XFS, Btrfs; jerarquía FHS)
   4.5. Interfaces gráficas (X11, Wayland, GNOME, KDE)
   4.6. Seguridad y actualizaciones (permisos, sudo, SELinux/AppArmor, gestores de paquetes)
   4.7. Distribuciones (Debian, Ubuntu, Red Hat/RHEL, etc.) y software libre

5. **Sistemas operativos para dispositivos móviles**
   5.1. Factores diferenciadores (rendimiento, energía, conectividad, pantalla táctil, sensores)
   5.2. Android (basado en Linux, arquitectura, modelo de permisos)
   5.3. iOS (basado en Darwin/Unix, arquitectura, sandboxing)
   5.4. Comparativa y gestión de dispositivos móviles (MDM)

---

## Conceptos clave para memorizar

| Concepto | Dato clave |
|---|---|
| Sistema operativo | Software que gestiona el hardware y ofrece servicios a las aplicaciones (máquina extendida + gestor de recursos) |
| Modo núcleo / modo usuario | El SO se ejecuta en modo privilegiado (kernel); las apps, en modo restringido (usuario) |
| Llamada al sistema (syscall) | Mecanismo por el que una app solicita un servicio al núcleo |
| Microkernel vs monolítico | Microkernel: núcleo mínimo, servicios en espacio de usuario; monolítico: todo en el núcleo |
| Proceso vs hilo | Proceso = programa en ejecución con su espacio de memoria; hilo = flujo dentro de un proceso, comparte memoria |
| Estados de un proceso | Nuevo, listo, en ejecución, bloqueado, terminado |
| Planificador (scheduler) | Decide qué proceso usa la CPU (round-robin, prioridades, SJF) |
| Interbloqueo (deadlock) | Procesos bloqueados esperándose mutuamente (condiciones de Coffman) |
| Memoria virtual | Abstracción que da a cada proceso un espacio mayor que la RAM física, usando disco (swap) |
| Paginación | División de memoria en páginas/marcos de tamaño fijo; la MMU traduce direcciones |
| Núcleo Windows NT | Arquitectura híbrida; modo núcleo/usuario; HAL aísla el hardware |
| POSIX | Norma IEEE 1003 de portabilidad entre sistemas tipo Unix |
| Kernel Linux | Monolítico modular (módulos cargables); creado por Linus Torvalds (1991) |
| Shell | Intérprete de comandos (Bash en Linux, PowerShell en Windows) |
| FHS | Estándar de jerarquía de ficheros de Linux (/bin, /etc, /home, /var…) |
| Android / iOS | Android sobre kernel Linux; iOS sobre Darwin (Unix/BSD); ambos con sandboxing y permisos por app |
| MDM | Mobile Device Management: gestión centralizada de dispositivos móviles corporativos |

---

*Tiempo estimado de estudio: 9-11 horas*
*Extensión del contenido: ~12.000-14.000 palabras · 12 diagramas SVG embebidos*
