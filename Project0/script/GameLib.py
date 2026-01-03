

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


    def collidebox(self, other):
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
    


