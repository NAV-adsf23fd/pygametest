from pathlib import Path
from Gamelib import Matrix2
from Gamelib import Matrix3

delta = 0
BASE_PATH = Path(__file__).parent.parent
ASSET = BASE_PATH / 'asset'
blocks_asset = ASSET / 'blocks.png'
player_asset = ASSET / 'player_test.png'
tile = ASSET / 'tile.png'

GAME_CAPTION = 'Project1'
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 750
WINDOW_SIZE = (WINDOW_WIDTH, WINDOW_HEIGHT)
ZOOM = 3
FPS = 60

IsoMatrix = Matrix2(6, -6, 3, 3)
RectMatrix = IsoMatrix.inverse()
IsoBox = Matrix3([6, -6, 0], [3, 3, 0], [0, 0, 8])
RectBox = IsoBox.inverse()
Rotate90Matrix = Matrix2(1, -1, 1, 1)

solidBlocks = []
