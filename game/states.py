from enum import Enum

class PetState(Enum):

    IDLE = "Parada"
    WALKING = "Explorando"
    RESTING = "Descansando"
    SLEEPING = "Dormindo"