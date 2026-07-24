import pygame
import sys

pygame.init()

# ventana
ventana = pygame.display.set_mode((800, 600))
pygame.display.set_caption("mi primer juego")

# posicion
rect_x = 350
rect_y = 250
velocidad = 5

# reloj
reloj = pygame.time.Clock()

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        rect_x -= velocidad
    if teclas[pygame.K_RIGHT]:
        rect_x += velocidad
    if teclas[pygame.K_UP]:
        rect_y -= velocidad
    if teclas[pygame.K_DOWN]:
        rect_y += velocidad

    # fondo negro
    ventana.fill((0, 0, 0))

    # cuadrado rojo
    pygame.draw.rect(ventana, (255, 0, 0), (rect_x, rect_y, 100, 100))

    # actualizar pantalla
    pygame.display.update()

    reloj.tick(60)