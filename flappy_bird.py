import pygame
import random

pygame.init()

# Window
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Flappy Bird")

# Colors
SKY = (135, 206, 235)
GREEN = (0, 180, 0)
YELLOW = (255, 200, 0)
RED = (255, 80, 80)

# Bird
bird_x = 80
bird_y = 300
bird_radius = 15
bird_velocity = 0
gravity = 0.5
jump_strength = -8

# Pipes
pipe_width = 60
pipe_gap = 180
pipe_speed = 3
pipes = []

def create_pipe():
    height = random.randint(100, 400)
    pipes.append({"x": WIDTH, "top": height, "bottom": height + pipe_gap})

create_pipe()

clock = pygame.time.Clock()
score = 0
running = True
game_over = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bird_velocity = jump_strength
            if event.key == pygame.K_r and game_over:
                # Restart
                bird_y = 300
                bird_velocity = 0
                pipes.clear()
                create_pipe()
                score = 0
                game_over = False

    if not game_over:
        # Bird physics
        bird_velocity += gravity
        bird_y += bird_velocity

        # Move pipes
        for pipe in pipes:
            pipe["x"] -= pipe_speed

        # Add new pipe
        if pipes[-1]["x"] < WIDTH - 250:
            create_pipe()

        # Remove off-screen pipes and add score
        if pipes[0]["x"] < -pipe_width:
            pipes.pop(0)
            score += 1

        # Collision with ground/ceiling
        if bird_y > HEIGHT - bird_radius or bird_y < bird_radius:
            game_over = True

        # Collision with pipes
        for pipe in pipes:
            if bird_x + bird_radius > pipe["x"] and bird_x - bird_radius < pipe["x"] + pipe_width:
                if bird_y - bird_radius < pipe["top"] or bird_y + bird_radius > pipe["bottom"]:
                    game_over = True

    # Draw
    screen.fill(SKY)

    # Pipes
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, (pipe["x"], 0, pipe_width, pipe["top"]))
        pygame.draw.rect(screen, GREEN, (pipe["x"], pipe["bottom"], pipe_width, HEIGHT - pipe["bottom"]))

    # Bird
    pygame.draw.circle(screen, YELLOW, (int(bird_x), int(bird_y)), bird_radius)

    # Score
    font = pygame.font.SysFont(None, 48)
    score_text = font.render(str(score), True, (0, 0, 0))
    screen.blit(score_text, (WIDTH // 2 - 20, 30))

    if game_over:
        game_over_text = font.render("Game Over! Press R", True, RED)
        screen.blit(game_over_text, (40, HEIGHT // 2 - 30))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()