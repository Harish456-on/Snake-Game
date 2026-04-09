import pygame
import random
import time

pygame.init()

# AUTO-ADJUST SCREEN SIZE (works on any device/window)
info = pygame.display.Info()
width = min(800, info.current_w)     # max width 800
height = min(600, info.current_h)    # max height 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Enhanced Snake Game")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
green = (0, 200, 0)
blue = (50, 153, 213)

# Snake settings
snake_block = width // 30           # auto-size snake
snake_speed = 7                     # START SLOW
speed_increase = 0.5                # speed added every time food is eaten

clock = pygame.time.Clock()
font = pygame.font.SysFont("arialroundedmtbold", width // 32)
score_font = pygame.font.SysFont("comicsansms", width // 26)

# FOOD IMAGES (MEDIUM SIZE)
food_size = snake_block * 2

frog_img = pygame.transform.scale(pygame.image.load("frog.png"), (food_size, food_size))
hen_img = pygame.transform.scale(pygame.image.load("hen.png"), (food_size, food_size))
egg_img = pygame.transform.scale(pygame.image.load("egg.png"), (food_size, food_size))

food_images = [frog_img, hen_img, egg_img]

def draw_snake(snake_list):
    for x in snake_list:
        pygame.draw.circle(screen, green, (x[0], x[1]), snake_block // 2)

def score_display(score, high_score):
    text = score_font.render(f"Score: {score}  High Score: {high_score}", True, white)
    screen.blit(text, (10, 10))

def message_center(msg, color):
    mesg = font.render(msg, True, color)
    screen.blit(mesg, (width / 2 - mesg.get_width() / 2, height / 2 - mesg.get_height() / 2))

def spawn_food():
    # Keep food fully inside screen
    fx = random.randrange(food_size, width - food_size, snake_block)
    fy = random.randrange(food_size, height - food_size, snake_block)
    img = random.choice(food_images)
    return fx, fy, img, time.time()

def game_start_screen():
    waiting = True
    screen.fill(blue)
    message_center("Press ENTER or SPACE to Start", white)
    pygame.display.update()

    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                waiting = False

def game_loop():
    game_over = False

    game_start_screen()

    x1 = width // 2
    y1 = height // 2
    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1

    foodx, foody, current_food, food_spawn_time = spawn_food()

    score = 0
    high_score = 0
    speed = snake_speed  # start slow

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change, y_change = -snake_block, 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change, y_change = snake_block, 0
                elif event.key == pygame.K_UP and y_change == 0:
                    x_change, y_change = 0, -snake_block
                elif event.key == pygame.K_DOWN and y_change == 0:
                    x_change, y_change = 0, snake_block

        # Move
        x1 += x_change
        y1 += y_change

        # Borders = game over
        if x1 < 0 or x1 >= width or y1 < 0 or y1 >= height:
            game_over = True

        screen.fill(black)

        # Draw food
        screen.blit(current_food, (foodx, foody))

        # Snake movement list
        snake_head = [x1, y1]
        snake_list.append(snake_head)
        if len(snake_list) > snake_length:
            del snake_list[0]

        # Self collision
        if snake_head in snake_list[:-1]:
            game_over = True

        draw_snake(snake_list)
        score_display(score, high_score)
        pygame.display.update()

        # EASIER COLLISION WITH FOOD
        if abs(x1 - foodx) < snake_block and abs(y1 - foody) < snake_block:
            snake_length += 1
            score += 10
            high_score = max(high_score, score)

            # NEW FOOD
            foodx, foody, current_food, food_spawn_time = spawn_food()

            # SPEED UP A LITTLE
            speed += speed_increase
            if speed > 25:
                speed = 25

        clock.tick(speed)

    pygame.quit()
    quit()


game_loop()
