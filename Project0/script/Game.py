import pygame
from pygame.locals import *
from Player import Player
from Platform import Platform
from Platform import World
import GlobalVars as Gv
from math import floor
import GameLib



class Game:
	def __init__(self):
		pygame.init()
		pygame.display.set_caption(Gv.GAME_CAPTION)
		self.running = True
		self.screen = pygame.display.set_mode(Gv.WINDOW_SIZE, RESIZABLE)
		self.mainSurface = Camera(self.screen)
		self.mainSurface.follow((-60, -60))

		self.allSprites = pygame.sprite.Group()
		self.renderManager = RenderManager()
		worldSurface = World(0, 0)
		player = Player(90, 90)
		platform = Platform(100, 100, 20, 2, 2)
		platform1 = Platform(50, 50, 40, 2, 2)
		platform2 = Platform(50, 100, 10, 2, 2)
		platform3 = Platform(150, 100, 30, 2, 2)
		platform4 = Platform(200, 100, 40, 2, 2)
		platform5 = Platform(200, 100, 60, 2, 2)
		preCursor = pygame.image.load(Gv.cursor)
		self.cursor = pygame.transform.scale_by(preCursor, 2)
		self.allSprites.add(worldSurface, platform, player, platform1, platform2, platform3, platform4, platform5)
		Gv.renderList = self.allSprites
		self.clock = pygame.time.Clock()

	def run(self):
		while self.running:
			Gv.delta = self.clock.tick(Gv.FPS)/1000
			for event in pygame.event.get():
				if event.type == QUIT:
					self.running = False
			self.allSprites.update()
			self.draw()
		pygame.quit()

	def draw(self):
		self.screen.fill((255, 255, 255))
		self.renderManager.draw(self.mainSurface)
		mousePos = pygame.mouse.get_pos()
		mouseRect = self.cursor.get_rect(center = mousePos)
		pygame.mouse.set_visible(False)
		self.screen.blit(self.cursor, mouseRect.topleft)

		pygame.display.flip()



class RenderManager:
	def __init__(self):
		pass

	def draw(self, surface):
		for obj in sorted(Gv.renderList, key=lambda o: (o.box.bottom + o.box.z + o.box.d, -(o.zIndex + o.box.y + o.box.h))):
			obj.draw(surface)


class Camera:
	def __init__(self, surface):
		self.pos = pygame.Vector2(0, 0)
		self.surface = surface

	def follow(self, targetPos):
		self.pos.update(targetPos)

	# world pos là vị trí thực tính toán trong game 
	# screen pos là vị trí hiển thị trên màn hình 
	def worldToScreen(self, worldPos):
		offset = (pygame.Vector2(worldPos) - self.pos)
		screenPos = offset * Gv.ZOOM

		# pixel perfect 
		screenPos.x = floor(screenPos.x)
		screenPos.y = floor(screenPos.y)
		return screenPos

	def draw(self, image, pos, offsetY = 0):
		screenPos = self.worldToScreen(pos)
 
		w = int(image.get_width() * Gv.ZOOM)
		h = int(image.get_height() * Gv.ZOOM)
		scaledImage = pygame.transform.scale(image, (w, h))
		self.surface.blit(scaledImage, (screenPos.x, screenPos.y - offsetY*Gv.ZOOM))






if __name__ == '__main__':
	Game().run()
