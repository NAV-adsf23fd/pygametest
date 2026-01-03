import pygame
from math import floor
import GlobalVars as Gv

class Camera:
    def __init__(self, screen_size, zoom=1.0):
        self.zoom = zoom
        self.target_zoom = zoom
        self.zoom_speed = 6  # tốc độ zoom mượt

        self.pos = pygame.Vector2(0, 0)
        self.screen_w, self.screen_h = screen_size
        self.half = pygame.Vector2(self.screen_w / 2, self.screen_h / 2)

        # pixel-perfect (tùy chọn)
        self.pixel_perfect = False

    # đặt vị trí camera theo target
    def follow(self, target_pos):
        self.pos.update(target_pos)

    # zoom mượt (điều chỉnh target_zoom)
    def update(self, dt):
        # Lerp zoom để zoom mượt
        self.zoom += (self.target_zoom - self.zoom) * min(dt * self.zoom_speed, 1.0)

    # chuyển world → screen
    def world_to_screen(self, world_pos):
        # vector từ camera đến vật
        offset = (pygame.Vector2(world_pos) - self.pos)

        # áp dụng zoom
        screen_pos = offset * self.zoom + self.half

        # pixel-perfect snap (chỉ bật với pixel-art)
        if self.pixel_perfect:
            screen_pos.x = floor(screen_pos.x)
            screen_pos.y = floor(screen_pos.y)

        return screen_pos


    # vẽ sprite theo world coords
    def draw_sprite(self, surface, image, world_pos):
        screen_pos = self.world_to_screen(world_pos)

        # scale sprite theo zoom
        if self.zoom != 1:
            w = int(image.get_width() * self.zoom)
            h = int(image.get_height() * self.zoom)
            sprite = pygame.transform.scale(image, (w, h))
        else:
            sprite = image

        rect = sprite.get_rect(center=screen_pos)
        surface.blit(sprite, rect)


screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

player_img = pygame.image.load(Gv.player_sprite).convert_alpha()
tree_img = pygame.image.load(Gv.platform_sprite).convert_alpha()

player_pos = pygame.Vector2(100, 100)

trees = [
    pygame.Vector2(300, 300),
    pygame.Vector2(600, 200),
    pygame.Vector2(900, 500)
]

camera = Camera(screen.get_size(), zoom=1.0)
camera.pixel_perfect = True  # bật nếu bạn làm pixel-art

running = True
while running:
    dt = clock.tick(60) / 1000

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if e.type == pygame.MOUSEWHEEL:
            camera.target_zoom += e.y * 0.1

    # movement
    keys = pygame.key.get_pressed()
    vel = pygame.Vector2(0, 0)
    if keys[pygame.K_w]: vel.y -= 1
    if keys[pygame.K_s]: vel.y += 1
    if keys[pygame.K_a]: vel.x -= 1
    if keys[pygame.K_d]: vel.x += 1

    if vel.length() > 0:
        vel = vel.normalize() * 200 * dt

    player_pos += vel

    # camera follow player
    camera.follow(player_pos)
    camera.update(dt)

    # DRAW
    screen.fill((40, 140, 200))

    # draw objects through camera
    camera.draw_sprite(screen, player_img, player_pos)
    for t in trees:
        camera.draw_sprite(screen, tree_img, t)

    pygame.display.flip()

pygame.quit()


