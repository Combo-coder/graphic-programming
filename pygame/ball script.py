import pygame
pygame.init()


# ------------------ Game Object ---------------------------------

class Ball():

	def __init__(self, center_x, center_y, radius):
		self.center_x = center_x
		self.center_y = center_y
		self.radius = radius
		self.mr = False
		self.ml = False
		self.md = False
		self.mu = False



	def move_r(self):
		if self.mr:
			self.center_x += 0.5


	def move_l(self):
		if self.ml:
			self.center_x -= 0.5


	def move_u(self):
		if self.mu:
			self.center_y -= 0.5


	def move_d(self):
		if self.md:
			self.center_y += 0.5


	def bounce(self, screen_height):
		
		if (self.center_y <= int(screen_height/2)):
			self.md = True
			self.mu = False

		if (self.center_y + self.radius >= screen_height):
			self.mu = True
			self.md = False



# ------------------- Game Engine --------------------------------
playing = True
SCREEN_HEIGHT = 480
SCREEN_WIDTH = 640
BLACK_COLOR = (0,0,0)
WHITE_COlOR = (225,225,225)
BlUE_COLOR = (10, 25, 200)
game_screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
player = Ball(int(SCREEN_WIDTH/2), int(SCREEN_HEIGHT/2), 30)


def draw(screen):
	
	pygame.draw.circle(screen, (BlUE_COLOR) ,(player.center_x, player.center_y), player.radius)
	
	player.move_r()
	
	player.move_l()
	
	player.bounce(SCREEN_HEIGHT)
	player.move_u()
	player.move_d()

	# update screen
	pygame.display.flip()
	screen.fill(WHITE_COlOR)


def inputs(evts):

	global playing

	for evt in evts:
		if evt.type == pygame.QUIT:
			playing = False
			
		
		# Key Down
		if evt.type == pygame.KEYDOWN:

			if evt.key == pygame.K_ESCAPE:
				playing = False

			if evt.key == pygame.K_RIGHT:
				player.mr = True

			if evt.key == pygame.K_LEFT:
				player.ml = True

		# Key up
		if evt.type == pygame.KEYUP:

			if evt.key == pygame.K_RIGHT:
				player.mr = False

			if evt.key == pygame.K_LEFT:
				player.ml = False


# ------------------- Game loop & data -----------------------------------

while playing:
	draw(game_screen)
	inputs(pygame.event.get())


pygame.quit()