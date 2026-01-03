import pygame
from pygame.locals import *
import GlobalVars as Gv
import Player
from Gamelib import Matrix2
import Blocks
import Map


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(Gv.GAME_CAPTION)
        self.running = True
        self.screen = pygame.display.set_mode(Gv.WINDOW_SIZE)
        self.clock = pygame.time.Clock()
        self.tile = pygame.image.load(Gv.tile)

        player = Player.Player(50, 10)

        blocks = []
        m, p = Map.m1
        for i in range(len(m)):
            for j in range(len(m[i])):
                if m[i][j] >= 0:
                    blocks.append(Blocks.SampleBlock(p[0] + i, p[1] + j, m[i][j]))

        self.allObjs = pygame.sprite.Group()
        self.allObjs.add(player, *blocks)
        
        solidBlocks = pygame.sprite.Group()
        solidBlocks.add(*blocks)
        Gv.solidBlocks = solidBlocks


    def run(self):
        while self.running:
            Gv.delta = self.clock.tick(Gv.FPS) / 1000
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
            self.allObjs.update()
            self.draw()
        pygame.quit()

    def draw(self):
        self.screen.fill((255, 255, 255))
        self.screen.blit(self.tile, (0, 0))
        for obj in sorted(self.allObjs, key=lambda o: (o.box.z, (Gv.Rotate90Matrix * list(o.pos2))[1] + o.box.z)):
            isoBox = Gv.IsoBox * obj.box.pos
            isoBox = (isoBox[0] - obj.offset[0], isoBox[1] - obj.offset[1], isoBox[2])
            self.screen.blit(obj.sprite, (isoBox[0], isoBox[1] - isoBox[2]))
        
        pygame.display.flip()




if __name__ == '__main__':
    Game().run()