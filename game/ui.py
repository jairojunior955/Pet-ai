from ursina import *
from ursina.shaders import unlit_shader


class PetUI(Entity):

    def __init__(self, pet, day_night):

        super().__init__(parent=camera.ui)

        self.pet = pet
        self.day_night = day_night

        self.create_pet_panel()
        self.create_clock_panel()

    def create_pet_panel(self):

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

        # Estado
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

        # Energia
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

        # Condição
        self.condition_text = Text(
            parent=self.container,
            text="Condição: Disposta",
            position=(-0.18, -0.09, 0),
            scale=0.9
        )

    def create_clock_panel(self):

        self.clock_container = Entity(
            parent=self,
            position=(0.72, 0.38, 0)
        )

        # Fundo do relógio
        Entity(
            parent=self.clock_container,
            model='quad',
            shader=unlit_shader,
            color=color.rgba32(20, 25, 30, 230),
            scale=(0.25, 0.17),
            z=1
        )

        # Horário
        self.clock_text = Text(
            parent=self.clock_container,
            text="08:00",
            origin=(0, 0),
            position=(0, 0.025, 0),
            scale=2
        )

        # Período do dia
        self.period_text = Text(
            parent=self.clock_container,
            text="Dia",
            origin=(0, 0),
            position=(0, -0.035, 0),
            scale=0.9
        )

    def update_pet_panel(self):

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

        self.energy_bar.scale_x = (
            0.36 * energy / 100
        )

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

    def update_clock_panel(self):

        self.clock_text.text = (
            self.day_night.formatted_time
        )

        self.period_text.text = (
            self.day_night.period
        )

        period = self.day_night.period

        if period == "Noite":

            self.clock_text.color = color.rgb32(
                160, 185, 255
            )

        elif period == "Amanhecer":

            self.clock_text.color = color.rgb32(
                255, 190, 120
            )

        elif period == "Entardecer":

            self.clock_text.color = color.rgb32(
                255, 150, 90
            )

        else:

            self.clock_text.color = color.rgb32(
                255, 240, 190
            )

    def update(self):

        self.update_pet_panel()
        self.update_clock_panel()
