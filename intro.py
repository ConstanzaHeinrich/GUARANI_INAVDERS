import pygame, sys
from config import *

def intro_juego(screen, fondo):
    pygame.font.init()
    clock = pygame.time.Clock()
    
        # 🎵 Música de fondo
    pygame.mixer.init()
    pygame.mixer.music.load("sonidos/intro.ogg")  # Ruta del archivo
    pygame.mixer.music.set_volume(0.6)            # Volumen (0.0 a 1.0)
    pygame.mixer.music.play(-1)                   # Repetir en bucle


    # 🎨 Fuente retro estilo arcade
    fuente_titulo = pygame.font.Font("fuentes/pressstart2p.ttf", 36)
    fuente_texto = pygame.font.Font("fuentes/pressstart2p.ttf", 20)
    fuente_boton = pygame.font.Font("fuentes/pressstart2p.ttf", 18)

    historia = [
        "Sos dueño de una estancia en el Chaco...",
        "y tenés que ir a controlar tu ganado.",
        "Pero en el camino, tu Toyota Hilux 2026 se descompone.",
        "Quedan 50 km para llegar, y estás sin señal.",
        "Decidís caminar bajo el sol chaqueño.",
        "No tenés repelente, pero sí un spray abuelita.",
        "¡Apurate antes de que te coman los mosquitos!"
    ]

    # ✍️ Variables para el efecto de escritura
    indice_linea = 0
    texto_actual = ""
    velocidad_texto = 25  # milisegundos por letra
    ultimo_tiempo = pygame.time.get_ticks()
    historia_completa = False

    # 🟥 Botones
    ancho_btn, alto_btn = 250, 70
    boton_siguiente = pygame.Rect(ANCHO_PANTALLA//2 - ancho_btn - 30, ALTO_PANTALLA - 120, ancho_btn, alto_btn)
    boton_reglas = pygame.Rect(ANCHO_PANTALLA//2 + 30, ALTO_PANTALLA - 120, ancho_btn, alto_btn)

    eleccion = None
    continuar = False

    # 🧩 Función para texto con borde pixelado
    def texto_con_borde(surface, texto, font, color_texto, color_borde, pos):
        """Dibuja texto blanco con borde negro estilo pixel-art"""
        x, y = pos
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            borde = font.render(texto, True, color_borde)
            surface.blit(borde, (x + dx, y + dy))
        texto_render = font.render(texto, True, color_texto)
        surface.blit(texto_render, (x, y))

    # 🧩 Función para título con sombra
    def texto_con_sombra(surface, texto, font, color, sombra, y):
        """Renderiza texto centrado con sombra (para el título principal)"""
        render = font.render(texto, True, color)
        sombra_render = font.render(texto, True, sombra)
        x = (ANCHO_PANTALLA - render.get_width()) // 2
        surface.blit(sombra_render, (x + 3, y + 3))
        surface.blit(render, (x, y))

    while not continuar:
        screen.blit(fondo, (0, 0))

        # --- Barra superior estilo consola ---
        pygame.draw.rect(screen, (0, 0, 0), (0, 0, ANCHO_PANTALLA, 80))

        # 🎯 Título centrado
        texto_con_sombra(screen, "GUARANI INVADERS", fuente_titulo, (255, 255, 0), (0, 0, 0), 25)

        # --- Efecto de escritura ---
        ahora = pygame.time.get_ticks()
        if not historia_completa and ahora - ultimo_tiempo > velocidad_texto:
            ultimo_tiempo = ahora
            if indice_linea < len(historia):
                linea_completa = historia[indice_linea]
                if len(texto_actual) < len(linea_completa):
                    texto_actual += linea_completa[len(texto_actual)]
                else:
                    indice_linea += 1
                    texto_actual = ""
            else:
                historia_completa = True

        # --- Dibujar texto con borde ---
        y_base = 180
        for i in range(indice_linea):
            texto = historia[i]
            render_temp = fuente_texto.render(texto, True, (255, 255, 255))
            x = ANCHO_PANTALLA//2 - render_temp.get_width()//2
            y = y_base + i*40
            texto_con_borde(screen, texto, fuente_texto, (255, 255, 255), (0, 0, 0), (x, y))

        if not historia_completa and indice_linea < len(historia):
            texto = texto_actual
            render_temp = fuente_texto.render(texto, True, (255, 255, 255))
            x = ANCHO_PANTALLA//2 - render_temp.get_width()//2
            y = y_base + indice_linea*40
            texto_con_borde(screen, texto, fuente_texto, (255, 255, 255), (0, 0, 0), (x, y))

        # --- Botones retro ---
        if historia_completa:
            mouse_pos = pygame.mouse.get_pos()

            def draw_btn(rect, texto):
                hover = rect.collidepoint(mouse_pos)
                color_base = (200, 0, 0) if not hover else (255, 80, 80)
                color_borde = (0, 0, 0)
                sombra = (50, 0, 0)

                # Sombrado pixelado
                pygame.draw.rect(screen, sombra, rect.move(5, 5))
                pygame.draw.rect(screen, color_borde, rect.inflate(4, 4))
                pygame.draw.rect(screen, color_base, rect)

                txt_render = fuente_boton.render(texto, True, (255, 255, 255))
                screen.blit(txt_render, txt_render.get_rect(center=rect.center))

            draw_btn(boton_siguiente, "▶ Siguiente")
            draw_btn(boton_reglas, "📜 Reglas")

        pygame.display.flip()

        # --- Eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if historia_completa:
                    if boton_siguiente.collidepoint(event.pos):
                        eleccion = "siguiente"
                        continuar = True
                    elif boton_reglas.collidepoint(event.pos):
                        eleccion = "reglas"
                        continuar = True

        clock.tick(60)
        
    pygame.mixer.music.fadeout(1000)  # se desvanece en 1 segundo



    return eleccion
