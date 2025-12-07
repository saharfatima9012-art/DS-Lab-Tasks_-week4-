import pygame
import random
import sys

# --- Initialize Pygame ---
pygame.init()

# --- Screen setup ---
WIDTH, HEIGHT = 400, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Car Game 🚗")

# --- Colors ---
ROAD_COLOR = (50, 50, 50)
CAR_COLOR = (255, 20, 147)    # pink
OB_COLOR = (255, 0, 0)        # red
TEXT_COLOR = (255, 255, 0)    # yellow

# --- Car setup ---
CAR_WIDTH, CAR_HEIGHT = 50, 90
car_x = WIDTH // 2 - CAR_WIDTH // 2
car_y = HEIGHT - CAR_HEIGHT - 20
car_speed = 6

# --- Obstacles ---
obstacles = []
ob_speed = 5
spawn_timer = 0
score = 0

# --- Game modes ---
AI_MODE = True   # 🔥 AI on/off — set False for manual play

font = pygame.font.SysFont("Arial", 28, bold=True)

clock = pygame.time.Clock()

def draw_text(text, x, y, color=TEXT_COLOR):
    label = font.render(text, True, color)
    win.blit(label, (x, y))

def draw_window():
    win.fill(ROAD_COLOR)
    # draw player car
    pygame.draw.rect(win, CAR_COLOR, (car_x, car_y, CAR_WIDTH, CAR_HEIGHT))
    # draw obstacles
    for ox, oy in obstacles:
        pygame.draw.rect(win, OB_COLOR, (ox, oy, CAR_WIDTH, CAR_HEIGHT))
    # draw score
    draw_text(f"Score: {score}", 10, 10)
    pygame.display.update()

def ai_move(car_x, obstacles):
    """Simple AI: move away from nearest obstacle if close"""
    if not obstacles:
        return car_x

    nearest = min(obstacles, key=lambda o: abs(o[1] - car_y))
    ox, oy = nearest

    # if obstacle directly ahead and close — dodge
    if oy > car_y - 200 and abs(ox - car_x) < CAR_WIDTH:
        if ox > car_x and car_x > 50:        # obstacle right side
            car_x -= car_speed
        elif ox < car_x and car_x < WIDTH - CAR_WIDTH - 50:
            car_x += car_speed
        else:
            # pick random side
            car_x += random.choice([-car_speed, car_speed])
    return car_x

# --- Main Loop ---
running = True
global car_x
while running:
    clock.tick(30)
    spawn_timer += 1
    score += 1

    # Spawn obstacles
    if spawn_timer > 30:
        spawn_timer = 0
        new_x = random.randint(50, WIDTH - CAR_WIDTH - 50)
        obstacles.append([new_x, -CAR_HEIGHT])

    # Move obstacles
    for i, (ox, oy) in enumerate(obstacles):
        obstacles[i][1] += ob_speed
    obstacles = [ob for ob in obstacles if ob[1] < HEIGHT]

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if not AI_MODE:
        if keys[pygame.K_LEFT] and car_x > 30:
            car_x -= car_speed
        if keys[pygame.K_RIGHT] and car_x < WIDTH - CAR_WIDTH - 30:
            car_x += car_speed
    else:
        car_x = ai_move(car_x, obstacles)  # 🤖 AI controlling

    # Collision check
    for ox, oy in obstacles:
        if (car_y < oy + CAR_HEIGHT and car_y + CAR_HEIGHT > oy and
            car_x < ox + CAR_WIDTH and car_x + CAR_WIDTH > ox):
            draw_text("💥 Game Over!", WIDTH // 2 - 80, HEIGHT // 2)
            pygame.display.update()
            pygame.time.delay(1500)
            pygame.quit()
            sys.exit()

    draw_window()
