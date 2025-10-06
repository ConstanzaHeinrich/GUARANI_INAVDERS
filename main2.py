import pygame, sys, time
from pygame_config import *
from config import *
from player import Jugador, Laser
from mosquito import Mosquito
from explosion import Explosion
from avion import Avion, Avion_IAE
from power_up import PowerUp
from gameover import mostrar_game_over
from chipa import Chipa
from startgame import menu_inicio
from intro import intro_juego


pygame.init()
pygame.display.set_caption("EL EXTERMINADOR")

screen = pantalla_config()
clock = clock_config()

fondo = pygame.image.load("imagenes/fondo_nivel_1.png").convert()
fondo = pygame.transform.scale(fondo, screen.get_size())

# 🟢 Nueva función: mostrar texto “NIVEL X” con pausa
def mostrar_nivel(screen, nivel):
    fuente = pygame.font.Font("fuentes/pressstart2p.ttf", 40)
    texto = f"NIVEL {nivel}"
    color_texto = (255, 255, 255)
    color_borde = (0, 0, 0)

    # --- Función interna para borde pixelado ---
    def texto_con_borde(surface, texto, font, color_texto, color_borde, pos):
        x, y = pos
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            borde = font.render(texto, True, color_borde)
            surface.blit(borde, (x + dx, y + dy))
        render = font.render(texto, True, color_texto)
        surface.blit(render, (x, y))

    # --- Fondo oscuro semitransparente ---
    overlay = pygame.Surface((ANCHO_PANTALLA, ALTO_PANTALLA))
    overlay.set_alpha(150)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    # --- Texto centrado ---
    render_temp = fuente.render(texto, True, color_texto)
    x = ANCHO_PANTALLA // 2 - render_temp.get_width() // 2
    y = ALTO_PANTALLA // 2 - render_temp.get_height() // 2
    texto_con_borde(screen, texto, fuente, color_texto, color_borde, (x, y))

    pygame.display.flip()
    time.sleep(1)  # pausa de 1 segundo


