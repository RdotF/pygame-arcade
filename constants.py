import pygame
from load_gif import load_and_prepare_gif
# — INIT —


pygame.init()
WIDTH, HEIGHT = 1000, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Space Dodge')
FONT = pygame.font.SysFont("comicsans", 32)


BG_PATH = './img/space.gif'
PLAYER_WIDTH, PLAYER_HEIGHT = 60, 85
PLAYER_VELOCITY = 6
HEALTH = 3
HIT_DAMAGE = 1
PROJECTILE_WIDTH, PROJECTILE_HEIGHT = 7, 20
PROJECTILE_VELOCITY = 5
FPS = 60
NEXT_STAGE = False


# — ASSETS —
SPRITE = pygame.image.load('./img/ship-sprite.png')
SPRITE = pygame.transform.scale(SPRITE, (PLAYER_WIDTH, PLAYER_HEIGHT))
on_hit  = pygame.mixer.Sound('./sounds/laughter.wav')
on_hit.set_volume(0.2)
on_loose = pygame.mixer.Sound('./sounds/boom.wav')
on_loose.set_volume(0.1)

BG_FRAMES = load_and_prepare_gif(BG_PATH)
FRAME_COUNT = len(BG_FRAMES)