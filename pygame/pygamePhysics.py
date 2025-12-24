import pygame, sys
import math

pygame.init()


# constants
WIDTH = 1200
HEIGHT = 700
IS_RUNNING  = True
FPS = 60
SPEED_X = 3
SPACE_BOTTOM = 1

# code de jeu
screen = pygame.display.set_mode((WIDTH, HEIGHT))
time = pygame.time.Clock()



# elements
x = y = 100
vel_x = 0
vel_y = 0
acc = 0.5

platforms = []

player = pygame.Surface((25, 65))
player_rect = player.get_rect()
player_rect.x = 100
player_rect.y = 100


platform = pygame.Surface((150, 60))
platform_rect = platform.get_rect()
platform_rect.y = 250
platform_rect.x = 500

platform2 = pygame.Surface((150, 60))
platform_rect2 = platform.get_rect()
platform_rect2.y = 380
platform_rect2.x = 356

platform3 = pygame.Surface((150, 60))
platform_rect3 = platform.get_rect()
platform_rect3.y = 250
platform_rect3.x = 250

platform4 = pygame.Surface((150, 60))
platform_rect4 = platform.get_rect()
platform_rect4.y = 410
platform_rect4.x = 216

platform5 = pygame.Surface((150, 60))
platform_rect5 = platform.get_rect()
platform_rect5.y = 138
platform_rect5.x = 791

platform6 = pygame.Surface((150, 60))
platform_rect6 = platform.get_rect()
platform_rect6.y = 398
platform_rect6.x = 16



platforms.append(platform_rect)
platforms.append(platform_rect2)
platforms.append(platform_rect3)
platforms.append(platform_rect4)
platforms.append(platform_rect5)
platforms.append(platform_rect6)

col = {"top": False,"bottom": False,"left": False,"right": False,}

def collision(ply, platf):
	
	if ply.colliderect(platf):

		if ply.bottom >= platf.top and ply.bottom < platf.bottom:
			if math.fabs(ply.right - platf.left) > math.fabs(platf.top - ply.bottom) and math.fabs(ply.left - platf.right) > math.fabs(platf.top - ply.bottom):
				ply.bottom = platf.top
				col['bottom'] = True
			else:
				if math.fabs(ply.right - platf.left) > math.fabs(ply.left - platf.right):
					ply.left = platf.right
					col['left'] = True
				else:
					ply.right = platf.left
					col["right"] = True

		if ply.top <= platf.bottom and ply.top >= platf.top:
			if math.fabs(ply.right - platf.left) > math.fabs(platf.bottom - ply.top ) and math.fabs(ply.left - platf.right) > math.fabs(platf.bottom - ply.top):
				ply.top = platf.bottom
				col['top'] = True
			else:
				if math.fabs(ply.right - platf.left) > math.fabs(ply.left - platf.right):
					ply.left = platf.right
					col['left'] = True
				else:
					ply.right = platf.left
					col["right"] = True

	else:
		col['bottom'] = False
		col['top'] = False
		col['left'] = False
		col['right'] = False

while IS_RUNNING:
	screen.fill('red')
	
	for evt in pygame.event.get():
		if evt.type == pygame.QUIT:
			IS_RUNNING = False
			

		if evt.type == pygame.KEYDOWN:
			if evt.key == pygame.K_ESCAPE:
				IS_RUNNING = False

			if evt.key == pygame.K_RIGHT:
				vel_x = SPEED_X

			if evt.key == pygame.K_LEFT:
				vel_x = -SPEED_X

			if evt.key == pygame.K_UP and col['bottom']:
				vel_y = -10
				print(vel_y)

		if evt.type == pygame.KEYUP:
			if evt.key == pygame.K_RIGHT or evt.key == pygame.K_LEFT:
				vel_x = 0

	vel_y += acc
	
	for platf in platforms:
		collision(player_rect, platf)
		# horizontal_collision(player_rect, platf)
		
		if col["bottom"] or col["top"]:
			vel_y = 0
			print(vel_y)

		if col['right'] or col['left']:
			vel_x = 0

		pygame.draw.rect(screen, (168, 54, 205), platf)

	player_rect.y += vel_y
	player_rect.x += vel_x
	pygame.draw.rect(screen, (0, 125, 0), player_rect)

	pygame.display.update()
	time.tick(FPS)

pygame.quit()
sys.exit()