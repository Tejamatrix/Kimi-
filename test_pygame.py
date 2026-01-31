import pygame
try:
    pygame.mixer.init()
    print("Pygame mixer initialized successfully!")
except Exception as e:
    print(f"Pygame mixer failed: {e}")
