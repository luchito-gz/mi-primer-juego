import pygame
import sys

#inicializa pygame
pygame.init()

#configuracion de la ventana
ventana = pygame.display.set_mode((800, 600))
pygame.display.set_caption("mi primer juego")

# variables
rect_x = 350
rect_y = 250
velocidad = 5

# reloj
reloj = pygame.time.Clock()


#bucle principal del juego
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
       
    teclas = pygame.key.get_pressed() #revisa que teclas estan hundidas
        
        
    if teclas [pygame.K_LEFT]:
     rect_x -= velocidad
    if teclas [pygame.K_RIGHT]:
     rect_x += velocidad
    if teclas [pygame.K_UP]:
     rect_y -= velocidad
    if teclas [pygame.K_DOWN]:
     rect_y += velocidad


            
#rellenar fondo
    ventana.fill((0, 0, 0)) #borrar con negro

#dibujamos el rectangulo
    pygame.draw.rect(
    ventana, 
    (255, 0, 0), 
    (rect_x, rect_y, 100, 100))

      
    pygame.display.update()

 #7 de abril
        
#fps
    reloj.tick(60)



