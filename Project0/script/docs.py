'''
import pygame
from pygame.locals import *

BLACK = (0, 0, 0)
GRAY = (127, 127, 127)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
background = GRAY
key_dict = {K_k:BLACK, K_r:RED, K_g:GREEN, K_b:BLUE, K_y:YELLOW, K_c:CYAN, K_m:MAGENTA, K_w:WHITE}

pygame.init()
screen = pygame.display.set_mode((640, 240))
running = True
while(running):
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		if event.type == pygame.KEYDOWN:
			if event.key in key_dict:
				background = key_dict[event.key]
				caption = 'background color = ' + str(background)
				pygame.display.set_caption(caption)
			screen.fill(background)
			pygame.display.update()
pygame.quit()
'''
'''
import pygame
from pygame.locals import *

size = 640, 320
width, height = size
GREEN = (150, 255, 150)
RED = (255, 0, 0)

pygame.init()
screen = pygame.display.set_mode(size)
running = True
ball = pygame.image.load('/home/van/Documents/Pygame/Project0/asset/player-pos.png')
rect = ball.get_rect()
speed = [2, 2]

while running:
	for event in pygame.event.get():
		if event.type == QUIT:
			running = False
	rect = rect.move(speed)
	if rect.left < 0 or rect.right > width:
		speed[0] = -speed[0]
	if rect.top < 0 or rect.bottom > height:
		speed[1] = -speed[1]
	screen.fill(GREEN)
	pygame.draw.rect(screen, RED, rect, 1)
	screen.blit(ball, rect)
	pygame.display.update()
pygame.quit()
'''

'''
import pygame
from pygame.locals import *

RED = (255, 0, 0)
GRAY = (127, 127, 127)
BLUE = (0, 0, 255)
start = (0, 0)
size = (0, 0)
rect_list = []
drawing = False
running = True
screen = pygame.display.set_mode((640, 320))
while running:
	for event in pygame.event.get():
		if event.type == QUIT: running = False
		elif event.type == MOUSEBUTTONDOWN:
			start = event.pos
			size = 0, 0
			drawing = True
		elif event.type == MOUSEBUTTONUP:
			event = event.pos
			size = end[0] - start[0], end[1] - start[1]
			drawing = False
			rect = pygame.Rect(start, size)
			rect_list.append(rect)
		elif event.type == MOUSEMOTION and drawing:
			end = event.pos 
			size = end[0] - start[0], end[1] - start[1]
	print(size)
	screen.fill(GRAY)
	for rect in rect_list:
		pygame.draw.rect(screen, RED, rect, 3)
	pygame.draw.rect(screen, BLUE, (start, size), 1)
	pygame.display.update()
pygame.quit()
'''
'''
import pygame
from pygame.locals import *

RED = (255, 0, 0)
GRAY = (127, 127, 127)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
points = []
drawing = False
running = True
screen = pygame.display.set_mode((640, 320))
while running:
	for event in pygame.event.get():
		if event.type == QUIT: running = False
		elif event.type == MOUSEBUTTONDOWN:
			points.append(event.pos)
			drawing = True
		elif event.type == MOUSEBUTTONUP:
			drawing = False
		elif event.type == MOUSEMOTION and drawing:
			points[-1] = event.pos
		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE:
				if len(points) > 0:
					points.pop()

	screen.fill(GRAY)
	if len(points) > 1:
		rect = pygame.draw.lines(screen, RED, True, points, 3)
		pygame.draw.rect(screen, GREEN, rect, 1)
	pygame.display.update()
pygame.quit()
'''
'''
import pygame
from pygame.locals import *
SIZE = 500, 200
RED = (255, 0, 0)
GRAY = (150, 150, 150)
pygame.init()
screen = pygame.display.set_mode(SIZE)
rect = Rect(50, 60, 200, 80)
print(f'x={rect.x}, y={rect.y}, w={rect.w}, h={rect.h}')
print(f'left={rect.left}, top={rect.top}, right={rect.right}, bottom={rect.bottom}')
print(f'center={rect.center}')
running = True
while running:
	for event in pygame.event.get():
		if event.type == QUIT:
			running = False
	screen.fill(GRAY)
	pygame.draw.rect(screen, RED, rect)
	pygame.display.flip()
pygame.quit()
'''
'''
import pygame
from pygame.locals import *
from pygame.rect import *
RED = (255, 0, 0)
GRAY = (127, 127, 127)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
running = True
moving = False
rect = Rect(50, 60, 200, 80)
screen = pygame.display.set_mode((500, 200))
pygame.init()
while running:
	for event in pygame.event.get():
		if event.type == QUIT:
			running = False
		elif event.type == MOUSEBUTTONDOWN:
			if rect.collidepoint(event.pos):
				moving = True
		elif event.type == MOUSEBUTTONUP:
			moving = False
		elif event.type == MOUSEMOTION and moving:
			rect.move_ip(event.rel)
	screen.fill(GRAY)
	pygame.draw.rect(screen, RED, rect)
	if moving:
		pygame.draw.rect(screen, BLUE, rect, 4)
	pygame.display.flip()
pygame.quit()
'''
'''
import pygame
import math, sys, os
from pygame.locals import *
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (150, 150, 150)
pygame.init()
w, h = 640, 240
screen = pygame.display.set_mode((w, h))
running = True
module = sys.modules['__main__']
path, name = os.path.split(module.__file__)
path = os.path.join(path, '/home/van/Documents/Pygame/Project0/asset/player-pos.png')
img0 = pygame.image.load(path)
img0.convert()
# draw a green border around img0
rect0 = img0.get_rect()
pygame.draw.rect(img0, GREEN, rect0, 1)
center = w//2, h//2
img = img0
rect = img.get_rect()
rect.center = center
angle = 0
scale = 1

mouse = pygame.mouse.get_pos()
while running:
	for event in pygame.event.get():
		if event.type == QUIT:
			running = False
		if event.type == KEYDOWN:
			if event.key == K_r:
				if event.mod & KMOD_SHIFT:
					angle -= 10
				else:
					angle += 10
				img = pygame.transform.rotozoom(img0, angle, scale)
			elif event.key == K_s:
				if event.mod & KMOD_SHIFT:
					scale /= 1.1
				else:
					scale *= 1.1
				img = pygame.transform.rotozoom(img0, angle, scale)
			elif event.key == K_o:
				img = img0
				angle = 0
				scale = 1
			elif event.key == K_h:
				img = pygame.transform.flip(img, True, False)
			elif event.key == K_v:
				img = pygame.transform.flip(img, False, True)
			elif event.key == K_l:
				img = pygame.transform.laplacian(img)
			elif event.key == K_2:
				img = pygame.transform.scale2x(img)
			rect = img.get_rect()
			rect.center = center
		elif event.type == MOUSEMOTION:
			mouse = event.pos
			x = mouse[0] - center[0]
			y = mouse[1] - center[1]
			d = math.sqrt(x ** 2 + y ** 2)
			angle = math.degrees(-math.atan2(y, x))
			scale = abs(50 * d / w)
			img = pygame.transform.rotozoom(img0, angle, scale)
			rect = img.get_rect()
			rect.center = center
		screen.fill(GRAY)
		screen.blit(img, rect)
		pygame.draw.rect(screen, RED, rect, 1)
		
		pygame.draw.line(screen, GREEN, center, mouse, 1)
		pygame.draw.circle(screen, RED, center, 6, 1)
		pygame.draw.circle(screen, RED, mouse, 6, 1)
		pygame.display.update()
pygame.quit()
'''

