import pygame
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    ASTEROID_MIN_RADIUS,
    ASTEROID_KINDS,
    ASTEROID_SPAWN_RATE,
    ASTEROID_MAX_RADIUS,
)
from player import Player

def main():
    
    pygame.init()
    # Clock
    clock = pygame.time.Clock()
    dt = 0

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # New screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Create a player instance
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)

    while True:
        # Event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Black screen
        screen.fill(color="black")
        # Draw the player
        player.draw(screen)
        # Update player
        player.update(dt)
        # Refresh the display
        pygame.display.flip()

        # Cap the frame rate
        dt = clock.tick(60) / 1000 # Delta time in seconds.

if __name__ == "__main__":
    main()
