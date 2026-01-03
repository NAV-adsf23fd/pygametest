class Matrix2:
	__slots__ = ('a', 'b', 'c', 'd')
	def __init__(self, a, b, c, d):
		self.a = a
		self.b = b
		self.c = c
		self.d = d

	def __mul__(self, x):
		if isinstance(x, (int, float)):
			return Matrix2(self.a*x, self.b*x, self.c*x, self.d*x)
		elif isinstance(x, (list, tuple)) and len(x) == 2:
			return type(x)((self.a*x[0] + self.b*x[1], self.c*x[0] + self.d*x[1]))
		return NotImplemented
	
	def __rmul__(self, x):
		if isinstance(x, (int, float)):
			return self.__mul__(x)
		return NotImplemented

	def __repr__(self):
		return f"⎡ {self.a}  {self.b} ⎤\n⎣ {self.c}  {self.d} ⎦"

	def det(self):
		return self.a * self.d - self.b * self.c

	def inverse(self):
		return (1/self.det()) * Matrix2(self.d, -self.b, -self.c, self.a)



class Matrix3:
	__slots__ = ('matrix')
	def __init__(self, r1, r2, r3):
		self.matrix = (tuple(r1), tuple(r2), tuple(r3))

	def __mul__(self, x):
		if isinstance(x, (int, float)):
			rows = [[i*x for i in r] for r in self.matrix]
			return Matrix3(*rows)
		elif isinstance(x, (list, tuple)) and len(x) == 3:
			return type(x)([sum([x[i] * r[i] for i in range(3)]) for r in self.matrix])
		return NotImplemented

	def __rmul__(self, x):
		if isinstance(x, (int, float)):
			return self.__mul__(x)
		return NotImplemented

	def __repr__(self):
		return (f"⎡ {' '.join(map(str, self.matrix[0]))} ⎤\n⎢ {' '.join(map(str, self.matrix[1]))} ⎥\n⎣ {' '.join(map(str, self.matrix[2]))} ⎦")

	def det(self):
		a1, a2, a3 = self.matrix[0]
		b1, b2, b3 = self.matrix[1]
		c1, c2, c3 = self.matrix[2]
		return a1*b2*c3 + a2*b3*c1 + a3*b1*c2 - c1*b2*a3 - c2*b3*a1 - c3*b1*a2

	def inverse(self):
		return (1/self.det()) * Matrix3(*self.matrix)





class Box3D:
	__slots__ = ("x", "y", "z", "w", "h", "d")
	def __init__(self, x, y, z, w, h, d):
		self.x = x
		self.y = y
		self.z = z
		self.w = w
		self.h = h
		self.d = d

	@property
	def left(self): return self.x

	@property
	def right(self): return self.x + self.w

	@property
	def top(self): return self.y

	@property
	def bottom(self): return self.y + self.h

	@property
	def front(self): return self.z + self.d

	@property
	def back(self): return self.z

	@property
	def center(self):
		return (
		self.x + self.w / 2,
		self.y + self.h / 2,
		self.z + self.d / 2
		)

	@property
	def pos(self):
		return (self.x, self.y, self.z)

	@left.setter
	def left(self, v): self.x = v

	@right.setter
	def right(self, v): self.x = v - self.w

	@top.setter
	def top(self, v): self.y = v

	@bottom.setter
	def bottom(self, v): self.y = v - self.h

	@front.setter
	def front(self, v): self.z = v - self.d

	@back.setter
	def back(self, v): self.z = v

	@center.setter
	def center(self, pos):
		cx, cy, cz = pos
		self.x = cx - self.w / 2
		self.y = cy - self.h / 2
		self.z = cz - self.d / 2


	def collide(self, other):
		return (
		self.left   < other.right  and
		self.right  > other.left   and
		self.top    < other.bottom and
		self.bottom > other.top    and
		self.front  > other.back   and
		self.back   < other.front
		)

	def move(self, dx, dy, dz):
		return Box3D(
		self.x + dx,
		self.y + dy,
		self.z + dz,
		self.w, self.h, self.d
		)

	def move_ip(self, dx, dy, dz):
		self.x += dx
		self.y += dy
		self.z += dz



	def __repr__(self):
		return f"<box({self.x}, {self.y}, {self.z}, {self.w}, {self.h}, {self.d})>"



