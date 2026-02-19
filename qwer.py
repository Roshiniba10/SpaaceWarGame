import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Create the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space War Game")

# Player settings
player_size = 50
player_x = SCREEN_WIDTH // 2 - player_size // 2
player_y = SCREEN_HEIGHT - 2 * player_size
player_speed = 7

# Enemy settings
enemy_size = 50
enemy_speed = 3
enemy_list = []

# Create enemies
def create_enemies():
    enemy_x = random.randint(0, SCREEN_WIDTH - enemy_size)
    enemy_y = random.randint(-SCREEN_HEIGHT, -enemy_size)
    enemy_list.append([enemy_x, enemy_y])

# Function to move enemies
def move_enemies():
    for enemy in enemy_list:
        enemy[1] += enemy_speed

# Function to draw the player
def draw_player(x, y):
    pygame.draw.rect(screen, RED, (x, y, player_size, player_size))

# Function to draw enemies
def draw_enemies():
    for enemy in enemy_list:
        pygame.draw.rect(screen, BLUE, (enemy[0], enemy[1], enemy_size, enemy_size))

# Function to check collision
def is_collision(player_x, player_y, enemy_x, enemy_y):
    distance = ((player_x - enemy_x)**2 + (player_y - enemy_y)**2)**0.5
    if distance < player_size + enemy_size:
        return True
    else:
        return False

# Game loop
running = True
clock = pygame.time.Clock()
score = 0
create_enemies()

while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - player_size:
        player_x += player_speed

    # Move enemies
    move_enemies()

    # Draw player and enemies
    draw_player(player_x, player_y)
    draw_enemies()

    # Check for collisions
    for enemy in enemy_list:
        if is_collision(player_x, player_y, enemy[0], enemy[1]):
            running = False

    # Remove enemies that have gone off screen and add new ones
    for enemy in enemy_list:
        if enemy[1] > SCREEN_HEIGHT:
            enemy_list.remove(enemy)
            score += 1
            create_enemies()

    # Update display
    pygame.display.update()
    clock.tick(30)

pygame.quit()
sys.exit()
