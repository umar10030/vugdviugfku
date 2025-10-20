import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Set screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))

# Set window title
pygame.display.set_caption("My First Game Screen")

# Define colors
background_color = (30, 30, 60)  # Deep mythic blue
text_color = (255, 255, 255)     # White
player_color = (50, 205, 50)     # Lime green
enemy_color = (220, 20, 60)      # Crimson
coin_color = (255, 215, 0)       # Gold
star_color = (200, 200, 255)     # Pale stars

# Load font
font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 48)

# Game objects
player = pygame.Rect(screen_width // 2 - 20, screen_height // 2 - 20, 40, 40)
player_speed = 5

enemy = pygame.Rect(50, 100, 40, 40)
enemy_vel = 3

coin = pygame.Rect(random.randint(20, screen_width - 40),
                   random.randint(20, screen_height - 40), 16, 16)

# Background stars
stars = [(random.randint(0, screen_width), random.randint(0, screen_height), random.randint(1, 3)) for _ in range(60)]

score = 0
game_over = False
clock = pygame.time.Clock()

def reset_game():
    global player, enemy, coin, score, game_over
    player.topleft = (screen_width // 2 - 20, screen_height // 2 - 20)
    enemy.topleft = (random.randint(20, screen_width - 60), random.randint(20, screen_height - 60))
    coin.topleft = (random.randint(20, screen_width - 40), random.randint(20, screen_height - 40))
    score = 0
    game_over = False

def draw_ui():
    score_surf = font.render(f"Score: {score}", True, text_color)
    screen.blit(score_surf, (10, 10))
    fps_surf = font.render(f"FPS: {int(clock.get_fps())}", True, text_color)
    screen.blit(fps_surf, (10, 34))
    hint = font.render("Arrows/WASD = Move  •  R = Restart  •  Esc = Quit", True, (180,180,200))
    screen.blit(hint, (10, screen_height - 30))

def update_stars():
    for i, (x, y, s) in enumerate(stars):
        y += s
        if y > screen_height:
            x = random.randint(0, screen_width)
            y = -2
            s = random.randint(1, 3)
        stars[i] = (x, y, s)
        pygame.draw.circle(screen, star_color, (x, y), s)

# Main loop
running = True
while running:
    dt = clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_r:
                reset_game()

    keys = pygame.key.get_pressed()
    if not game_over:
        # Player movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += player_speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= player_speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += player_speed

        # Keep player onscreen
        player.x = max(0, min(player.x, screen_width - player.width))
        player.y = max(0, min(player.y, screen_height - player.height))

        # Enemy simple horizontal patrol
        enemy.x += enemy_vel
        if enemy.left <= 0 or enemy.right >= screen_width:
            enemy_vel = -enemy_vel  # flip direction
            enemy.x += enemy_vel  # apply after flip

        # Collision: player <-> coin
        if player.colliderect(coin):
            score += 1
            # respawn coin somewhere free
            coin.topleft = (random.randint(20, screen_width - 40),
                            random.randint(20, screen_height - 40))

        # Collision: player <-> enemy
        if player.colliderect(enemy):
            game_over = True

    # Fill background and draw stars
    screen.fill(background_color)
    update_stars()

    # Draw title
    title = big_font.render("My First Game Screen", True, (220,220,255))
    title_rect = title.get_rect(center=(screen_width // 2, 40))
    screen.blit(title, title_rect)

    # Draw player, enemy, coin
    pygame.draw.rect(screen, player_color, player)
    pygame.draw.rect(screen, enemy_color, enemy)
    pygame.draw.ellipse(screen, coin_color, coin)

    # Draw UI
    draw_ui()

    if game_over:
        over_surf = big_font.render("GAME OVER", True, (255, 80, 80))
        over_rect = over_surf.get_rect(center=(screen_width // 2, screen_height // 2))
        screen.blit(over_surf, over_rect)
        sub = font.render("Press R to restart", True, (240,240,240))
        sub_rect = sub.get_rect(center=(screen_width // 2, screen_height // 2 + 48))
        screen.blit(sub, sub_rect)

    # Update display
    pygame.display.flip()

# Quit Pygame
pygame.quit()
sys.exit()
