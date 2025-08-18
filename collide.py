from constants import on_hit


def hit_on_collision(player, HIT_DAMAGE):

    if player.health != 1:
        on_hit.play()
        on_hit.set_volume(0.2)
    player.health -= HIT_DAMAGE
    return player.health
