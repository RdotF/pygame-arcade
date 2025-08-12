import pygame
from PIL import Image
import time
import random

# — INIT —
pygame.init()
WIDTH, HEIGHT = 1000, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Space Dodge')
FONT = pygame.font.SysFont("comicsans", 32)

# — CONSTANTS —
BG_PATH = './img/space.gif'
PLAYER_WIDTH, PLAYER_HEIGHT = 60, 85
PLAYER_VELOCITY = 6
HEALTH = 3
HIT_DAMAGE = 1
PROJECTILE_WIDTH, PROJECTILE_HEIGHT = 7, 20
PROJECTILE_VELOCITY = 5
FPS = 60

# — ASSETS —
SPRITE = pygame.image.load('./img/ship-sprite.png')
SPRITE = pygame.transform.scale(SPRITE, (PLAYER_WIDTH, PLAYER_HEIGHT))
on_hit  = pygame.mixer.Sound('./sounds/laughter.wav')
on_loose = pygame.mixer.Sound('./sounds/boom.wav')


# — PRELOAD GIF ONCE —
def load_and_prepare_gif(path):
    pil_gif = Image.open(path)
    frames = []
    for i in range(pil_gif.n_frames):
        pil_gif.seek(i)
        frame = pil_gif.convert("RGBA")
        surf = pygame.image.fromstring(frame.tobytes(), frame.size, frame.mode)
        surf = pygame.transform.scale(surf, (WIDTH, HEIGHT))
        frames.append(surf)
    return frames

BG_FRAMES = load_and_prepare_gif(BG_PATH)
FRAME_COUNT = len(BG_FRAMES)


# — PLAYER CLASS —
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = SPRITE
        self.rect  = self.image.get_rect()
        self.health = HEALTH
        self.rect.x = random.randrange(100, WIDTH - PLAYER_WIDTH)
        self.rect.y = HEIGHT - PLAYER_HEIGHT


# — DRAW FUNC —
def draw(player, elapsed_time, projectiles, frame_index):
    # Background
    WIN.blit(BG_FRAMES[frame_index], (0, 0))
    # Player
    WIN.blit(player.image, player.rect)
    # Health
    health_text = FONT.render(f'HP: {player.health}', True, 'red')
    WIN.blit(health_text, (15, 15))
    # Timer
    time_text = FONT.render(f'Time: {int(elapsed_time)}s', True, 'white')
    WIN.blit(time_text, (WIDTH - 15 - time_text.get_width(), 15))
    # Projectiles
    for p in projectiles:
        pygame.draw.rect(WIN, "cyan", p)
    pygame.display.flip()


# — COLLISION & LOSS HANDLERS —
def hit_on_collision(player):
    if player.health != 1:
        on_hit.play()
    player.health -= HIT_DAMAGE
    return player.health

def player_lost(player, elapsed_time):
    on_loose.play()
    lost_text = FONT.render(f'You lost! Score: {int(elapsed_time)}', True, 'white')
    WIN.blit(lost_text, ((WIDTH - lost_text.get_width())//2,
                         (HEIGHT - lost_text.get_height())//2))
    pygame.display.flip()
    pygame.time.delay(4000)


# — MAIN LOOP —
def main():
    clock = pygame.time.Clock()
    player = Player()
    projectiles = []
    start_time = time.time()
    projectile_timer = 0
    projectile_interval = 2000  # ms
    frame_index = 0
    run = True

    while run:
        dt = clock.tick(FPS) #ms since last tick
        projectile_timer += dt
        elapsed_time = time.time() - start_time

        # spawn projectiles
        if projectile_timer > projectile_interval:
            for _ in range(random.randint(1, 6)):
                x = random.randint(0, WIDTH - PROJECTILE_WIDTH)
                projectiles.append(pygame.Rect(x, -PROJECTILE_HEIGHT,
                                               PROJECTILE_WIDTH, PROJECTILE_HEIGHT))
            projectile_timer = 0
            projectile_interval = max(220, projectile_interval - 180)

        # events
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                run = False

        # controller
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.rect.x > 0:
            player.rect.x -= PLAYER_VELOCITY
        if keys[pygame.K_RIGHT] and player.rect.x < WIDTH - PLAYER_WIDTH:
            player.rect.x += PLAYER_VELOCITY
        if keys[pygame.K_UP] and player.rect.y > 0:
            player.rect.y -= PLAYER_VELOCITY
        if keys[pygame.K_DOWN] and player.rect.y < HEIGHT - PLAYER_HEIGHT:
            player.rect.y += PLAYER_VELOCITY

        #detect collisions
        hit = False
        for p in projectiles[:]:
            p.y += PROJECTILE_VELOCITY
            if p.y > HEIGHT:
                projectiles.remove(p)
            elif p.colliderect(player):
                projectiles.remove(p)
                hit = True
                break

        if hit:
            hp = hit_on_collision(player)
            if hp == 0:
                draw(player, elapsed_time, projectiles, frame_index) # update hp
                player_lost(player, elapsed_time)
                break


        draw(player, elapsed_time, projectiles, frame_index)

        # advance GIF frame
        frame_index = (frame_index + 1) % FRAME_COUNT

    pygame.quit()

if __name__ == "__main__":
    main()