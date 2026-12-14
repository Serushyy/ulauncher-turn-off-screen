# Turn Off Screen for Plasma Wayland

[Español](#español) · [English](#english)

## Español

Extensión para **Ulauncher 6** que apaga las pantallas sin suspender el equipo, bloquearlo ni cerrar la sesión. No requiere permisos de administrador para usarse.

### Por qué existe este fork

La [extensión original de Kleber Silva](https://github.com/kleber-swf/ulauncher-turn-off-screen) ejecutaba `xset dpms force off`, un comando de X11 que no apaga las pantallas de una sesión de Plasma Wayland. También usaba la API antigua de Ulauncher.

Este fork usa la **API 3.0 de Ulauncher** y delega el apagado a KDE con [`kscreen-doctor --dpms off`](https://github.com/KDE/libkscreen/blob/master/src/doctor/doctor.cpp). Solo actúa al confirmar **Apagar pantalla** y espera un segundo antes de ejecutar el comando, para que puedas soltar Enter.

### Requisitos

- **Ulauncher 6**, con la API de extensiones 3.0.
- **KDE Plasma en una sesión Wayland**. No está pensado para X11, GNOME u otros compositores.
- **`kscreen-doctor`** disponible en tu sesión. En CachyOS y Arch viene en [`libkscreen`](https://archlinux.org/packages/extra/x86_64/libkscreen/files/), normalmente ya instalado con Plasma.

### Instalación y uso

1. En Ulauncher, abre **Preferences → Extensions**. Si tienes la extensión original, desactívala o quítala para evitar que ambas usen la misma palabra clave.
2. Pulsa **Add extension** y pega la URL del repositorio, sin añadir `/tree/master`:

   ```text
   https://github.com/Serushyy/ulauncher-turn-off-screen
   ```

3. Abre Ulauncher, escribe **`turnoff-screen`** seguido de un espacio y pulsa **Enter** sobre **Apagar pantalla**.
4. Mueve el ratón o pulsa una tecla para volver a encender las pantallas. El equipo sigue funcionando mientras están apagadas.

### Si no funciona

- **No aparece la acción:** comprueba que instalaste este fork, que estás en Ulauncher 6 y que la extensión anterior no tiene asignada la misma palabra clave.
- **La acción aparece pero la pantalla no se apaga:** en tu terminal, dentro de la misma sesión de Plasma, prueba `sleep 1; kscreen-doctor --dpms off`. La prueba también apaga la pantalla si funciona. Si el comando tampoco funciona ahí, revisa que la sesión sea Wayland y que `kscreen-doctor` esté instalado y disponible.

### Créditos y licencia

Proyecto original e icono: [Kleber Silva (@kleber-swf)](https://github.com/kleber-swf/ulauncher-turn-off-screen). Adaptación para Plasma Wayland y Ulauncher 6 en este fork. Se conserva la [licencia MIT original](LICENSE.txt).

## English

An extension for **Ulauncher 6** that turns off your displays without suspending or locking your computer, or signing you out. It does not require administrator privileges to run.

### Why this fork exists

[Kleber Silva's original extension](https://github.com/kleber-swf/ulauncher-turn-off-screen) used `xset dpms force off`, an X11 command that cannot turn off displays in a Plasma Wayland session. It also used an older Ulauncher extension API.

This fork uses **Ulauncher API 3.0** and KDE's [`kscreen-doctor --dpms off`](https://github.com/KDE/libkscreen/blob/master/src/doctor/doctor.cpp). It only runs the command after you confirm **Apagar pantalla** (Turn off screen), and waits one second so you have time to release Enter.

### Requirements

- **Ulauncher 6**, with extension API 3.0.
- **KDE Plasma running on Wayland**. This fork is not intended for X11, GNOME, or other compositors.
- **`kscreen-doctor`** available in your session. On CachyOS and Arch, it is provided by [`libkscreen`](https://archlinux.org/packages/extra/x86_64/libkscreen/files/), which is usually already installed with Plasma.

### Installation and usage

1. Open **Preferences → Extensions** in Ulauncher. If you have the original extension, disable or remove it to avoid a keyword conflict.
2. Select **Add extension** and paste the repository URL, without adding `/tree/master`:

   ```text
   https://github.com/Serushyy/ulauncher-turn-off-screen
   ```

3. Open Ulauncher, type **`turnoff-screen`** followed by a space, then press **Enter** on **Apagar pantalla** (the current label in the launcher).
4. Move the mouse or press a key to wake the displays. The computer keeps running while the displays are off.

### Troubleshooting

- **The action doesn't appear:** make sure you installed this fork, are running Ulauncher 6, and haven't assigned the same keyword to the original extension.
- **The action appears but the displays stay on:** in **your terminal**, in the same Plasma session, try `sleep 1; kscreen-doctor --dpms off`. This test will also turn off the displays if it works. If the command fails there too, check that you're in a Wayland session and that `kscreen-doctor` is installed and available.

### Credits and license

Original extension and icon by [Kleber Silva (@kleber-swf)](https://github.com/kleber-swf/ulauncher-turn-off-screen). This fork adapts it for Plasma Wayland and Ulauncher 6. The original [MIT license](LICENSE.txt) is preserved.
