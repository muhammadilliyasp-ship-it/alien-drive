import random
import pygame

pygame.init()

W, H = 900, 500
screen = pygame.display.set_mode((W, H), pygame.SCALED | pygame.FULLSCREEN)
pygame.display.set_caption("Crazy Alien Drive")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 40)

SKY, ROAD = (20, 15, 55), (55, 55, 65)
YELLOW, GREEN, WHITE = (255, 210, 20), (50, 230, 100), (255, 255, 255)

JUMP = pygame.Rect(20, 405, 180, 80)
FIRE = pygame.Rect(700, 405, 180, 80)


def restart():
    global car, vy, obstacles, coins, shots, score, speed, distance, game_over, over_at
    car = pygame.Rect(130, 340, 100, 55)
    vy, score, distance, over_at = 0, 0, 0, 0
    speed = 6
    obstacles, coins, shots = [], [], []
    game_over = False


def jump():
    global vy
    if car.y >= 340:
        vy = -17


def fire():
    if len(shots) < 3:
        shots.append(pygame.Rect(car.right, car.y + 12, 18, 6))


def draw_car():
    pygame.draw.rect(screen, (220, 40, 40), car, border_radius=12)
    pygame.draw.rect(screen, (100, 220, 255), (car.x + 18, car.y + 5, 60, 20))
    pygame.draw.circle(screen, (20, 20, 20), (car.x + 20, car.bottom), 13)
    pygame.draw.circle(screen, (20, 20, 20), (car.right - 20, car.bottom), 13)


def draw_alien(x, y):
    pygame.draw.circle(screen, GREEN, (x, y), 22)
    for dx in (-8, 8):
        pygame.draw.circle(screen, WHITE, (x + dx, y - 4), 7)
        pygame.draw.circle(screen, (0, 0, 0), (x + dx, y - 4), 3)


def button(rect, label):
    pygame.draw.rect(screen, WHITE, rect, 3, border_radius=16)
    img = font.render(label, True, WHITE)
    screen.blit(img, img.get_rect(center=rect.center))


restart()
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_AC_BACK:
                running = False
            elif game_over and event.key == pygame.K_r:
                restart()
            elif not game_over and event.key == pygame.K_SPACE:
                jump()
            elif not game_over and event.key == pygame.K_f:
                fire()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if game_over:
                if pygame.time.get_ticks() - over_at > 600:
                    restart()
            elif event.pos[0] < W // 2:
                jump()
            else:
                fire()

    if not game_over:
        distance += speed

        vy += 0.8
        car.y += int(vy)
        if car.y >= 340:
            car.y, vy = 340, 0

        if random.randint(1, 55) == 1 and (not obstacles or obstacles[-1].x < W - 250):
            obstacles.append(pygame.Rect(W, 350, 45, 45))
        if random.randint(1, 65) == 1:
            coins.append(pygame.Rect(W, random.randint(220, 320), 25, 25))

        for shot in shots[:]:
            shot.x += 15
            hit = shot.collidelist(obstacles)
            if hit >= 0:
                obstacles.pop(hit)
                shots.remove(shot)
                score += 5
            elif shot.left > W:
                shots.remove(shot)

        for obj in obstacles[:]:
            obj.x -= speed
            if car.colliderect(obj):
                game_over = True
                over_at = pygame.time.get_ticks()
            if obj.right < 0:
                obstacles.remove(obj)
                score += 1

        for coin in coins[:]:
            coin.x -= speed
            if car.colliderect(coin):
                coins.remove(coin)
                score += 10
            elif coin.right < 0:
                coins.remove(coin)

        speed = min(12, 6 + score // 100)

    screen.fill(SKY)
    for i in range(8):
        x = i * 150 - distance // 3 % 150
        pygame.draw.rect(screen, (65, 55, 100), (x, 170, 110, 225))
        for wy in range(190, 350, 45):
            pygame.draw.rect(screen, YELLOW, (x + 20, wy, 20, 20))

    pygame.draw.rect(screen, ROAD, (0, 395, W, 105))
    for x in range(0, W + 100, 100):
        pygame.draw.rect(screen, WHITE, (x - distance % 100, 440, 45, 5))

    draw_car()
    for obj in obstacles:
        draw_alien(obj.centerx, obj.centery)
    for coin in coins:
        pygame.draw.circle(screen, YELLOW, coin.center, 13)
    for shot in shots:
        pygame.draw.rect(screen, (255, 120, 255), shot)

    screen.blit(font.render("Score: " + str(score), True, WHITE), (20, 20))
    button(JUMP, "JUMP")
    button(FIRE, "FIRE")

    if game_over:
        msg = font.render("GAME OVER - Tap to Restart", True, WHITE)
        screen.blit(msg, msg.get_rect(center=(W // 2, 130)))

    pygame.display.flip()

pygame.quit()
