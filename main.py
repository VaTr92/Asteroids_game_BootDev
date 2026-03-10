import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player


def main():
    pygame.init()
    p1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    hodiny = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            
        screen.fill("black")
        p1.update(dt)
        p1.draw(screen)
        pygame.display.flip()
        hodiny.tick(60)
        dt = hodiny.get_time() / 1000

  #  print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
  #  print(f"Screen width: {SCREEN_WIDTH}")
  #  print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()