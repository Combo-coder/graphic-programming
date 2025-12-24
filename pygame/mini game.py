import pygame

WORLD_TILE_WIDTH = 16
WORLD_TILE_HEIGHT = 12


class World:
    def __init__(self):
        self.world_setup = [
           
           #new world (16 * 12)
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000111111110000000000000000011111111",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1111111111100000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1000000000000000000000000000000000000001",
            "1111111111111111111111111111111111111111",


            # Old world (32 * 24)
            # "10000000000000000001",
            # "20000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "11100000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "10000000000000000001",
            # "11111111111111111111",

        ]

    def draw_world(self, screen):
        for i in range(len(self.world_setup)):
            for j in range(len(self.world_setup[i])):
                if self.world_setup[i][j] == "1":
                    pygame.draw.rect(screen, "orange", pygame.Rect(int(j) * WORLD_TILE_WIDTH, int(i)*WORLD_TILE_HEIGHT, WORLD_TILE_WIDTH, WORLD_TILE_HEIGHT))

class Player:
    def __init__(self, x, y, width, height):
        self.player_surface = pygame.Rect(x, y, width, height)
        self.mv_up = False
        self.mv_down = False
        self.mv_left = False
        self.mv_right = False


    def draw(self, screen):
        pygame.draw.rect(screen,"red",self.player_surface)


    def move(self):
        if self.mv_down:
            self.player_surface.y += 1

        if self.mv_up:
            self.player_surface.y -= 1
        if self.mv_left:
            self.player_surface.x -= 1

        if self.mv_right:
            self.player_surface.x += 1


class Game:
    def __init__(self):
        self.is_running = True
        self.screen = pygame.display.set_mode((640, 480))
        pygame.display.set_caption("bob game")
        self.player = Player(320, 240, WORLD_TILE_WIDTH, WORLD_TILE_WIDTH)
        self.game_world = World()

    def update(self):
        self.screen.fill("cyan")
        self.input_handler(pygame.event.get())
        self.player.draw(self.screen)
        self.game_world.draw_world(self.screen)

        pygame.display.flip()
        pygame.display.update()
        


    def input_handler(self ,inputs):
        self.player.move()
        for evt in inputs:
            if evt.type == pygame.QUIT:
                self.is_running = False

            
            if evt.type == pygame.KEYDOWN:
                if evt.key == pygame.K_DOWN:
                    self.player.mv_down = True

                if evt.key == pygame.K_UP:
                    self.player.mv_up = True

                if evt.key == pygame.K_LEFT:
                    self.player.mv_left = True

                if evt.key == pygame.K_RIGHT:
                    self.player.mv_right = True

            if evt.type == pygame.KEYUP:
                if evt.key == pygame.K_DOWN:
                    self.player.mv_down = False

                if evt.key == pygame.K_UP:
                    self.player.mv_up = False


                if evt.key == pygame.K_LEFT:
                    self.player.mv_left = False


                if evt.key == pygame.K_RIGHT:
                    self.player.mv_right = False



def main_program():
    pygame.init()
    game = Game()
    while game.is_running:
        game.update()

    pygame.quit()


main_program()