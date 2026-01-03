import pygame
from pygame.locals import *
import GlobalVars as Gv
import GameLib
import math


class Player(pygame.sprite.Sprite):
	def __init__(self, x, y):
		super().__init__()
		self.image = pygame.image.load(Gv.player_sprite).convert_alpha()
		self.shadow = pygame.image.load(Gv.player_shadow).convert_alpha()
		self.pos = pygame.Vector3(x, y, 0)
		self.box = GameLib.Box3D(x, y, 0, 10, 4, 12)
		self.shadowRect = pygame.Rect(x, y, self.box.w, self.box.h)
		

		self.direction = pygame.Vector3(0, 0, 0)
		self.INIT_SPEED = (10, 200) #(move, jump)
		self.velocity = [0, 0] #(2d, z)
		self.acceleration = [400, -900] #(2d, z)

		#self.groundZ = 0
		self.on_ground = True
		self.zIndex = 2

		self.movementMap = {
			K_w: lambda: self.direction.update(self.direction.x, -1, 0),
			K_s: lambda: self.direction.update(self.direction.x, 1, 0),
			K_a: lambda: self.direction.update(-1, self.direction.y, 0),
			K_d: lambda: self.direction.update(1, self.direction.y, 0),
		}

	def update(self):
		self.move()

	def draw(self, surface):
		temp = pygame.Surface((100, 16 + self.pos.z), pygame.SRCALPHA)
		temp.blit(self.shadow, (0, temp.get_height() - 4))
		temp.blit(self.image, (0, 0))

		surface.draw(temp, (self.pos.x, self.pos.y - temp.get_height() + self.box.h))

	def move(self):
		delta = Gv.delta
		keys = pygame.key.get_pressed()
		self.direction.update(0, 0, 0)

		for key, fn in self.movementMap.items():
			if keys[key]: fn()

		if keys[K_SPACE] and self.on_ground:
			self.velocity[1] = self.INIT_SPEED[1]
			self.on_ground = False

		self.velocity[1] += self.acceleration[1] * delta
		self.box.z += self.velocity[1] * delta

		if self.direction.length() > 0:
			self.direction = self.direction.normalize()
			self.pos += self.direction * self.INIT_SPEED[0] * delta
			self.box.x = self.pos.x
			self.box.y = self.pos.y

		for obj in Gv.renderList:
			if  obj is self: continue

			elif self.box.collidebox(obj.box):
				resolve_collision(self, obj.box)

		self.pos.x = self.box.x
		self.pos.y = self.box.y
		self.pos.z = self.box.z




def resolve_collision(a, b):
    dx = min(a.box.right - b.left, b.right - a.box.left)
    dy = min(a.box.bottom - b.top, b.bottom - a.box.top)
    dz = min(a.box.front - b.back, b.front - a.box.back)

    oldVel = a.velocity[1]

    if dx < dy and dx < dz:
        a.box.x += -dx if a.box.center[0] < b.center[0] else dx
    elif dy < dz:
        a.box.y += -dy if a.box.center[1] < b.center[1] else dy
    else:
        a.box.z += -dz if a.box.center[2] < b.center[2] else dz
        a.velocity[1] = 0
        if oldVel < 0:
            a.on_ground = True