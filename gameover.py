import pygame
import sys
from config import *

def mostrar_game_over(screen, fondo, j):
    """
    Pantalla de Game Over con estética retro igual que la intro y start game.
    Título con sombra, texto pixelado y botones arcade.
    Retorna 'reiniciar' o 'salir' según la elección del jugador.
    """

    # 🎨 Fuentes retro arcade
    fuente_titulo = pygame.font.Font("fuentes/pressstart2p.ttf", 36)
    fuente_texto = pygame.font.Font("fuentes/pressstart2p.ttf", 18)
    fuente_boton = pygame.font.Font("fuentes/pressstart2p.ttf", 20)

    clock = pygame.time.Clock()

    # --- Funciones auxiliares ---
    def texto_con_borde(surface, texto, font, color_texto, color_borde, pos):
        """Texto blanco con borde negro pixelado"""
        x, y = pos
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            borde = font.render(texto, True, color_borde)
            surface.blit(borde, (x + dx, y + dy))
        render = font.render(texto, True, color_texto)
        surface.blit(render, (x, y))

    def texto_con_sombra(surface, texto, font, color, sombra, y):
        """Texto con sombra centrado tipo intro"""
        render = font.render(texto, True, color)
        sombra_render = font.render(texto, True, sombra)
        x = (ANCHO_PANTALLA - render.get_width()) // 2
        surface.blit(sombra_render, (x + 3, y + 3))
        surface.blit(render, (x, y))

    # --- Mensaje principal según las vidas ---
    if j.vidas <= 0:
        mensaje = "¡Aninati kp... emanoma katu!"
    elif j.vidas < 3:
        mensaje = "¡Nde vale! Pero ndepya’e rupinde."
    else:
        mensaje = "¡Eikoite, ejogua héroe del Chaco pe!"

    # --- Configuración de botones ---
    opciones = [
        {"texto": "▶ Reiniciar", "accion": "reiniciar"},
        {"texto": "✖ Salir", "accion": "salir"}
    ]

    ancho_btn, alto_btn = 300, 80
    separacion = 40
    inicio_y = 450
    botones = []
    for i, opcion in enumerate(opciones):
        x = ANCHO_PANTALLA//2 - ancho_btn//2
        y = inicio_y + i * (alto_btn + separacion)
        rect = pygame.Rect(x, y, ancho_btn, alto_btn)
        botones.append((rect, opcion["texto"], opcion["accion"]))

    while True:
        screen.blit(fondo, (0, 0))
        mouse_pos = pygame.mouse.get_pos()

        # --- Barra superior negra ---
        pygame.draw.rect(screen, (0, 0, 0), (0, 0, ANCHO_PANTALLA, 80))

        # --- Título centrado con sombra amarilla ---
        texto_con_sombra(screen, "GAME OVER", fuente_titulo, (255, 255, 0), (0, 0, 0), 25)

        # --- Mensaje principal ---
        render_msj = fuente_texto.render(mensaje, True, (255, 255, 255))
        x = ANCHO_PANTALLA//2 - render_msj.get_width()//2
        texto_con_borde(screen, mensaje, fuente_texto, (255, 255, 255), (0, 0, 0), (x, 250))

        # --- Botones arcade ---
        for rect, texto, accion in botones:
            hover = rect.collidepoint(mouse_pos)
            color_base = (200, 0, 0) if not hover else (255, 80, 80)
            sombra = (50, 0, 0)
            borde = (0, 0, 0)

            # Sombra pixelada
            pygame.draw.rect(screen, sombra, rect.move(5, 5))
            pygame.draw.rect(screen, borde, rect.inflate(4, 4))
            pygame.draw.rect(screen, color_base, rect)

            render_btn = fuente_boton.render(texto, True, (255, 255, 255))
            screen.blit(render_btn, render_btn.get_rect(center=rect.center))

        pygame.display.flip()

        # --- Manejo de eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for rect, texto, accion in botones:
                    if rect.collidepoint(event.pos):
                        return accion

        clock.tick(60)
