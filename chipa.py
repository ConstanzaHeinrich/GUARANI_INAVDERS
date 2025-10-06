import pygame, random

class Chipa(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        self.image = pygame.image.load("imagenes/chipa.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 80))

        # 📍 Zona visible del fondo
        self.limite_izq = 256
        self.limite_der = 1024

        # 🎯 Nacimiento dentro del rango visible
        pos_x = random.randint(self.limite_izq + 50, self.limite_der - 50)
        pos_y = random.randint(-150, -50)
        self.rect = self.image.get_rect(center=(pos_x, pos_y))

        # 🔄 Movimiento
        self.velocidad_y = random.randint(2, 5)
        self.velocidad_x = random.choice([-1, 1]) * random.uniform(1, 2)

        # 🎵 Sonido corto de aparición (0.3 s)
        try:
            self.sonido_aparicion = pygame.mixer.Sound("sonidos/chipa.ogg")
            self.sonido_aparicion.set_volume(0.8)
            self.sonido_aparicion.play(maxtime=3000)  # suena solo 300 ms
        except pygame.error as e:
            print("⚠️ Error al cargar sonido de chipa:", e)

    def update(self):
        self.rect.y += self.velocidad_y
        self.rect.x += int(self.velocidad_x)

        # 🔁 Rebote lateral dentro del rango
        if self.rect.left <= self.limite_izq or self.rect.right >= self.limite_der:
            self.velocidad_x *= -1
