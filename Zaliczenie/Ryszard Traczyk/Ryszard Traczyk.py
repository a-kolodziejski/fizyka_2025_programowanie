import pygame, random
from pygame.locals import (K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE)


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 320
CREATING_ENEMY_TIME_INTERVAL = 250  #ms


def update_ship(pressed_keys):
    if pressed_keys[K_UP]:
        ship.rect.move_ip(0, -5)
    if pressed_keys[K_DOWN]:
        ship.rect.move_ip(0, 5)
    if pressed_keys[K_LEFT]:
        ship.rect.move_ip(-5, 0)
    if pressed_keys[K_RIGHT]:
        ship.rect.move_ip(5, 0)

    if ship.rect.left < 0:
        ship.rect.left = 0
    if ship.rect.right > SCREEN_WIDTH:
        ship.rect.right = SCREEN_WIDTH
    if ship.rect.top <= 0:
        ship.rect.top = 0
    if ship.rect.bottom >= SCREEN_HEIGHT:
        ship.rect.bottom = SCREEN_HEIGHT

def create_enemy():
    enemy = pygame.sprite.Sprite()
    enemy.surf = pygame.Surface((20, 10))
    enemy.surf.fill((255, 0, 0))
    enemy_X = random.randint(SCREEN_WIDTH + 20, SCREEN_WIDTH + 100)
    enemy_Y = random.randint(0, SCREEN_HEIGHT)
    enemy.rect = enemy.surf.get_rect(center=(enemy_X, enemy_Y))
    enemy.speed = random.randint(5, 20)
    enemies.add(enemy)
    all_sprites.add(enemy)

def update_enemies():
    for enemy in enemies:
        enemy.rect.move_ip(-enemy.speed, 0)
        if enemy.rect.right < 0:
            enemy.kill()


pygame.init()
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
ADDENEMY = pygame.USEREVENT + 1
pygame.time.set_timer(ADDENEMY, CREATING_ENEMY_TIME_INTERVAL)

ship = pygame.sprite.Sprite()
ship.surf = pygame.Surface((60, 20))
ship.surf.fill((170, 255, 0))
ship.rect = ship.surf.get_rect()

enemies = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()

all_sprites.add(ship)

there_is_message = False
score = 0



running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == ADDENEMY:
            create_enemy()

    screen.fill((0, 0, 0))

    update_enemies()

    pressed_keys = pygame.key.get_pressed()
    if pressed_keys[K_ESCAPE]:
        running = False
    update_ship(pressed_keys)

    for entity in all_sprites:
         screen.blit(entity.surf, entity.rect)

    if pygame.sprite.spritecollideany(ship, enemies):
        ship.kill()
        running = False

        game_over_font = pygame.font.SysFont('Comic Sans MS', 48)
        text_surface = game_over_font.render("Game Over! ", False, (255, 0, 0), (0, 0, 0))
        screen.blit(text_surface, (SCREEN_WIDTH // 3, SCREEN_HEIGHT // 3))
        there_is_message = True

    score_font = pygame.font.SysFont('Comic Sans MS', 20)
    score_text = score_font.render(str(score), False, (255, 255, 255), (0, 0, 0))
    screen.blit(score_text, (SCREEN_WIDTH - 50, 20))

    pygame.display.flip()
    if there_is_message:
        pygame.time.wait(2000)

    score += 1
    pygame.time.Clock().tick(30)