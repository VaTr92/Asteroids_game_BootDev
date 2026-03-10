import sys
import pygame
from asteroid import Asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = updatable, drawable, shots
    AsteroidField.containers = updatable
    Asteroid.containers = updatable, drawable, asteroids
    Player.containers = updatable, drawable
    Asteroid_field_1 = AsteroidField()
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
        updatable.update(dt)
        p1.shooting_cooldown -= dt
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        for asteroid in asteroids:
            if asteroid.collides_with(p1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        hodiny.tick(60)
        dt = hodiny.get_time() / 1000

  #  print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
  #  print(f"Screen width: {SCREEN_WIDTH}")
  #  print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()