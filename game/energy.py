from game.states import PetState

class Energy:
    MAX_ENERGY = 100.0
    MIN_ENERGY = 0.0

    TIRED_THRESHOLD = 50.0
    REST_THRESHOLD = 30.0
    SLEEP_THRESHOLD = 15.0
    WAKE_THRESHOLD = 90.0

    # Taxas de energia por minuto
    ENERGY_RATES = {
        PetState.IDLE: -0.5,
        PetState.WALKING: -2.0,
        PetState.RESTING: 5.0,
        PetState.SLEEPING: 10.0
    }

    def __init__(self, initial_energy=100, time_scale=1):

        self.value = max(
            self.MIN_ENERGY,
            min(self.MAX_ENERGY, float(initial_energy))
        )

        self.time_scale = time_scale

    def update(self, state, delta_time):

        rate = self.ENERGY_RATES.get(state, 0)

        variation = (
            rate * delta_time / 60
        ) * self.time_scale

        self.value = max(
            self.MIN_ENERGY,
            min(
                self.MAX_ENERGY,
                self.value + variation
            )
        )

    @property
    def is_tired(self):
        return self.value < self.TIRED_THRESHOLD

    @property
    def needs_rest(self):
        return self.value <= self.REST_THRESHOLD

    @property
    def needs_sleep(self):
        return self.value <= self.SLEEP_THRESHOLD

    @property
    def can_wake_up(self):
        return self.value >= self.WAKE_THRESHOLD

    @property
    def condition(self):

        if self.value >= 80:
            return "Disposta"

        if self.value >= 50:
            return "Normal"

        if self.value >= 30:
            return "Cansada"

        if self.value > 15:
            return "Muito cansada"

        return "Exausta"
