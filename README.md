# Turn Off Screen para Plasma Wayland

Extensión para **Ulauncher 6** que apaga las pantallas sin suspender el equipo, bloquearlo ni cerrar la sesión. No requiere permisos de administrador para usarse.

> **English:** This fork ports the original extension to Ulauncher 6 and KDE Plasma Wayland. Install it from this repository, type `turnoff-screen` followed by a space, and press Enter on **Apagar pantalla**. Move the mouse to wake the displays.

## Por qué existe este fork

La [extensión original de Kleber Silva](https://github.com/kleber-swf/ulauncher-turn-off-screen) ejecutaba `xset dpms force off`, un comando de X11 que no apaga las pantallas de una sesión de Plasma Wayland. También usaba la API antigua de Ulauncher.

Este fork usa la **API 3.0 de Ulauncher** y delega el apagado a KDE con [`kscreen-doctor --dpms off`](https://github.com/KDE/libkscreen/blob/master/src/doctor/doctor.cpp). Solo actúa al confirmar **Apagar pantalla** y espera un segundo antes de ejecutar el comando, para que puedas soltar Enter.

## Requisitos

- **Ulauncher 6**, con la API de extensiones 3.0.
- **KDE Plasma en una sesión Wayland**. No está pensado para X11, GNOME u otros compositores.
- **`kscreen-doctor`** disponible en tu sesión. En CachyOS y Arch viene en [`libkscreen`](https://archlinux.org/packages/extra/x86_64/libkscreen/files/), normalmente ya instalado con Plasma.

## Instalación y uso

1. En Ulauncher, abre **Preferences → Extensions**. Si tienes la extensión original, desactívala o quítala para evitar que ambas usen la misma palabra clave.
2. Pulsa **Add extension** y pega la URL del repositorio, sin añadir `/tree/master`:

   ```text
   https://github.com/Serushyy/ulauncher-turn-off-screen
   ```

3. Abre Ulauncher, escribe **`turnoff-screen`** seguido de un espacio y pulsa **Enter** sobre **Apagar pantalla**.
4. Mueve el ratón o pulsa una tecla para volver a encender las pantallas. El equipo sigue funcionando mientras están apagadas.

## Si no funciona

- **No aparece la acción:** comprueba que instalaste este fork, que estás en Ulauncher 6 y que la extensión anterior no tiene asignada la misma palabra clave.
- **La acción aparece pero la pantalla no se apaga:** en Konsole, dentro de la misma sesión de Plasma, prueba `sleep 1; kscreen-doctor --dpms off`. La prueba también apaga la pantalla si funciona. Si el comando tampoco funciona ahí, revisa que la sesión sea Wayland y que `kscreen-doctor` esté instalado y disponible.

## Créditos y licencia

Proyecto original e icono: [Kleber Silva (@kleber-swf)](https://github.com/kleber-swf/ulauncher-turn-off-screen). Adaptación para Plasma Wayland y Ulauncher 6 en este fork. Se conserva la [licencia MIT original](LICENSE.txt).
