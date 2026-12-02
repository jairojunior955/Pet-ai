
from ursina import *
import math


class DayNightCycle(Entity):

    def __init__(
        self,
        sun,
        ambient,
        sky,
        day_duration=1440,
        start_hour=8
    ):

        super().__init__()

        self.sun = sun
        self.ambient = ambient
        self.sky = sky

        self.day_duration = max(1, day_duration)
        self.current_hour = start_hour % 24

        self.paused = False

        # Cores do céu
        self.sky_colors = [
            (0, color.rgb32(18, 24, 55)),
            (5, color.rgb32(35, 45, 85)),
            (6, color.rgb32(245, 160, 110)),
            (8, color.rgb32(135, 206, 235)),
            (12, color.rgb32(110, 190, 245)),
            (16, color.rgb32(135, 206, 235)),
            (18, color.rgb32(245, 135, 85)),
            (20, color.rgb32(40, 50, 95)),
            (24, color.rgb32(18, 24, 55))
        ]

        self.apply_lighting()

    @property
    def formatted_time(self):

        total_minutes = int(
            self.current_hour * 60
        )

        hours = total_minutes // 60
        minutes = total_minutes % 60

        return f"{hours:02d}:{minutes:02d}"

    @property
    def period(self):

        if 5 <= self.current_hour < 8:
            return "Amanhecer"

        if 8 <= self.current_hour < 17:
            return "Dia"

        if 17 <= self.current_hour < 20:
            return "Entardecer"

        return "Noite"

    def get_sky_color(self):

        for i in range(len(self.sky_colors) - 1):

            start_hour, start_color = self.sky_colors[i]

            end_hour, end_color = self.sky_colors[i + 1]

            if start_hour <= self.current_hour <= end_hour:

                factor = (
                    self.current_hour - start_hour
                ) / (
                    end_hour - start_hour
                )

                return lerp(
                    start_color,
                    end_color,
                    factor
                )

        return self.sky_colors[0][1]

    def apply_lighting(self):

        # Posição virtual do sol
        angle = (
            (self.current_hour - 6) / 24
        ) * math.tau

        sun_height = math.sin(angle)

        daylight = max(0, sun_height)

        sun_direction = Vec3(
            math.cos(angle),
            max(0.1, sun_height),
            -0.4
        )

        self.sun.look_at(-sun_direction)

        # Intensidade da luz solar
        self.sun.color = lerp(
            color.rgb32(0, 0, 0),
            color.rgb32(255, 245, 220),
            daylight
        )

        # Iluminação ambiente
        self.ambient.color = lerp(
            color.rgb32(45, 50, 85),
            color.rgb32(150, 150, 150),
            daylight
        )

        # Cor do céu
        self.sky.color = self.get_sky_color()

    def update(self):

        if self.paused:
            return

        # Avançar relógio virtual
        self.current_hour += (
            24 / self.day_duration
        ) * time.dt

        self.current_hour %= 24

        self.apply_lighting()

    def set_hour(self, hour):

        self.current_hour = hour % 24
        self.apply_lighting()

    def input(self, key):

        if key == 'f5':
            self.set_hour(6)

        elif key == 'f6':
            self.set_hour(12)

        elif key == 'f7':
            self.set_hour(18)

        elif key == 'f8':
            self.set_hour(0)

        elif key == 'f9':
            self.paused = not self.paused
