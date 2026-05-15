import sys
import pygame


class Paddle(pygame.sprite.Sprite):

    def __init__(self, x, y, up_key, down_key):
        super().__init__()
        self.image = pygame.Surface((20, 150))
        self.image.fill((255, 255, 255))

        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

        self.up_key = up_key
        self.down_key = down_key
        self.speed = 9

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[self.up_key] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[self.down_key] and self.rect.bottom < 600:
            self.rect.y += self.speed


class Ball(pygame.sprite.Sprite):

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((15, 15))
        self.image.fill((255, 255, 255))

        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed_x = 6
        self.speed_y = 5

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.top <= 0 or self.rect.bottom >= 600:
            self.speed_y *= -1

    def reset(self, direction):
        self.rect.center = (400, 300)
        self.speed_x = 6 * direction
        self.speed_y = 5 if self.speed_y > 0 else -5


def main():
    pygame.init()

    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    FPS = 60

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Пинг-Понг")
    clock = pygame.time.Clock()

    left_score = 0
    right_score = 0
    
    font = pygame.font.Font(None, 74)
    win_font = pygame.font.Font(None, 50)

    all_sprites = pygame.sprite.Group()
    paddles_group = pygame.sprite.Group()

    left_paddle = Paddle(30, SCREEN_HEIGHT // 2, pygame.K_w, pygame.K_s)
    right_paddle = Paddle(
        SCREEN_WIDTH - 30, SCREEN_HEIGHT // 2, pygame.K_UP, pygame.K_DOWN)

    ball = Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    paddles_group.add(left_paddle, right_paddle)
    all_sprites.add(left_paddle, right_paddle, ball)

    is_running = True
    game_over = False
    winner_text = ""

    while is_running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    is_running = False
                if game_over and event.key == pygame.K_RETURN:
                    left_score = 0
                    right_score = 0
                    game_over = False
                    ball.reset(1)

        if not game_over:
            all_sprites.update()

            hit_paddle = pygame.sprite.spritecollideany(ball, paddles_group)
            if hit_paddle:
                ball.speed_x *= -1.1
                if ball.speed_x > 0:
                    ball.rect.left = hit_paddle.rect.right
                else:
                    ball.rect.right = hit_paddle.rect.left

            if ball.rect.left <= 0:
                right_score += 1
                if right_score >= 10:
                    game_over = True
                    winner_text = "Победил Правый игрок! Нажмите Enter"
                else:
                    ball.reset(1)
            elif ball.rect.right >= SCREEN_WIDTH:
                left_score += 1
                if left_score >= 10:
                    game_over = True
                    winner_text = "Победил Левый игрок! Нажмите Enter"
                else:
                    ball.reset(-1)

        screen.fill((20, 20, 20))  
        all_sprites.draw(screen)

        left_text = font.render(str(left_score), True, (255, 255, 255))
        right_text = font.render(str(right_score), True, (255, 255, 255))
        screen.blit(left_text, (SCREEN_WIDTH // 4, 20))
        screen.blit(right_text, (SCREEN_WIDTH * 3 // 4 - left_text.get_width(), 20))

        if game_over:
            win_surface = win_font.render(winner_text, True, (0, 255, 0))
            text_x = SCREEN_WIDTH // 2 - win_surface.get_width() // 2
            text_y = SCREEN_HEIGHT // 2 - win_surface.get_height() // 2
            screen.fill((20, 20, 20))
            screen.blit(win_surface, (text_x, text_y))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
