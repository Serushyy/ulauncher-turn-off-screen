import shutil
import subprocess

from ulauncher.api import Extension, Result, effects


class TurnOffScreen(Extension):
    def on_input(self, query, trigger_id):
        return [
            Result(
                name="Apagar pantalla",
                description="Sin suspender ni cerrar la sesión",
                actions={"screen-off": {"name": "Apagar pantalla"}},
            )
        ]

    def on_result_activation(self, action_id, result):
        if action_id != "screen-off":
            return effects.do_nothing()

        if not shutil.which("kscreen-doctor"):
            self.notify("No se encontró kscreen-doctor (paquete libkscreen).")
            return effects.do_nothing()

        subprocess.Popen(
            ["/bin/sh", "-c", "sleep 1; exec kscreen-doctor --dpms off"]
        )
        return effects.close_window()


if __name__ == "__main__":
    TurnOffScreen().run()
