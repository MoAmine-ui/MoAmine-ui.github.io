# Original game by Mohamed Amine Ben Ameur. See original/README.txt.
from pathlib import Path
import pygame
from pygame.locals import *
import random

pygame.init()

# Screen 
WIDTH, HEIGHT = 600, 800
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Amine's car game")

# Road 
ROAD_WIDTH = int(WIDTH / 1.6)
ROAD_LEFT = WIDTH / 2 - ROAD_WIDTH / 2
ROAD_RIGHT = WIDTH / 2 + ROAD_WIDTH / 2
MARK_WIDTH = int(WIDTH / 80)

# Lanes positioned exactly in the middle of each half of the road
LEFT_LANE = ROAD_LEFT + ROAD_WIDTH * 0.30
RIGHT_LANE = ROAD_LEFT + ROAD_WIDTH * 0.70


class PlayerCar:
    def __init__(self, image_path):
        self.image = pygame.transform.rotate(pygame.image.load(str(Path(__file__).parent / "original" / image_path)), -90)
        self.rect = self.image.get_rect()
        self.current_lane = RIGHT_LANE
        self.rect.center = (self.current_lane, HEIGHT * 0.8)

    def move_left(self):
        self.current_lane = LEFT_LANE
        self.rect.center = (self.current_lane, HEIGHT * 0.8)

    def move_right(self):
        self.current_lane = RIGHT_LANE
        self.rect.center = (self.current_lane, HEIGHT * 0.8)

    def draw(self, screen):
        screen.blit(self.image, self.rect)


class EnemyCar:
    def __init__(self, image_path):
        self.image = pygame.transform.rotate(pygame.image.load(str(Path(__file__).parent / "original" / image_path)), -90)
        self.rect = self.image.get_rect()
        self.speed = 3
        self.reset_position()

    def reset_position(self):
        lane = random.choice([LEFT_LANE, RIGHT_LANE])
        self.rect.center = (lane, -200)

    def move(self):
        self.rect[1] += self.speed
        if self.rect[1] > HEIGHT:
            self.reset_position()
            return True
        return False

    def draw(self, screen):
        screen.blit(self.image, self.rect)


class Road:
    def __init__(self):
        pass

    def draw(self, screen):
        screen.fill((0, 150, 0))
        pygame.draw.rect(screen, (100, 100, 100), (WIDTH / 2 - ROAD_WIDTH / 2, 0, ROAD_WIDTH, HEIGHT))
        pygame.draw.rect(screen, (255, 255, 255), (WIDTH / 2 - MARK_WIDTH / 2, 0, MARK_WIDTH, HEIGHT))
        pygame.draw.rect(screen, (255, 255, 255), (WIDTH / 2 - ROAD_WIDTH / 2 + MARK_WIDTH * 2, 0, MARK_WIDTH, HEIGHT))
        pygame.draw.rect(screen, (255, 255, 255), (WIDTH / 2 + ROAD_WIDTH / 2 - MARK_WIDTH * 3, 0, MARK_WIDTH, HEIGHT))


class ScoreBoard:
    def __init__(self):
        self.score = 0
        self.high_score = 0
        self.lives = 3
        self.font = pygame.font.SysFont(None, 36)

    def increase_score(self):
        self.score += 1
        if self.score > self.high_score:
            self.high_score = self.score

    def decrease_lives(self):
        self.lives -= 1

    def increase_enemy_speed(self, enemy):
        if self.score % 10 == 0:
            enemy.speed += 2

    def reset(self):
        self.score = 0
        self.lives = 3

    def draw(self, screen):
        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        high_text = self.font.render(f"Best: {self.high_score}", True, (255, 255, 255))
        lives_text = self.font.render(f"Lives: {self.lives}", True, (255, 255, 255))

        screen.blit(score_text, (10, 10))
        screen.blit(high_text, (10, 45))
        screen.blit(lives_text, (10, 80))


class Game:
    def __init__(self):
        self.running = True
        self.player = PlayerCar("car.png")
        self.enemy = EnemyCar("otherCar.png")
        self.scoreboard = ScoreBoard()
        self.road = Road()
        self.font = pygame.font.SysFont(None, 36)
        self.clock = pygame.time.Clock()

    def start_screen(self):
        waiting = True

        while waiting:
            SCREEN.fill((0, 150, 0))

            title = self.font.render("AMINE'S CAR GAME 2026", True, (255, 255, 255))
            text = self.font.render("Press SPACE to Start", True, (255, 255, 255))

            SCREEN.blit(title, (130, 300))
            SCREEN.blit(text, (130, 350))

            pygame.display.update()
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    quit()

                if event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        waiting = False

    def game_over(self):
        waiting = True

        while waiting:
            SCREEN.fill((0, 0, 0))

            over = self.font.render("GAME OVER", True, (255, 0, 0))
            score = self.font.render(f"Score: {self.scoreboard.score}", True, (255, 255, 255))
            best = self.font.render(f"High Score: {self.scoreboard.high_score}", True, (255, 255, 255))
            restart = self.font.render("Press R to Restart", True, (255, 255, 255))
            quit_text = self.font.render("Press ESC to Quit", True, (255, 255, 255))

            SCREEN.blit(over, (180, 220))
            SCREEN.blit(score, (200, 270))
            SCREEN.blit(best, (170, 310))
            SCREEN.blit(restart, (140, 380))
            SCREEN.blit(quit_text, (150, 420))

            pygame.display.update()
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    quit()

                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        pygame.quit()
                        quit()

                    if event.key == K_r:
                        return True

        return False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                raise SystemExit

            if event.type == KEYDOWN:
                if event.key in [K_a, K_LEFT]:
                    self.player.move_left()

                if event.key in [K_d, K_RIGHT]:
                    self.player.move_right()

    def check_collision(self):
        player_x = self.player.rect.centerx
        enemy_x = self.enemy.rect.centerx
        
        if abs(player_x - enemy_x) < 60 and abs(self.enemy.rect.centery - self.player.rect.centery) < 150:
            self.scoreboard.decrease_lives()
            self.enemy.reset_position()

            if self.scoreboard.lives <= 0:
                self.running = False

    def run(self):
        self.start_screen()

        while self.running:
            self.clock.tick(60)

            self.handle_events()

            # Move enemy and check if it went off screen
            if self.enemy.move():
                self.scoreboard.increase_score()
                self.scoreboard.increase_enemy_speed(self.enemy)

            self.check_collision()

            self.road.draw(SCREEN)

            self.player.draw(SCREEN)
            self.enemy.draw(SCREEN)

            self.scoreboard.draw(SCREEN)

            pygame.display.update()

        return self.game_over()


if __name__ == "__main__":
    best = 0
    while True:
        game = Game()
        game.scoreboard.high_score = best
        if not game.run():
            break
        best = game.scoreboard.high_score
    pygame.quit()
