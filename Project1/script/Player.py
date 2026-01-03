from Gamelib import Box3D
from Gamelib import Matrix2
import pygame
from pygame.locals import *
import GlobalVars as Gv

class Player(pygame.sprite.Sprite):
	def __init__(self, x, y, z = 0):
		super().__init__()
		spriteSheet = pygame.image.load(Gv.player_asset).convert_alpha()
		self.sprite = spriteSheet.subsurface(pygame.Rect(32, 0, 32, 32))
		self.box = Box3D(x, y, z, 1, 1, 1)
		self.pos2 = pygame.Vector2(x, y)
		self.direction2 = pygame.Vector2(0, 0)
		self.onGround = True
		self.velocity = [0, 0]
		self.acceleration = (200, -100)
		self.initSpeed = (10, 20)
		self._layer = 1
		self.obstacles = [Gv.solidBlocks]
		self.offset = (15, 16)
		self.inputMap = {
			K_d: lambda: self.direction2.update(Gv.Rotate90Matrix * (self.direction2.x, -1)),
			K_a: lambda: self.direction2.update(Gv.Rotate90Matrix * (self.direction2.x, 1)),
			K_w: lambda: self.direction2.update(Gv.Rotate90Matrix * (-1, self.direction2.y)),
			K_s: lambda: self.direction2.update(Gv.Rotate90Matrix * (1, self.direction2.y)),
		}

	def move(self):
		delta = Gv.delta
		self.direction2.update(0, 0)
		keys = pygame.key.get_pressed()

		for key, fn in self.inputMap.items():
			if keys[key]: fn()


		if keys[K_SPACE] and self.onGround:
			self.velocity[1] = self.initSpeed[1]
			self.onGround = False

		self.velocity[1] += self.acceleration[1]*delta
		self.box.z += self.velocity[1]*delta

		if self.box.z <= 0:
			self.box.z = 0
			self.onGround = True

		if self.direction2.length() > 0:
			self.direction2 = self.direction2.normalize()
			self.pos2 += self.direction2 * self.initSpeed[0] * delta
			self.box.x = self.pos2.x
			self.box.y = self.pos2.y

	def collision(self):
		for group in self.obstacles:
			for obj in group:
				if self.box.collide(obj.box):
					self.resolveCollision(obj.box)


	def resolveCollision(self, obj):
		dx = min(self.box.right - obj.left, obj.right - self.box.left)
		dy = min(self.box.bottom - obj.top, obj.bottom - self.box.top)
		dz = min(self.box.front - obj.back, obj.front - self.box.back)

		oldVel = self.velocity[1]

		if dx < dy and dx < dz:
			self.box.x += -dx if self.box.center[0] < obj.center[0] else dx
		elif dy < dz:
			self.box.y += -dy if self.box.center[1] < obj.center[1] else dy
		else:
			self.box.z += -dz if self.box.center[2] < obj.center[2] else dz
		self.velocity[1] = 0
		if oldVel < 0:
			self.onGround = True


	def update(self):
		self.obstacles = [Gv.solidBlocks]
		self.move()
		self.collision()