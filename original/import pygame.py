import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Coin")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 36)


# Player class
class Player:
    def __init__(self):
        self.width = 80
        self.height = 20
        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - 40
        self.speed = 6

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed

        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.width:
            self.x += self.speed

    def draw(self):
        pygame.draw.rect(screen, BLUE,
                         (self.x, self.y,
                          self.width, self.height))


player = Player()

# Coin
coin_size = 20
coin_x = random.randint(0, WIDTH - coin_size)
coin_y = 0
coin_speed = 5

score = 0

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    player.move(keys)

    coin_y += coin_speed

    # Coin missed
    if coin_y > HEIGHT:
        coin_y = 0
        coin_x = random.randint(0, WIDTH - coin_size)

    # Collision
    if (coin_y + coin_size >= player.y and
            coin_x + coin_size >= player.x and
            coin_x <= player.x + player.width):

        score += 1
        coin_y = 0
        coin_x = random.randint(0, WIDTH - coin_size)

    # Draw everything
    screen.fill(WHITE)

    player.draw()

    pygame.draw.circle(screen,
                       YELLOW,
                       (coin_x + 10, coin_y + 10),
                       10)

    score_text = font.render("Score: " + str(score),
                             True,
                             BLACK)

    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()