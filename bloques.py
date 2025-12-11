import pygame
import random
import sys

pygame.init()

#VENTANA
ANCHO = 500 #VARIABLE
ALTO = 600 #VARIABLE
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego simple con arrays")

#JUGADOR
player_x = ANCHO // 2 # VARIABLE
player_y = ALTO - 50 # VARIABLE
player_size = 40 # VARIABLE
player_vel = 5 # VARIABLE

#ARRAYS
obstaculos = [] # ARRAY (LISTA)

#RELOJ
clock = pygame.time.Clock()
running = True #VARIABLE (para controlar el juego)

#BUCLE PRINCIPAL
while running: # BUCLE WHILE
    clock.tick(60)
    
    #EVENTOS
    for e in pygame.event.get(): #BUCLE FOR
        if e.type == pygame.QUIT: #CONDICIONAL IF
            running = False
    
    #MOVER JUGADOR
    teclas = pygame.key.get_pressed() # VARIABLE
    if teclas[pygame.K_LEFT]: # CONDICIONAL IF
        player_x -= player_vel
    if teclas[pygame.K_RIGHT]: # CONDICIONAL IF
        player_x += player_vel
    
    # límites
    if player_x < 0: # CONDICIONAL IF
        player_x = 0
    if player_x > ANCHO - player_size: # CONDICIONAL IF
        player_x = ANCHO - player_size
    
    #CREAR OBSTÁCULOS
    if random.random() < 0.02: # CONDICIONAL IF
        x = random.randint(0, ANCHO - 30) # VARIABLES
        y = -30
        tamaño = 30
        vel = 4
        obstaculos.append([x, y, tamaño, vel]) # AGREGADO AL ARRAY
    
    #ACTUALIZAR OBSTÁCULOS
    for obs in obstaculos: # BUCLE FOR
        obs[1] += obs[3] # VARIABLE modificada
    
    # eliminar los que salen de pantalla
    obstaculos = [o for o in obstaculos if o[1] < ALTO + 40]
    # ↑ BUCLE INTERNO (list comprehension) + CONDICIONAL
    
    #COLISIONES
    jugador_rect = pygame.Rect(player_x, player_y, player_size,
                                player_size)
    for o in obstaculos: # BUCLE FOR
        obs_rect = pygame.Rect(o[0], o[1], o[2], o[2])
        if jugador_rect.colliderect(obs_rect): # CONDICIONAL IF
            print("GAME OVER")
            pygame.quit()
            sys.exit()
    
    #DIBUJAR
    pantalla.fill((20, 20, 20))
    pygame.draw.rect(pantalla, (0, 120, 255), (player_x, player_y,
                                               player_size, player_size))
    for o in obstaculos: # BUCLE FOR
        pygame.draw.rect(pantalla, (255, 50, 50), (o[0], o[1], o[2], o[2]))
    
    pygame.display.flip()

pygame.quit()
