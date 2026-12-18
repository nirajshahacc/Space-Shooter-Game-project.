import random
import sys
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()
FONT = pygame.font.Font(None, 32)
BIG_FONT = pygame.font.Font(None, 72)

WHITE = (245, 245, 245)
BLUE = (75, 170, 255)
RED = (245, 85, 85)
YELLOW = (255, 220, 80)
BACKGROUND = (8, 12, 32)


class Player:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2 - 22, HEIGHT - 75, 44, 38)
        self.cooldown = 0

    def update(self, keys):
        speed = 6
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += speed
        self.rect.clamp_ip(screen.get_rect())

    def draw(self):
        pygame.draw.polygon(screen, BLUE, [
            (self.rect.centerx, self.rect.top),
            (self.rect.left, self.rect.bottom),
            (self.rect.centerx, self.rect.bottom - 9),
            (self.rect.right, self.rect.bottom)
        ])
        pygame.draw.circle(screen, WHITE, self.rect.center, 5)


class Bullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - 3, y - 12, 6, 14)

    def update(self):
        self.rect.y -= 9

    def draw(self):
        pygame.draw.rect(screen, YELLOW, self.rect, border_radius=3)


class Enemy:
    def __init__(self):
        size = random.randint(28, 42)
        self.rect = pygame.Rect(random.randint(0, WIDTH - size), -size, size, size)
        self.speed = random.randint(2, 4)

    def update(self):
        self.rect.y += self.speed

    def draw(self):
        pygame.draw.rect(screen, RED, self.rect, border_radius=8)


def label(message, x, y, color=WHITE, font=FONT):
    screen.blit(font.render(message, True, color), (x, y))


def play():
    player = Player()
    bullets, enemies = [], []
    stars = [(random.randrange(WIDTH), random.randrange(HEIGHT)) for _ in range(75)]
    score, spawn_count = 0, 0
    game_over = False

    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if game_over and event.key == pygame.K_r:
                    return

        if not game_over:
            keys = pygame.key.get_pressed()
            player.update(keys)

            # The cooldown limits how quickly the player can shoot.
            if player.cooldown:
                player.cooldown -= 1
            if keys[pygame.K_SPACE] and player.cooldown == 0:
                bullets.append(Bullet(player.rect.centerx, player.rect.top))
                player.cooldown = 14

            spawn_count += 1
            if spawn_count >= 38:
                enemies.append(Enemy())
                spawn_count = 0

            for bullet in bullets[:]:
                bullet.update()
                if bullet.rect.bottom < 0:
                    bullets.remove(bullet)

            for enemy in enemies[:]:
                enemy.update()
                if enemy.rect.top > HEIGHT or enemy.rect.colliderect(player.rect):
                    game_over = True

            # Remove a bullet and enemy after a successful hit.
            for bullet in bullets[:]:
                for enemy in enemies[:]:
                    if bullet.rect.colliderect(enemy.rect):
                        bullets.remove(bullet)
                        enemies.remove(enemy)
                        score += 10
                        break

        screen.fill(BACKGROUND)
        for star in stars:
            pygame.draw.circle(screen, (100, 115, 150), star, 1)
        if not game_over:
            player.draw()
        for bullet in bullets:
            bullet.draw()
        for enemy in enemies:
            enemy.draw()
        label(f"Score: {score}", 15, 15)

        if game_over:
            title = BIG_FONT.render("GAME OVER", True, RED)
            screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))
            message = FONT.render(f"Score: {score}  |  Press R to restart  |  Esc to quit", True, WHITE)
            screen.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 15)))
        else:
            label("Move: Arrows/WASD    Shoot: Space    Quit: Esc", 15, HEIGHT - 32)
        pygame.display.flip()


if __name__ == "__main__":
    while True:
        play()
