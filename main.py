import pygame
import time
import random

#TO DO
#sound when lost
#HEALTH
#gif to bg

#multiple files for better architecture



#TEXT
pygame.font.init()

#SCREEN
WIDTH, HEIGHT = 1000, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
#RUN DISPLAY
pygame.display.set_caption('Space Dodge')

#pygame.transform.scale(pygame.image.load(...), (WIDTH, HEIGHT))
BG = pygame.image.load('./img/bg.jpg')

#PLAYER
PLAYER_WIDTH = 60
PLAYER_HEIGHT = 85
PLAYER_VELOCITY = 6
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = SPRITE
        self.rect = self.image.get_rect()
        # Random starting position
        self.rect.x = random.randrange(100, WIDTH - PLAYER_WIDTH)
        self.rect.y = HEIGHT - PLAYER_HEIGHT  # Keep player at the bottom initiall
#SPRITE
SPRITE = pygame.image.load('./img/ship-sprite.png')
SPRITE = pygame.transform.scale(SPRITE, (PLAYER_WIDTH, PLAYER_HEIGHT))


FONT = pygame.font.SysFont("comicsans", 32)

#PROJECTILE
PROJECTILE_WIDTH = 7
PROJECTILE_HEIGHT = 20
PROJECTILE_VELOCITY = 5


def draw(player, elapsed_time, projectiles):
    #load to the top left corner of the screen
    WIN.blit(BG, (0,0))
    #load character
    WIN.blit(player.image, player.rect)
    #load timer
    time_text = f'Time: {round(elapsed_time)}s'
    time_text_render = FONT.render(time_text, 1, "white")
    time_text_width, time_text_height = FONT.size(time_text)
    WIN.blit(time_text_render, (WIDTH-15-time_text_width, 15))
    #load projectiles
    for p in projectiles:
        pygame.draw.rect(WIN, "white", p)

    pygame.display.update()

def main():
    run = True
    player = Player()
    #TIME CONSTRAINT SO THE LOOP RUNS SLOWER
    clock = pygame.time.Clock()

    start_time = time.time()
    elapsed_time = 0

    projectile_increment = 2000
    projectile_count = 0

    projectiles = []
    hit = False
    while run:
        projectile_count += clock.tick(60) #time since the last tick | fps
        elapsed_time = time.time() - start_time

        if projectile_count > projectile_increment:
            for _ in range(random.randrange(1,5)):
                projectile_x = random.randint(3,WIDTH-3-PROJECTILE_WIDTH)
                projectile = pygame.Rect(projectile_x, -PROJECTILE_HEIGHT, PROJECTILE_WIDTH, PROJECTILE_HEIGHT)
                projectiles.append(projectile)
            #after generating projectiles every 2000s - reset the count and decrease the increment
            projectile_count = 0
            projectile_increment = max(220, projectile_increment - 180)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        #CONTROLLER
        keys = pygame.key.get_pressed() #list of all the pressed keys
        if ( keys[pygame.K_LEFT] or keys[pygame.K_a] ) and player.rect.x - PLAYER_VELOCITY >= 0: #left arrow
            player.rect.x -= PLAYER_VELOCITY
        if ( keys[pygame.K_RIGHT] or keys[pygame.K_d] ) and player.rect.x + PLAYER_VELOCITY + player.rect.width <= WIDTH:
            player.rect.x += PLAYER_VELOCITY
        if ( keys[pygame.K_UP] or keys[pygame.K_w] ) and player.rect.y  - PLAYER_VELOCITY >= 0:
            player.rect.y -= PLAYER_VELOCITY
        if (keys[pygame.K_DOWN] or keys[pygame.K_s] ) and player.rect.y + PLAYER_VELOCITY + player.rect.height <= HEIGHT:
            player.rect.y += PLAYER_VELOCITY


        for p in projectiles[:]: #making a copy
            p.y += PROJECTILE_VELOCITY
            if p.y > HEIGHT:
                projectiles.remove(p)
            elif p.colliderect(player):
                projectiles.remove(p)
                hit = True
                break
        if hit:
            lost_text = FONT.render(f'You lost! ----- Score: {round(elapsed_time)}', 1, 'white')
            WIN.blit(lost_text, (WIDTH//2 - lost_text.get_width()/2, HEIGHT//2 - lost_text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(4000) #4s
            break
        draw(player, elapsed_time, projectiles)

    pygame.quit()

if __name__ == "__main__":
    main()