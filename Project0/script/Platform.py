import pygame
import GlobalVars as Gv
import GameLib

class Platform(pygame.sprite.Sprite):
	def __init__(self, x, y, z, scaleX, scaleY):
		super().__init__()
		iimg = pygame.image.load(Gv.platform_sprite).convert_alpha()
		self.image = pygame.transform.scale(iimg, (int(iimg.get_width() * scaleX), int(iimg.get_height() * scaleY)))
		self.box = GameLib.Box3D(x, y, z , self.image.get_width(), self.image.get_height(), 5)
		self.pos = pygame.Vector3(x, y, z)
		
		self.shadow = pygame.Surface((self.box.w, self.box.h), pygame.SRCALPHA)
		pygame.draw.rect(self.shadow, (0, 0, 0, 100), (0, 0, self.box.w, self.box.h))

		side = pygame.Surface((self.image.get_width(), self.box.d))
		pygame.draw.rect(side, (50, 50, 50), (0, 0, self.image.get_width(), self.box.d))

		self.temp = pygame.Surface((self.image.get_width(), self.image.get_height() + self.pos.z + self.box.d), pygame.SRCALPHA)
		self.temp.blit(self.shadow, (0, self.temp.get_height() - self.image.get_height()))
		self.temp.blit(side, (0, self.temp.get_height() - self.box.z - self.box.d))
		self.temp.blit(self.image, (0, 0))
		self.zIndex = 0


	def draw(self, surface):
		surface.draw(self.temp, (self.pos.x, self.pos.y -  self.box.z - self.box.d))





class World(pygame.sprite.Sprite):
	def __init__(self, z, d):
		super().__init__()
		self.box = GameLib.Box3D(-1000, -1000, z, 100000, 100000, d)
		self.zIndex = 0

	def update(self):
		pass

	def draw(self, surface):
		pass