import pygame
import random

pygame.init()

# Screen
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Snake Water Gun Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)

# Font
font = pygame.font.SysFont(None, 30)

# Buttons
snake_btn = pygame.Rect(50, 300, 120, 50)
water_btn = pygame.Rect(240, 300, 120, 50)
gun_btn = pygame.Rect(430, 300, 120, 50)

# Mapping
you_dict = {"snake": 1, "water": 0, "gun": -1}
reverse_dict = {1: "Snake", 0: "Water", -1: "Gun"}

user_score = 0
computer_score = 0
result_text = ""

def draw_text(text, x, y):
    img = font.render(text, True, BLACK)
    screen.blit(img, (x, y))

running = True
while running:
    screen.fill(WHITE)

    draw_text("Snake Water Gun Game", 180, 20)
    draw_text(f"You: {user_score}   Computer: {computer_score}", 180, 60)
    draw_text(result_text, 180, 100)

    # Draw Buttons
    pygame.draw.rect(screen, GREEN, snake_btn)
    pygame.draw.rect(screen, BLUE, water_btn)
    pygame.draw.rect(screen, RED, gun_btn)

    draw_text("Snake", 70, 315)
    draw_text("Water", 260, 315)
    draw_text("Gun", 460, 315)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            computer = random.choice([1, 0, -1])

            if snake_btn.collidepoint(mouse_pos):
                you = you_dict["snake"]
            elif water_btn.collidepoint(mouse_pos):
                you = you_dict["water"]
            elif gun_btn.collidepoint(mouse_pos):
                you = you_dict["gun"]
            else:
                continue

            if computer == you:
                result_text = f"Draw! Both chose {reverse_dict[you]}"
            elif (
                (computer == -1 and you == 1) or
                (computer == 0 and you == -1) or
                (computer == 1 and you == 0)
            ):
                result_text = f"You Lose! Computer chose {reverse_dict[computer]}"
                computer_score += 1
            else:
                result_text = f"You Win! Computer chose {reverse_dict[computer]}"
                user_score += 1

    pygame.display.update()

pygame.quit()