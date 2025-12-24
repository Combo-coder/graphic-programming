
import pygame

pygame.init()

#Program's con,stants

WIDTH = 480
HEIGHT = 640


x = y = 0


def input(event, pos_x, pos_y):
    if event.key == pygame.K_RIGHT:
        pos_x += 1
        print('pos_x : ', x)

    if evt.key == pygame.K_LEFT:
        pos_x -= 1
        print('pos_x : ', x)

    if event.key == pygame.K_UP:
        pos_y += 1
        print('pos_y : ', y)

    if evt.key == pygame.K_DOWN:
        pos_y -= 1
        print('pos_y : ', y)

    return (pos_x, pos_y)


screen = pygame.display.set_mode((WIDTH, HEIGHT))

is_running = True

while is_running:
    for evt in pygame.event.get():
        if evt.type == pygame.QUIT:
            is_running = False
        if evt.type == pygame.KEYDOWN:
            x, y = input(evt, x, y)
            if evt.key == pygame.K_ESCAPE:
                is_running = False

pygame.quit()