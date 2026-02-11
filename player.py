import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot
class Player(CircleShape):
    def __init__(self, x , y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.cd = 0
        self.rotation = 0
        # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        pygame.draw.polygon(
            screen,
            "white",
            self.triangle(),
            LINE_WIDTH,
        )
    def rotate(self, dt):
        self.rotation += dt * PLAYER_TURN_SPEED
    
    def move(self, dt):
      direction = pygame.Vector2(0, 1)
      direction = direction.rotate(self.rotation)
      direction *= PLAYER_SPEED * dt
      self.position += direction

    
    def shoot(self):
      if self.cd < 0:
        self.cd = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x , self.position.y)
        direction = pygame.Vector2(0, 1)
        shot_direction = direction.rotate(self.rotation)
        shot_velocity = shot_direction * PLAYER_SHOT_SPEED
        shot.velocity = shot_velocity 
      else:
        return

    def update(self, dt):
      keys = pygame.key.get_pressed()
      self.cd -= dt
      if keys[pygame.K_a]:
        self.rotate(-dt)
      if keys[pygame.K_d]:
        self.rotate(dt)
      if keys[pygame.K_w]:
        self.move(dt)
      if keys[pygame.K_s]:
        self.move(-dt)
      if keys[pygame.K_SPACE]:
         self.shoot()
      