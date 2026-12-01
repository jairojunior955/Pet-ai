from ursina import *
from ursina.shaders import unlit_shader


class PetUI(Entity):

    def __init__(self, pet):

        super().__init__(parent=camera.ui)

        self.pet = pet

        # Posição do painel
        self.container = Entity(
            parent=self,
            position=(-0.65, 0.31, 0)
        )

        # Fundo
        self.panel = Entity(
            parent=self.container,
            model='quad',
            shader=unlit_shader,
            color=color.rgba32(20, 25, 30, 230),
            scale=(0.40, 0.30),
            z=1
        )

        # Título
        self.title = Text(
            parent=self.container,
            text="Pet AI - Raposa",
            position=(-0.18, 0.13, 0),
            scale=1.2
        )

        # Estado atual
        self.state_text = Text(
            parent=self.container,
            text="Estado: Parada",
            position=(-0.18, 0.08, 0),
            scale=0.9
        )

        # Coordenadas
        self.position_text = Text(
            parent=self.container,
            text="",
            position=(-0.18, 0.04, 0),
            scale=0.9
        )

        # Texto da energia
        self.energy_text = Text(
            parent=self.container,
            text="Energia: 100%",
            position=(-0.18, -0.01, 0),
            scale=0.9
        )

        # Fundo da barra
        self.energy_background = Entity(
            parent=self.container,
            model='quad',
            shader=unlit_shader,
            color=color.rgb32(65, 70, 80),
            scale=(0.36, 0.025),
            position=(0, -0.055, 0.2)
        )

        # Preenchimento da barra
        self.energy_bar = Entity(
            parent=self.container,
            model='quad',
            shader=unlit_shader,
            color=color.rgb32(70, 200, 100),
            origin=(-0.5, 0),
            scale=(0.36, 0.025),
            position=(-0.18, -0.055, 0.1)
        )

        # Condição física
        self.condition_text = Text(
            parent=self.container,
            text="Condição: Disposta",
            position=(-0.18, -0.09, 0),
            scale=0.9
        )

    def update(self):

        energy = self.pet.energy.value

        self.state_text.text = (
            f"Estado: {self.pet.state.value}"
        )

        self.position_text.text = (
            f"X: {self.pet.x:.1f} "
            f"Z: {self.pet.z:.1f}"
        )

        self.energy_text.text = (
            f"Energia: {energy:.0f}%"
        )

        self.condition_text.text = (
            f"Condição: "
            f"{self.pet.energy.condition}"
        )

        # Redimensionar preenchimento
        self.energy_bar.scale_x = (
            0.36 * energy / 100
        )

        # Alterar cor conforme energia
        if energy >= 50:

            self.energy_bar.color = color.rgb32(
                70, 200, 100
            )

        elif energy > 30:

            self.energy_bar.color = color.rgb32(
                240, 190, 50
            )

        else:

            self.energy_bar.color = color.rgb32(
                230, 70, 70
            )
