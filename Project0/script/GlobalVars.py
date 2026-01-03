from pathlib import Path


delta = 0
BASE_PATH = Path(__file__).parent.parent
ASSET = BASE_PATH / 'asset'
platform_sprite = ASSET / 'platform.png'
player_sprite = ASSET / 'player-pos.png'
cursor = ASSET / 'cursor.png'
player_shadow = ASSET / 'player-shadow.png'

GAME_CAPTION = 'Project0'
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 750
WINDOW_SIZE = (WINDOW_WIDTH, WINDOW_HEIGHT)
ZOOM = 3
FPS = 60
renderList = []