def game():
    score = 1000
    nivel_actual = 1
    jugador = Jugador(screen_rect=screen.get_rect())

    grupo_jugador = pygame.sprite.GroupSingle()
    grupo_jugador.add(jugador)

    grupo_mosquito = pygame.sprite.Group()
    grupo_power_up = pygame.sprite.Group()
    grupo_chipa = pygame.sprite.Group()
    grupo_explosion = pygame.sprite.Group()
    grupo_avion = pygame.sprite.Group()

    # --- EVENTOS ---
    spaw_mosquito_time = 2000
    SPAWN_MOSQUITO = pygame.USEREVENT + 1
    pygame.time.set_timer(SPAWN_MOSQUITO, spaw_mosquito_time)

    AUMENTAR_SPAWN_TIME = pygame.USEREVENT + 4
    pygame.time.set_timer(AUMENTAR_SPAWN_TIME, 15000)

    SPAWN_AVION = pygame.USEREVENT + 2
    pygame.time.set_timer(SPAWN_AVION, 10000)

    SPAWN_AVION_IAE = pygame.USEREVENT + 3
    pygame.time.set_timer(SPAWN_AVION_IAE, 16000)

    SUBIR_NIVEL = pygame.USEREVENT + 5
    pygame.time.set_timer(SUBIR_NIVEL, 10000)

    SPAWN_POWER_UP = pygame.USEREVENT + 6
    pygame.time.set_timer(SPAWN_POWER_UP, 20000)

    SPAWN_CHIPA = pygame.USEREVENT + 7
    pygame.time.set_timer(SPAWN_CHIPA, 20000)

    # --- HUD ---
    def dibujar_vidas(surface, vidas):
        fuente = pygame.font.SysFont(None, 28)
        txt = fuente.render(f"Vidas: {vidas}", True, (235, 235, 235))
        surface.blit(txt, (10, 10))

    def dibujar_score(surface, score):
        fuente = pygame.font.SysFont(None, 28)
        txt = fuente.render(f"Score: {score}", True, (235, 235, 235))
        surface.blit(txt, (10, 30))

    def dibujar_nivel(surface, nivel):
        fuente = pygame.font.SysFont(None, 28)
        txt = fuente.render(f"Nivel: {nivel}", True, (235, 235, 235))
        surface.blit(txt, (10, 50))

    running = True
    while running:
        j = grupo_jugador.sprite

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == SPAWN_MOSQUITO:
                for nivel in range(nivel_actual):
                    mosquito = Mosquito()
                    grupo_mosquito.add(mosquito)

            elif event.type == SPAWN_AVION:
                avion = Avion()
                grupo_avion.add(avion)
                chipa = Chipa()
                grupo_chipa.add(chipa)

            elif event.type == SPAWN_AVION_IAE:
                avion = Avion_IAE()
                grupo_avion.add(avion)

            elif event.type == AUMENTAR_SPAWN_TIME:
                if spaw_mosquito_time > 0:
                    spaw_mosquito_time -= 200
                else:
                    spaw_mosquito_time = 1500
                print(spaw_mosquito_time)

            elif event.type == SUBIR_NIVEL:
                nivel_actual += 1
                mostrar_nivel(screen, nivel_actual)  # 💥 muestra “NIVEL X” 1 segundo

            elif event.type == SPAWN_POWER_UP:
                power_up = PowerUp()
                grupo_power_up.add(power_up)

            elif event.type == SPAWN_CHIPA:
                chipa = Chipa()
                grupo_chipa.add(chipa)

        # --- Actualizaciones ---
        grupo_jugador.update()
        grupo_mosquito.update()
        grupo_explosion.update()
        grupo_avion.update()
        grupo_power_up.update()
        grupo_chipa.update()

        # --- Colisiones ---
        hits = pygame.sprite.groupcollide(grupo_jugador.sprite.lasers_group, grupo_mosquito, True, True)
        for _, enemigos_tocados in hits.items():
            for enemigo in enemigos_tocados:
                score += 25
                grupo_explosion.add(Explosion(enemigo.rect.center, size=(100, 100)))

        if j:
            hit = pygame.sprite.spritecollide(j, grupo_mosquito, True, collided=pygame.sprite.collide_mask)
            hit_power_up = pygame.sprite.spritecollide(j, grupo_power_up, True, collided=pygame.sprite.collide_mask)
            hit_chipa = pygame.sprite.spritecollide(j, grupo_chipa, True, collided=pygame.sprite.collide_mask)

            if hit and not j.esta_invensible():
                j.recibir_daño()
            elif hit_power_up:
                if j.laser_delay > 100:
                    j.laser_delay -= 50
                print("delay reducido", j.laser_delay)
            elif hit_chipa:
                j.vidas += 1
                print("vida aumentada a:", j.vidas)

        if j and (j.vidas <= 0 or score <= 0):
            choice = mostrar_game_over(screen, fondo, j)
            if choice == "salir":
                print(choice)
                pygame.quit()
                sys.exit()
                return False
            elif choice == "reiniciar":
                return True

        for mosquito in grupo_mosquito:
            if mosquito.rect.top > ALTO_PANTALLA:
                score -= 50
                mosquito.kill()

        # --- Dibujar todo ---
        screen.blit(fondo, (0, 0))

        if j and j.esta_invensible():
            if (pygame.time.get_ticks() // 100) % 2 == 0:
                grupo_jugador.draw(screen)
        else:
            grupo_jugador.draw(screen)

        grupo_jugador.sprite.lasers_group.draw(screen)
        grupo_avion.draw(screen)
        grupo_power_up.draw(screen)
        grupo_mosquito.draw(screen)
        grupo_explosion.draw(screen)
        grupo_chipa.draw(screen)

        if j:
            dibujar_vidas(screen, j.vidas)
            dibujar_score(screen, score)
            dibujar_nivel(screen, nivel_actual)

        pygame.display.flip()
        clock.tick(60)

    return False


# --- FLUJO PRINCIPAL ---
eleccion = intro_juego(screen, fondo)
if eleccion == "siguiente":
    if menu_inicio(screen, fondo):
        reiniciar = True
        while reiniciar:
            reiniciar = game()

elif eleccion == "reglas":
    from reglas import pantalla_reglas
    accion = pantalla_reglas(screen, fondo)
    if accion == "startgame":
        if menu_inicio(screen, fondo):
            reiniciar = True
            while reiniciar:
                reiniciar = game()

reiniciar = True
while reiniciar:
    reiniciar = game()

print(reiniciar)

pygame.quit()
sys.exit()
