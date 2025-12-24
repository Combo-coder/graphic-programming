"""
	3D-LIKE GAME LIKE DOOM USING PYGAME

Sorry, i did not add comments when i was coding that project ... that was suppose to be just a prototype
"""

import pygame
import math
import time


IS_RUNNING = True
PLAYER_RADIUS = 5
TILE = 10
MAP_SIZE = [11, 7]
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
HALF_SCREEN_HEIGHT = SCREEN_HEIGHT / 2
INFINITY = 10000


def radian(deg_angle):
    return deg_angle * math.pi / 180

def normalize(x_start, y_start, x_end, y_end):

    #get distance between source and destination
    distance_x = x_end - x_start
    distance_y = y_end - y_start

    # normalize the distance
    distance = math.sqrt(distance_x * distance_x + distance_y * distance_y)
    distance_x /= distance
    distance_y /= distance

    return [distance_x, distance_y]


class World:
    def __init__(self):
        self.map = [
            [1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,1,0,0,0,0,0,0,1],
            [1,0,0,1,0,0,1,0,1,0,1],
            [1,0,0,1,0,0,1,0,0,0,1],
            [1,0,0,0,0,0,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1],
        ]
        self.tile_size = TILE

    def show(self, surface):
        for row in range (len(self.map)):
            for col in range (len(self.map[row])):
                if self.map[row][col] == 1:
                    pygame.draw.rect(surface, 'blue', pygame.Rect(col * self.tile_size, row * self.tile_size, self.tile_size, self.tile_size))

                if self.map[row][col] == 0:
                    pygame.draw.rect(surface, 'green', pygame.Rect(col * self.tile_size, row * self.tile_size, self.tile_size, self.tile_size), 1)


