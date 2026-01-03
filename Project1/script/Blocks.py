import pygame
from Gamelib import Box3D
import GlobalVars as Gv

class SampleBlock(pygame.sprite.Sprite):
	def __init__(self, x, y, z):
		super().__init__()
		self.box = Box3D(x, y, z, 1, 1, 1)
		self.pos2 = pygame.Vector2(x, y)
		spriteSheet = pygame.image.load(Gv.blocks_asset)
		self.sprite = spriteSheet.subsurface(pygame.Rect(0, 0, 14, 15))
		self.offset = (6, 8)