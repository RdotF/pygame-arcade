from constants import on_loose, FONT, WIN, WIDTH, HEIGHT
import pygame



def player_lost(player, elapsed_time):
    on_loose.play()
    on_loose.set_volume(0.1)
    lost_text = FONT.render(f'You lost! Score: {int(elapsed_time)}', True, 'white')
    WIN.blit(lost_text, ((WIDTH - lost_text.get_width())//2,
                         (HEIGHT - lost_text.get_height())//2))
    pygame.display.flip()
    pygame.time.delay(4000)