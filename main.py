import pygame
import sys
from player import Player
from asteroid import Asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from asteroidfield import AsteroidField
from logger import log_state , log_event
from shot import Shot
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots , updatable , drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    dt = 0
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    while True:
        log_state()
        for event in pygame.event.get():
          if event.type == pygame.QUIT:
            return
        dt = clock.tick(60) / 1000.0
        updatable.update(dt)
        for asteroid in asteroids:
          if asteroid.collides_with(player):
            log_event("player_hit")
            print("Game over!")
            sys.exit()
        for asteroid in asteroids:
           for shot in shots:
             if asteroid.collides_with(shot):
               log_event("asteroid_shot")
               asteroid.split()
               shot.kill()

        screen.fill("black")
        for draw in drawable:
          draw.draw(screen)
        pygame.display.flip()
if __name__ == "__main__":
    main()
