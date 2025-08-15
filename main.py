import pygame
import time
import random
from Player import Player
from constants import WIDTH, HEIGHT, WIN, FONT, BG_PATH, PLAYER_WIDTH, PLAYER_HEIGHT, PLAYER_VELOCITY, HEALTH, HIT_DAMAGE, PROJECTILE_WIDTH, PROJECTILE_HEIGHT, PROJECTILE_VELOCITY, FPS, NEXT_STAGE, SPRITE, on_hit, on_loose, BG_FRAMES, FRAME_COUNT
from next_stage import next_stage_function
from controller import player_controller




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
        on_hit.set_volume(0.2)
    player.health -= HIT_DAMAGE
    return player.health

def player_lost(player, elapsed_time):
    on_loose.play()
    on_loose.set_volume(0.1)
    lost_text = FONT.render(f'You lost! Score: {int(elapsed_time)}', True, 'white')
    WIN.blit(lost_text, ((WIDTH - lost_text.get_width())//2,
                         (HEIGHT - lost_text.get_height())//2))
    pygame.display.flip()
    pygame.time.delay(4000)



def draw_on_next():
    next_text = FONT.render(f'Good job! Now prepare', True, 'white')
    WIN.blit(next_text, ((WIDTH - next_text.get_width())//2,
                         (HEIGHT - next_text.get_height())//2))
    pygame.display.flip()
    pygame.time.delay(3500)
    return True
    #declare new loop

# — MAIN LOOP —
def main():

    global NEXT_STAGE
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

        elapsed_time = time.time() - start_time

        if not NEXT_STAGE:
            if int(elapsed_time) == 20:
                projectiles = []
                projectile_timer = 0
                NEXT_STAGE = draw_on_next()
            else:
                projectile_timer += dt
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
            player_controller(player=player, keys=keys)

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

        else:
            player.health = 3
            next_stage_function(player, elapsed_time, frame_index)
        frame_index = (frame_index + 1) % FRAME_COUNT





    pygame.quit()

if __name__ == "__main__":
    main()