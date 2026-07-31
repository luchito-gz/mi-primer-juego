import pygame
import sys
import random

# inicializa pygame
pygame.init()

# configuracion de la ventana
ANCHO, ALTO = 800, 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("mi primer juego")

# jugador
jugador = pygame.Rect(350, 250, 60, 60)
velocidad_jugador = 5

# cubos que caen
cubos = []
CANTIDAD_CUBOS = 5

def crear_cubo():
    x = random.randint(0, ANCHO - 50)
    return {"rect": pygame.Rect(x, -50, 50, 50), "vel": random.randint(3, 6)}

for _ in range(CANTIDAD_CUBOS):
    cubos.append(crear_cubo())

# control de dificultad (aumenta velocidad cada 30 seg)
tiempo_inicio = pygame.time.get_ticks()
multiplicador_velocidad = 1.0

# fuente para el texto
fuente = pygame.font.SysFont(None, 72)

# reloj
reloj = pygame.time.Clock()

# estado del juego
juego_activo = True

# bucle principal del juego
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if juego_activo:
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT]:
            jugador.x -= velocidad_jugador
        if teclas[pygame.K_RIGHT]:
            jugador.x += velocidad_jugador
        if teclas[pygame.K_UP]:
            jugador.y -= velocidad_jugador
        if teclas[pygame.K_DOWN]:
            jugador.y += velocidad_jugador

        # que no se salga de la ventana
        jugador.clamp_ip(ventana.get_rect())

        # aumentar dificultad cada 30 segundos
        if pygame.time.get_ticks() - tiempo_inicio > 30000:
            multiplicador_velocidad += 0.3
            tiempo_inicio = pygame.time.get_ticks()

        # mover y reciclar cubos
        for cubo in cubos:
            cubo["rect"].y += cubo["vel"] * multiplicador_velocidad
            if cubo["rect"].y > ALTO:
                cubo["rect"].x = random.randint(0, ANCHO - 50)
                cubo["rect"].y = -50

            # deteccion de colision
            if jugador.colliderect(cubo["rect"]):
                juego_activo = False

    # rellenar fondo
    ventana.fill((0, 0, 0))  # borrar con negro

    # dibujar cubos
    for cubo in cubos:
        pygame.draw.rect(ventana, (0, 150, 255), cubo["rect"])

    # dibujar jugador
    pygame.draw.rect(ventana, (255, 0, 0), jugador)

    # mensaje de perdiste
    if not juego_activo:
        texto = fuente.render("Perdiste", True, (255, 255, 255))
        rect_texto = texto.get_rect(center=(ANCHO // 2, ALTO // 2))
        ventana.blit(texto, rect_texto)

    pygame.display.update()

    # fps
    reloj.tick(60)