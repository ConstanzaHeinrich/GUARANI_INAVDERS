import pygame
from config import *

class Avion(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        self.image = pygame.image.load("imagenes/avion_narco.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect(center=(0, 100))
        self.speed = 5

        # 🎵 Sonido de aparición del avión
        try:
            self.sonido_avion = pygame.mixer.Sound("sonidos/avion.ogg")
            self.sonido_avion.set_volume(0.2)
            self.sonido_avion.play(maxtime=5000)  # máximo 0.5 segundos
        except pygame.error as e:
            print("⚠️ Error al cargar sonido de avión:", e)

    def update(self) -> None:
        self.rect.x += self.speed


class Avion_IAE(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        self.image = pygame.image.load("imagenes/avion_IAE.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect(center=(0, 100))
        self.speed = 3

        # 🎵 Sonido de aparición para el avión IAE
        try:
            self.sonido_avion = pygame.mixer.Sound("sonidos/avion.ogg")
            self.sonido_avion.set_volume(0.5)
            self.sonido_avion.play(maxtime=500)
        except pygame.error as e:
            print("⚠️ Error al cargar sonido de avión IAE:", e)

    def update(self) -> None:
        self.rect.x += self.speed
