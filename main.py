from ursina import *
from ursina.shaders import (lit_with_shadows_shader, unlit_shader)

from game.world import World
from game.pet import Fox
from game.ui import PetUI
from game.day_night import DayNightCycle

app = Ursina()

# Janela
window.title = 'Pet ai'
window.borderless = False
window.fullscreen = False
window.size = (1280, 720)

Entity.default_shader = lit_with_shadows_shader

world = World()

sky = Sky(
    shader=unlit_shader,
    texture=None
)

ambient = AmbientLight(
    color=color.rgba32(150, 150, 150, 255)
)

sun = DirectionalLight(shadows=True)

day_night = DayNightCycle(
    sun=sun,
    ambient=ambient,
    sky=sky,
    day_duration=120,
    start_hour=8
)

# Pet
fox = Fox(
    position=(0, 0, 0)
)

# Interface de estados e posição
pet_ui = PetUI(fox, day_night)

EditorCamera()

camera.position = (4, 5, -10)
camera.look_at(Vec3(0, 0.9, 0))

app.run()