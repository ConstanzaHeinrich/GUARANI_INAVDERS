import pygame
import sys
from config import *

def menu_inicio(screen, fondo):
    """
    Pantalla de inicio con el mismo estilo que la intro.
    Mantiene mayúsculas y minúsculas originales, texto grande pero contenido.
    """

    # 🎨 Fuentes arcade estilo intro
    fuente_titulo = pygame.font.Font("fuentes/pressstart2p.ttf", 36)
    fuente_texto = pygame.font.Font("fuentes/pressstart2p.ttf", 20)
    fuente_boton = pygame.font.Font("fuentes/pressstart2p.ttf", 22)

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

    # --- Textos principales ---
    titulo = "GUARANI INVADERS"
    subtitulo = "¡Oñepyrũ la batalla contra los mosquitos del Chaco!"
    frase = "Prepárate héroe... ¡ndaipóri karaí ni chipa que te salve!"

    # --- Botón grande ---
    texto_boton = "▶ Start Game"
    boton_rect = pygame.Rect(ANCHO_PANTALLA//2 - 200, 500, 400, 100)

    anim_color = 0
    anim_direccion = 1

    while True:
        screen.blit(fondo, (0, 0))
        mouse_pos = pygame.mouse.get_pos()

        # --- Animación del color del botón ---
        anim_color += anim_direccion * 3
        if anim_color > 120 or anim_color < 0:
            anim_direccion *= -1
        color_animado = (min(255, max(0, 200 + anim_color)), 0, 0)

        # --- Barra superior negra ---
        pygame.draw.rect(screen, (0, 0, 0), (0, 0, ANCHO_PANTALLA, 80))

        # --- Título centrado (idéntico a la intro) ---
        texto_con_sombra(screen, titulo, fuente_titulo, (255, 255, 0), (0, 0, 0), 25)

        # --- Subtítulo y frase centrados ---
        render_sub = fuente_texto.render(subtitulo, True, (255, 255, 255))
        ancho_sub = render_sub.get_width()
        if ancho_sub > ANCHO_PANTALLA - 100:  # Si se pasa del ancho, reducimos tamaño
            fuente_texto = pygame.font.Font("fuentes/pressstart2p.ttf", 18)
            render_sub = fuente_texto.render(subtitulo, True, (255, 255, 255))
        texto_con_borde(screen, subtitulo, fuente_texto, (255, 255, 255), (0, 0, 0),
                        (ANCHO_PANTALLA//2 - render_sub.get_width()//2, 240))

        render_frase = fuente_texto.render(frase, True, (255, 255, 255))
        ancho_frase = render_frase.get_width()
        if ancho_frase > ANCHO_PANTALLA - 100:
            fuente_texto = pygame.font.Font("fuentes/pressstart2p.ttf", 18)
            render_frase = fuente_texto.render(frase, True, (255, 255, 255))
        texto_con_borde(screen, frase, fuente_texto, (255, 255, 255), (0, 0, 0),
                        (ANCHO_PANTALLA//2 - render_frase.get_width()//2, 290))

        # --- Botón arcade grande ---
        hover = boton_rect.collidepoint(mouse_pos)
        color_base = color_animado if hover else (150, 0, 0)
        sombra = (50, 0, 0)
        borde = (0, 0, 0)

        # Sombra pixelada
        pygame.draw.rect(screen, sombra, boton_rect.move(5, 5))
        pygame.draw.rect(screen, borde, boton_rect.inflate(4, 4))
        pygame.draw.rect(screen, color_base, boton_rect)

        # Texto del botón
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
                    return True

        clock.tick(30)
