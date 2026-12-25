import pygame
import random
import os

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Improved Flappy Bird")

SKY = (135, 206, 235)
GREEN = (0, 180, 0)
YELLOW = (255, 200, 0)
WHITE = (255, 255, 255)
RED = (220, 50, 50)

# High score file
HIGH_SCORE_FILE = "highscore.txt"
def load_high_score():
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as f:
            try:
                return int(f.read())
            except:
                return 0
    return 0

def save_high_score(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        f.write(str(score))

high_score = load_high_score()

# Bird
bird_x = 80
bird_y = 300
bird_width = 30
bird_height = 22
bird_velocity = 0
gravity = 0.45
jump_strength = -8

# Pipes
pipe_width = 60
pipe_gap = 170
pipe_speed = 3
pipes = []

def create_pipe():
    height = random.randint(120, 380)
    pipes.append({"x": WIDTH, "top": height, "bottom": height + pipe_gap, "passed": False})

# Clouds for scrolling background
clouds = [{"x": random.randint(0, WIDTH), "y": random.randint(50, 200), "speed": random.uniform(0.3, 1)} for _ in range(6)]

clock = pygame.time.Clock()
score = 0
running = True
game_over = False
started = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not started:
                    started = True
                    bird_velocity = jump_strength
                elif not game_over:
                    bird_velocity = jump_strength
            if event.key == pygame.K_r and game_over:
                # Restart
                bird_y = 300
                bird_velocity = 0
                pipes.clear()
                create_pipe()
                score = 0
                game_over = False
                started = True

    if started and not game_over:
        # Bird physics
        bird_velocity += gravity
        bird_y += bird_velocity

        # Move pipes
        for pipe in pipes:
            pipe["x"] -= pipe_speed
            if not pipe["passed"] and pipe["x"] + pipe_width < bird_x:
                pipe["passed"] = True
                score += 1
                if score > high_score:
                    high_score = score
                    save_high_score(high_score)

        # Add / remove pipes
        if not pipes or pipes[-1]["x"] < WIDTH - 220:
            create_pipe()
        if pipes and pipes[0]["x"] < -pipe_width:
            pipes.pop(0)

        # Collisions
        if bird_y > HEIGHT - bird_height or bird_y < 0:
            game_over = True
        for pipe in pipes:
            if bird_x + bird_width > pipe["x"] and bird_x < pipe["x"] + pipe_width:
                if bird_y < pipe["top"] or bird_y + bird_height > pipe["bottom"]:
                    game_over = True

    # Move clouds
    for cloud in clouds:
        cloud["x"] -= cloud["speed"]
        if cloud["x"] < -50:
            cloud["x"] = WIDTH + 20
            cloud["y"] = random.randint(50, 200)

    # Draw
    screen.fill(SKY)

    # Clouds
    for cloud in clouds:
        pygame.draw.circle(screen, WHITE, (int(cloud["x"]), cloud["y"]), 20)
        pygame.draw.circle(screen, WHITE, (int(cloud["x"] + 15), cloud["y"] - 5), 15)
        pygame.draw.circle(screen, WHITE, (int(cloud["x"] - 15), cloud["y"]), 12)

    # Pipes
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, (pipe["x"], 0, pipe_width, pipe["top"]))
        pygame.draw.rect(screen, GREEN, (pipe["x"], pipe["bottom"], pipe_width, HEIGHT - pipe["bottom"]))

    # Bird (oval)
    pygame.draw.ellipse(screen, YELLOW, (bird_x, bird_y, bird_width, bird_height))

    # Score
    font = pygame.font.SysFont(None, 40)
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    high_text = font.render(f"Best: {high_score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))
    screen.blit(high_text, (10, 45))

    if not started:
        start_font = pygame.font.SysFont(None, 36)
        start_text = start_font.render("Press SPACE to start", True, (0, 0, 0))
        screen.blit(start_text, (50, HEIGHT // 2 - 20))

    if game_over:
        over_font = pygame.font.SysFont(None, 40)
        over_text = over_font.render("Game Over! Press R", True, RED)
        screen.blit(over_text, (40, HEIGHT // 2 - 20))

    pygame.display.flip()
    clock.tick(60)