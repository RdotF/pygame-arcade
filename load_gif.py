from PIL import Image
import pygame
WIDTH, HEIGHT = 1000, 700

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
