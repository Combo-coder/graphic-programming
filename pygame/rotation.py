import pygame
import math
import time

pygame.init()
IS_RUNNING = True


class Point:
    def __init__(self, pos):
        self.pos = pos
        self.rotation_angle = 2
        self.dir = 0

    def rotate(self, point):

            new_x = math.cos((self.rotation_angle * math.pi / 180) * self.dir) * (self.pos[0] - point.pos[0]) - math.sin((self.rotation_angle * math.pi / 180) * self.dir) * (self.pos[1] - point.pos[1])
            new_y = math.sin((self.rotation_angle * math.pi / 180) * self.dir) * (self.pos[0] - point.pos[0]) + math.cos((self.rotation_angle * math.pi / 180) * self.dir) * (self.pos[1] - point.pos[1])
           
            self.pos[0] = new_x + point.pos[0]
            self.pos[1] = new_y + point.pos[1]

            print(new_x, new_y)

    def move(self):
        if self.dir == 1:
            self.pos[0] += 1

        if self.dir == -1:
            self.pos[0] -= 1
        


    def draw(self, surface):
        pygame.draw.circle(surface, (225, 255, 255, 1), (self.pos[0], self.pos[1]), 5)

    
screen_surface = pygame.display.set_mode((640, 480))
point1 = Point([320, 240])
point2 = Point([100, 400])


def event_handler(events):
    for event in events:
        if event.type == pygame.QUIT:
            IS_RUNNING = False
            pygame.quit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                point1.dir = -1

            if event.key == pygame.K_RIGHT:
                point1.dir = 1
            

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT :
                point1.dir = 0


def set_coordinates(fixed_point ,tmp_point, angle, surface):

    new_x = math.cos((angle * math.pi / 180) ) * (tmp_point.pos[0] - fixed_point.pos[0]) - math.sin((angle * math.pi / 180)) * (tmp_point.pos[1] - fixed_point.pos[1])
    new_y = math.sin((angle * math.pi / 180) ) * (tmp_point.pos[0] - fixed_point.pos[0]) + math.cos((angle * math.pi / 180)) * (tmp_point.pos[1] - fixed_point.pos[1])

    tmp_point.pos[0] = new_x + fixed_point.pos[0]
    tmp_point.pos[1] = new_y + fixed_point.pos[1]

    tmp_point.draw(surface)
    pygame.draw.line(surface, (255, 255, 255), (tmp_point.pos), (fixed_point.pos), 1)


i = 0
angle = 0.01
iteration = 0

while IS_RUNNING:
    if not pygame.init():
        pygame.init()

    screen_surface.fill((0, 0, 0))

    point1.draw(screen_surface)
    point1.move()

    for i in range(360):
        set_coordinates(point1, point2, angle, screen_surface)
        angle += 0.3


  
    event_handler(pygame.event.get())

    pygame.display.flip()