class Ray:
    def __init__(self, pos, angle, length):
        self.pos = pos
        self.rotation_angle =  radian(1)
        self.dir = [ self.pos[0] + math.cos(angle) * length, self.pos[0] + math.sin(angle) * length]
        self.distance = 0

    def rotate(self, rotation_dir):
        new_x = (math.cos(self.rotation_angle * rotation_dir) * (self.dir[0] - self.pos[0]) - math.sin(self.rotation_angle * rotation_dir) * (self.dir[1] - self.pos[1]))
        new_y = (math.sin(self.rotation_angle * rotation_dir) * (self.dir[0] - self.pos[0]) + math.cos(self.rotation_angle * rotation_dir) * (self.dir[1] - self.pos[1]))

        self.dir[0] = new_x + self.pos[0]
        self.dir[1] = new_y + self.pos[1]

    def draw(self, surface):
        pygame.draw.line(surface, 'yellow', (self.pos), (self.dir), 1)


    def check_map(self, x, y, world_map):
        return world_map[ int(x)][ int(y)]


    
    def cast(self, world_map, surface):

        normalize_dir_x, normalize_dir_y = normalize(self.pos[0], self.pos[1], self.dir[0], self.dir[1])

        if normalize_dir_x == 0 :
            normalize_dir_x = 10000000000
            

        if normalize_dir_y == 0 :
            normalize_dir_y = 10000000000
        
        delta_unit_x = math.sqrt( 1 + (normalize_dir_y / normalize_dir_x) * (normalize_dir_y / normalize_dir_x) )
        delta_unit_y = math.sqrt( 1 + (normalize_dir_x / normalize_dir_y) * (normalize_dir_x / normalize_dir_y) )

        map_x = int (self.pos[0] // TILE)
        map_y = int (self.pos[1] // TILE)

        ray_length_x = 0
        ray_length_y = 0

        step_x = 0
        step_y = 0

        if (self.dir[0] > self.pos[0]):
            step_x = 1
            ray_length_x = (map_x + 1 - ( self.pos[0] / TILE ) ) * delta_unit_x

        else:
            step_x = -1
            ray_length_x = ( (self.pos[0] / TILE) - map_x) * delta_unit_x

        if (self.dir[1] > self.pos[1]):
            step_y = 1
            ray_length_y = (map_y + 1 - ( self.pos[1] / TILE ) ) * delta_unit_y


        else:
            step_y = -1
            ray_length_y = ( (self.pos[1] / TILE) - map_y) * delta_unit_y

        hit_wall = False
        max_distance = 100
        distance = 0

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
                    self.distance = distance
                else:
                    self.distance = INFINITY

        intersection_point_x = self.pos[0] + normalize_dir_x * distance * TILE
        intersection_point_y = self.pos[1] + normalize_dir_y * distance * TILE
        

        return [intersection_point_x, intersection_point_y]


class Player:
    def __init__(self, pos):
        self.pos_x = pos[0]
        self.pos_y = pos[1]
        self.dir = "none"
        self.speed = 0.5 / TILE

        self.offset_y = PLAYER_RADIUS
        self.front = [self.pos_x, self.pos_y + self.offset_y]
        self.angle = radian(1)
        self.rotation_dir = 0


    def check_direction(self):
        if self.dir == 'up':
            self.move_forward(self.move())
            

        if self.dir == "down":
            self.move_back(self.move())          

        if self.rotation_dir != 0:
            self.rotate()

        else:
            self.pos_y += 0
            self.rotation_dir = 0

    def move(self):

        #get distance between source and destination
        distance_x = self.front[0] - self.pos_x
        distance_y = self.front[1] - self.pos_y

        # normalize the distance
        distance = math.sqrt(distance_x * distance_x + distance_y * distance_y)
        distance_x /= distance
        distance_y /= distance

        return [distance_x, distance_y]
        

       
    def move_forward(self, direction):
        # move the player

        self.pos_x += direction[0] * self.speed
        self.pos_y += direction[1] * self.speed

        self.front[0] += direction[0] * self.speed
        self.front[1] += direction[1] * self.speed




    def move_back(self, direction):
        self.pos_x -= direction[0] * self.speed
        self.pos_y -= direction[1] * self.speed

        self.front[0] -= direction[0] * self.speed
        self.front[1] -= direction[1] * self.speed



    def rotate(self):

        new_x = (math.cos(self.angle * self.rotation_dir) * (self.front[0] - self.pos_x) - math.sin(self.angle * self.rotation_dir) * (self.front[1] - self.pos_y))
        new_y = (math.sin(self.angle * self.rotation_dir) * (self.front[0] - self.pos_x) + math.cos(self.angle * self.rotation_dir) * (self.front[1] - self.pos_y))

        self.front[0] = new_x + self.pos_x
        self.front[1] = new_y + self.pos_y




class Game:
    def __init__(self):
        pygame.init()
        self.screen_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        self.world_map = World()
        self.player = Player((50, 50))

        self.rays = []
        i = 60
        while i < 120:
            self.rays.append(Ray([self.player.pos_x, self.player.pos_y], radian(i), 100))
            i += 1

        self.ray_width_on_scene = SCREEN_WIDTH / len(self.rays)

        


    def process(self):
        self.player.check_direction()

        for ray in self.rays:
            ray.pos = [self.player.pos_x, self.player.pos_y]
            ray.rotate(self.player.rotation_dir)
            if self.player.dir == "up":
                ray.dir[0] += self.player.move()[0] * self.player.speed
                ray.dir[1] += self.player.move()[1] * self.player.speed

            if self.player.dir == "down":
                ray.dir[0] -= self.player.move()[0] * self.player.speed
                ray.dir[1] -= self.player.move()[1] * self.player.speed



    def draw(self):
        
        for ray in self.rays:

            ray.cast(self.world_map.map, self.screen_surface)
            
            if ray.distance != INFINITY and ray.distance != 0:
                index = self.rays.index(ray)
                wall_height = SCREEN_HEIGHT / ray.distance
                pygame.draw.rect(self.screen_surface, 'white', [index * self.ray_width_on_scene, HALF_SCREEN_HEIGHT - wall_height / 2, (self.ray_width_on_scene + 1) / 2, wall_height])
                pygame.draw.rect(self.screen_surface, 'red', [index * self.ray_width_on_scene + (self.ray_width_on_scene) / 2, HALF_SCREEN_HEIGHT - wall_height / 2, (self.ray_width_on_scene + 1) / 2, wall_height])
            else:
                pass

            


        self.world_map.show(self.screen_surface)
        pygame.draw.circle(self.screen_surface, 'red', (self.player.pos_x, self.player.pos_y), PLAYER_RADIUS)
        pygame.draw.circle(self.screen_surface, (0, 125, 125, 1), (self.player.front[0], self.player.front[1]), 2)

        pygame.draw.line(self.screen_surface, (0, 255, 255, 1), (self.player.pos_x, self.player.pos_y), (self.player.front[0], self.player.front[1]), 2)
        
        # for ray in self.rays:
        #     ray.draw(self.screen_surface)
        #     pygame.draw.circle(self.screen_surface, 'cyan', ray.cast(self.world_map.map, self.screen_surface), 3)

    
    def event_handler(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.clear()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.player.dir = 'up'

                if event.key == pygame.K_DOWN:
                    self.player.dir = 'down'

                if event.key == pygame.K_LEFT:
                    self.player.rotation_dir = -1

                if event.key == pygame.K_RIGHT:
                    self.player.rotation_dir = 1

                

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT :
                    self.player.dir = 'none'
                    self.player.rotation_dir = 0

        


    def update(self):
        
        self.screen_surface.fill((0, 0, 0))
        
        self.event_handler(pygame.event.get())
        self.process()
        self.draw()

        pygame.display.update()
        pygame.display.flip()



    def clear(self):
        IS_RUNNING = False
        pygame.quit()



# Game Loop
game = Game()

while IS_RUNNING:
    game.update()