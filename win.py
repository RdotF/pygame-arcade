from constants import FONT, WIDTH, HEIGHT, WIN
import pygame


def player_win(elapsed_time):

    lost_text = FONT.render(f'You win! Score: {int(elapsed_time)}', True, 'white')
    WIN.blit(lost_text, ((WIDTH - lost_text.get_width())//2,
                         (HEIGHT - lost_text.get_height())//2))
    pygame.display.flip()
    pygame.time.delay(4000)