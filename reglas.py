import pygame
import sys
from config import *

def pantalla_reglas(screen, fondo):
    """
    Pantalla de reglas del juego con estética retro.
    Muestra las reglas y bonus, y un botón que lleva a Start Game.
    """

    # 🎨 Fuentes retro pixel-art
    fuente_titulo = pygame.font.Font("fuentes/pressstart2p.ttf", 36)
    fuente_texto = pygame.font.Font("fuentes/pressstart2p.ttf", 18)
    fuente_boton = pygame.font.Font("fuentes/pressstart2p.ttf", 20)

    clock = pygame.time.Clock()

    # --- Funciones auxiliares ---
    def texto_con_borde(surface, texto, font, color_texto, color_borde, pos):
        """Texto con borde pixelado"""
        x, y = pos
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            borde = font.render(texto, True, color_borde)
            surface.blit(borde, (x + dx, y + dy))
        render = font.render(texto, True, color_texto)
        surface.blit(render, (x, y))

    def texto_con_sombra(surface, texto, font, color, sombra, y):
        """Texto centrado con sombra tipo intro"""
        render = font.render(texto, True, color)
        sombra_render = font.render(texto, True, sombra)
        x = (ANCHO_PANTALLA - render.get_width()) // 2
        surface.blit(sombra_render, (x + 3, y + 3))
        surface.blit(render, (x, y))

    # --- Texto de las reglas ---
    texto_reglas = [
        "REGLAS:",
        "Si un mosquito logra pasar… perdés 50 puntos.",
        "Si tus puntos llegan a 0, perdiste la partida.",
        "Si un mosquito te pica, perdés una vida.",
        "",
        "BONUS:",
        "Repelente → dispara más rápido.",
        "Chipa → te da una vida extra.",
        "Matar un mosquito → suma +25 puntos."
    ]

    # --- Botón ---
    texto_boton = "▶ Start Game"
    boton_rect = pygame.Rect(ANCHO_PANTALLA//2 - 200, ALTO_PANTALLA - 130, 400, 90)

    while True:
        screen.blit(fondo, (0, 0))
        mouse_pos = pygame.mouse.get_pos()

        # --- Barra superior negra ---
        pygame.draw.rect(screen, (0, 0, 0), (0, 0, ANCHO_PANTALLA, 80))

        # --- Título ---
        texto_con_sombra(screen, "REGLAS DEL JUEGO", fuente_titulo, (255, 255, 0), (0, 0, 0), 25)

        # --- Mostrar texto de reglas ---
        y_inicio = 150
        for i, linea in enumerate(texto_reglas):
            # Colores distintos según el título de sección
            if linea in ["REGLAS:", "BONUS:"]:
                color_texto = (255, 255, 0)  # amarillo
            else:
                color_texto = (255, 255, 255)  # blanco

            render_temp = fuente_texto.render(linea, True, color_texto)
            x = ANCHO_PANTALLA//2 - render_temp.get_width()//2
            y = y_inicio + i * 35
            texto_con_borde(screen, linea, fuente_texto, color_texto, (0, 0, 0), (x, y))

        # --- Botón arcade ---
        hover = boton_rect.collidepoint(mouse_pos)
        color_base = (200, 0, 0) if not hover else (255, 80, 80)
        sombra = (50, 0, 0)
        borde = (0, 0, 0)

        # Sombra pixelada
        pygame.draw.rect(screen, sombra, boton_rect.move(5, 5))
        pygame.draw.rect(screen, borde, boton_rect.inflate(4, 4))
        pygame.draw.rect(screen, color_base, boton_rect)

        render_boton = fuente_boton.render(texto_boton, True, (255, 255, 255))
        screen.blit(render_boton, render_boton.get_rect(center=boton_rect.center))

        pygame.display.flip()

        # --- Eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if boton_rect.collidepoint(event.pos):
                    return "startgame"

        clock.tick(60)
