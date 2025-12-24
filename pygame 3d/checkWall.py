"""
	Raycasting test for a '3d' like game using pygame
"""
import math
import pygame


MAP_SIZE = [16, 12]
IS_RUNNING = True
TILE_SIZE = 45

SCREEN_HEIGHT = (MAP_SIZE[1]) * TILE_SIZE
SCREEN_WIDTH = (MAP_SIZE[0]) * TILE_SIZE


game_map = [

    [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1],
    [0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [0,1,0,1,0,1,1,0,0,0,0,0,0,0,0,1],
    [0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,1,0,0,1,0,1,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,0,1,0,1,0,0,1,1,1,0,0,0,0,1],
    [1,0,0,1,0,0,1,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,0,0,0,1,1,1,0,1,0,0,0,1],
    [1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,0,0,0,0,1,1,1,0,1,1,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],

]


class Point():
    def __init__(self, x, y):
        self.pos_x = x
        self.pos_y = y
        self.dir = 'none'

    def move(self):
        if self.dir == 'up':
            self.pos_y -= 1
        if self.dir == 'down':
            self.pos_y += 1
        if self.dir == 'left':
            self.pos_x -= 1
        if self.dir == 'right':
            self.pos_x += 1



def normalize(x_start, y_start, x_end, y_end):

    #get distance between source and destination
    distance_x = x_end - x_start
    distance_y = y_end - y_start

    # normalize the distance
    distance = math.sqrt(distance_x * distance_x + distance_y * distance_y)
    distance_x /= distance
    distance_y /= distance

    return [distance_x, distance_y]


def cast(ray_start, ray_end, world_map):

    normalize_dir_x, normalize_dir_y = normalize(point1.pos_x, point1.pos_y, point2.pos_x, point2.pos_y) 

    if normalize_dir_x == 0 or normalize_dir_y == 0:
        normalize_dir_x = normalize_dir_y = 100000000
    delta_unit_x = math.sqrt( 1 + (normalize_dir_y / normalize_dir_x) * (normalize_dir_y / normalize_dir_x) )
    delta_unit_y = math.sqrt( 1 + (normalize_dir_x / normalize_dir_y) * (normalize_dir_x / normalize_dir_y) )

   
    step_x = 0
    step_y = 0

    map_x = ray_start[0] // TILE_SIZE
    map_y = ray_start[1] // TILE_SIZE

    ray_length_x = 0
    ray_length_y = 0

    if (ray_end[0] > ray_start[0]):
        step_x = 1
        ray_length_x = (map_x + 1 - (ray_start[0] / TILE_SIZE)) * delta_unit_x

    elif (ray_end[0] < ray_start[0]):
        step_x = -1
        ray_length_x = ((ray_start[0] / TILE_SIZE) - map_x) * delta_unit_x


    if (ray_end[1] > ray_start[1]):
        step_y = 1
        ray_length_y = (map_y + 1 - (ray_start[1] / TILE_SIZE)) * delta_unit_y

    elif (ray_end[1] < ray_start[1]):
        step_y = -1
        ray_length_y = ((ray_start[1] / TILE_SIZE) - map_y) * delta_unit_y
    
    hit_wall = False
    distance = 0
    max_distance = 100

    while(not hit_wall and distance < max_distance):


        if (ray_length_x < ray_length_y):
            map_x += step_x
            distance = ray_length_x
            ray_length_x += delta_unit_x

        else:
            map_y += step_y
            distance = ray_length_y
            ray_length_y += delta_unit_y


        if (map_x >= 0 and map_x < MAP_SIZE[0] and map_y >= 0 and map_y < MAP_SIZE[1]):
            if (world_map[map_y][map_x] == 1):
                hit_wall = True                

    intersection_point_x =  ray_start[0] + normalize_dir_x * distance * TILE_SIZE
    intersection_point_y =  ray_start[1] + normalize_dir_y * distance * TILE_SIZE

    #print(intersection_point_x, intersection_point_y)

    return [intersection_point_x, intersection_point_y]



pygame.init()


point1 = Point(0, 0)
point2 = Point(300, 90)


#intersection = cast([point1.pos_x, point1.pos_y], [point2.pos_x, point2.pos_y], game_map, delta_unit_x, delta_unit_y)


#cast([point1.pos_x, point1.pos_y], [point2.pos_x, point2.pos_y], game_map)

screen_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

while IS_RUNNING:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            IS_RUNNING = False
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                point1.dir = 'left'

            if event.key == pygame.K_RIGHT:
                point1.dir = 'right'
                
            if event.key == pygame.K_UP:
                point1.dir = 'up'

            if event.key == pygame.K_DOWN:
                point1.dir = 'down'

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or  event.key == pygame.K_RIGHT or event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                point1.dir = 'none'

    point1.move()


    screen_surface.fill((0,0,0))

    for y in range(MAP_SIZE[1]):
        for x in range(MAP_SIZE[0]):
            if (game_map[y][x] == 1):
                pygame.draw.rect(screen_surface, ('blue'), pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            else:
                pygame.draw.rect(screen_surface, ('white'), pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE), 1)

    pygame.draw.circle(screen_surface, ('red'), (point1.pos_x, point1.pos_y), 3)
    pygame.draw.circle(screen_surface, ('green'), (point2.pos_x, point2.pos_y), 3)

    pygame.draw.line(screen_surface, ('yellow'), (point1.pos_x, point1.pos_y), (point2.pos_x, point2.pos_y))
    pygame.draw.circle(screen_surface, 'cyan', cast([point1.pos_x, point1.pos_y], [point2.pos_x, point2.pos_y], game_map), 5, 1)

    pygame.display.flip()
    pygame.display.update()
        
pygame.quit()