import pygame
from constants import BG_FRAMES, WIN, FONT, FRAME_COUNT, WIDTH, HEIGHT,FPS, HIT_DAMAGE
from Player import Player
import random
import math
from controller import player_controller
from collide import hit_on_collision
from loose import player_lost
from win import player_win

pygame.init()
HEALTH_ENEMY = 5
ENEMY_WIDTH, ENEMY_HEIGHT = 125, 125
PLAYER_VELOCITY = 6
SPRITE_ENEMY = pygame.image.load('./img/Enemy1.png')
SPRITE_ENEMY = pygame.transform.scale(SPRITE_ENEMY, (ENEMY_WIDTH, ENEMY_HEIGHT))

class Enemy(Player):
    def __init__(self):
        super().__init__()
        self.image = SPRITE_ENEMY
        self.health = HEALTH_ENEMY
        self.rect.x = (WIDTH - ENEMY_WIDTH) // 2
        self.rect.y = 300 - ENEMY_HEIGHT
        self.speed = 3  # Movement speed
        self.direction = 1  # 1 for right, -1 for left
    def update(self):
        self.rect.x += self.speed * self.direction
        # Reverse direction upon hitting window edges
        if self.rect.right >= WIDTH or self.rect.left <= 0:
            self.direction *= -1  # Flip direction
class PlayerProjectile:
    def __init__(self, player):
        # Centering in player's position
        self.rect = pygame.Rect(player.rect.centerx, player.rect.top, PROJ_SIZE-3, PROJ_SIZE-5)
    def update(self, dt):
        self.rect.y -= 2+PROJ_SPEED * dt / 1000  # Move upwards
    def draw(self):
        pygame.draw.rect(WIN, 'yellow', self.rect)  # Yellow for the player's projectile
player_projectiles = []
green_projectiles = []
enemy_projectiles = []


last_attack_time = -0.0
LAST_GREEN_PROJ_SPAWN = 0.0
ATTACK_INTERVAL = 1.2
attack_initialized = False
PROJ_SPEED = 300
PROJ_SIZE = 20

GREEN_PROJ_INTERVAL = 10.0


class GreenProjectile:
    def __init__(self, x):
        self.rect = pygame.Rect(x, 0, PROJ_SIZE-5, PROJ_SIZE-5)  # Start at the top of the screen
    def update(self, dt):
        self.rect.y += 1+PROJ_SPEED * dt / 1000  # Move downwards
    def draw(self):
        pygame.draw.rect(WIN, 'green', self.rect)  # Green color for the projectile
class EnemyProjectile:
    def __init__(self, center, angle, speed):
        cx, cy = center.rect.center
        self.rect = pygame.Rect(0, 0, PROJ_SIZE, PROJ_SIZE)
        self.rect.center = (cx, cy)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
    def update(self, dt):
        self.rect.x += self.vx * dt/1000
        self.rect.y += self.vy * dt/1000
    def draw(self):
        pygame.draw.rect(WIN, 'cyan', self.rect)
def draw(enemy1, player, elapsed_time, frame_index):

    WIN.blit(BG_FRAMES[frame_index], (0, 0))
    WIN.blit(player.image, player.rect)


    health_text = FONT.render(f'HP: {player.health}', True, 'red')
    WIN.blit(health_text, (15, 15))


    time_text = FONT.render(f'Time: {int(elapsed_time)}s', True, 'white')
    WIN.blit(time_text, (WIDTH - 15 - time_text.get_width(), 15))

    enemy_health = FONT.render(f'ENEMY HEALTH: {enemy1.health}', True, 'white')
    WIN.blit(enemy_health, (WIDTH/2 - enemy_health.get_width()/2, 15))

    WIN.blit(enemy1.image, enemy1.rect)
    global enemy_projectiles

    for proj in enemy_projectiles:
        proj.draw()
    for g_proj in green_projectiles:
        g_proj.draw()
    for p_proj in player_projectiles:
        p_proj.draw()

    pygame.display.flip()


def attack(enemy):
    global enemy_projectiles

    numb = 8
    for i in range(numb):
        angle = 2 * math.pi / numb * i  # Calculate projectile angle
        proj = EnemyProjectile(center=enemy, angle=angle, speed=PROJ_SPEED)
        enemy_projectiles.append(proj)

enemy1 = Enemy()

def next_stage_function(player,elapsed_time, frame_index, dt):
    global last_attack_time, LAST_GREEN_PROJ_SPAWN, attack_initialized

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            pygame.quit()
            return False

    if 'enemy' not in globals():
        globals()['enemy'] = Enemy()
    enemy1 = globals()['enemy']

    if not attack_initialized:
        attack(enemy1)
        last_attack_time = elapsed_time
        attack_initialized = True

    if elapsed_time - last_attack_time >= ATTACK_INTERVAL:
        attack(enemy1)
        last_attack_time = elapsed_time
    enemy1.update()

    if elapsed_time - LAST_GREEN_PROJ_SPAWN >= GREEN_PROJ_INTERVAL:
        x = random.randint(0, WIDTH - PROJ_SIZE)
        green_projectiles.append(GreenProjectile(x))
        LAST_GREEN_PROJ_SPAWN = elapsed_time

    for g_proj in green_projectiles[:]:
        g_proj.update(dt)
        if g_proj.rect.colliderect(player.rect):
            player.can_shoot = True  # Grant ability to shoot
            green_projectiles.remove(g_proj) # Remove green projectile on pick up

    for p_proj in player_projectiles[:]:
        p_proj.update(dt)
        if p_proj.rect.colliderect(enemy1.rect):
            enemy1.health -= 1
            player_projectiles.remove(p_proj)
            if enemy1.health == 0:
                draw(enemy1, player, elapsed_time, frame_index)
                player_win(elapsed_time)
                # Here you can trigger a win state
                pygame.quit()
        if p_proj.rect.top < 0:  # Remove if the projectile goes off-screen
            player_projectiles.remove(p_proj)

    for proj in enemy_projectiles[:]:
        proj.update(dt)
        # Check for collision with player
        if proj.rect.colliderect(player.rect):
            player.health = hit_on_collision(player=player, HIT_DAMAGE=HIT_DAMAGE)

            enemy_projectiles.remove(proj)  # Remove the projectile on hit
            if player.health <= 0:
                player_lost(player, elapsed_time)  # Handle player loss
                pygame.quit()



    #CONTROLLER
    keys = pygame.key.get_pressed()
    player_controller(player=player, keys=keys)
    if keys[pygame.K_SPACE] and player.can_shoot:
        # Shoot a projectile
        player_projectiles.append(PlayerProjectile(player))
        player.can_shoot = False



    for proj in enemy_projectiles:
        proj.update(dt/1000)
    draw(enemy1, player, elapsed_time, frame_index)



    return True