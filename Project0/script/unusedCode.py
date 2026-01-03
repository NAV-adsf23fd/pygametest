def collisionCheck(key):
	for obj in Gv.renderList:
		if  obj is self: continue

		if self.box.collidebox(obj.box):
			if self.pos.z >= obj.pos.z + obj.box.d:
				pass

			elif self.pos.z + self.box.d <= obj.pos.z:
				pass


			else:
				if key == 'vertical':
					if self.direction.y > 0:
						self.box.bottom = obj.box.top
					elif self.direction.y < 0:
						self.box.top = obj.box.bottom
					self.pos.y = self.box.y

				if key == 'horizontal':
					if self.direction.x > 0:
						self.box.right = obj.box.left
					elif self.direction.x < 0:
						self.box.left = obj.box.right
					self.pos.x = self.box.x

		else:
			pass


def move():
	# MOVE X
	self.pos.x += self.direction.x * self.INIT_SPEED[0] * delta
	self.box.x = math.ceil(self.pos.x) if self.direction.x >= 0 else math.floor(self.pos.x)
	collisionCheck('horizontal')
	self.box.x = self.pos.x

	# MOVE Y
	self.pos.y += self.direction.y * self.INIT_SPEED[0] * delta
	self.box.y = math.ceil(self.pos.y) if self.direction.y >= 0 else math.floor(self.pos.y)
	collisionCheck('vertical')
	self.box.y = self.pos.y