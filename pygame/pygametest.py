import pygame

pygame.init()



SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
is_running = True

screen_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

while is_running:
    
    for evt in pygame.event.get():
        if evt.type == pygame.QUIT:
            is_running = False


    pygame.display.flip()
    pygame.display.update()

pygame.quit()