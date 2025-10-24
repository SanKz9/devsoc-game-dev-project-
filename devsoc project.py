import pygame
import sys
import random

# --- Initialize Pygame ---
pygame.init()

# --- Window setup ---
WIDTH, HEIGHT = 1000, 600
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong - by Broski")

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# --- Game constants ---
BALL_RADIUS = 12
PADDLE_WIDTH, PADDLE_HEIGHT = 10, 100
PADDLE_SPEED = 5
BALL_SPEED = 6
WINNING_SCORE = 7 # <== game ends when someone reaches this score

font_large = pygame.font.Font(None, 100)
font_medium = pygame.font.Font(None, 50)
font_small = pygame.font.Font(None, 36)


# --- Draw text helper ---
def draw_text(text, font, color, surface, x, y):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect(center=(x, y))
    surface.blit(textobj, textrect)


# --- Main Menu ---
def main_menu():
    selected = 0
    options = ["1 Player (vs AI)", "2 Player", "Quit"]

    while True:
        WINDOW.fill(BLACK)
        draw_text("PONG", font_large, WHITE, WINDOW, WIDTH // 2, HEIGHT // 4)

        # Draw menu options
        for i, option in enumerate(options):
            color = WHITE if i == selected else (150, 150, 150)
            draw_text(option, font_medium, color, WINDOW, WIDTH // 2, HEIGHT // 2 + i * 60)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                elif event.key == pygame.K_RETURN:
                    if selected == 0:
                        game_loop(vs_ai=True)
                    elif selected == 1:
                        game_loop(vs_ai=False)
                    elif selected == 2:
                        pygame.quit()
                        sys.exit()


# --- Game Loop ---
def game_loop(vs_ai=False):
    ball_x, ball_y = WIDTH // 2, HEIGHT // 2
    ball_dx, ball_dy = random.choice([-BALL_SPEED, BALL_SPEED]), random.choice([-BALL_SPEED, BALL_SPEED])

    player1_x, player1_y = 20, HEIGHT // 2 - PADDLE_HEIGHT // 2
    player2_x, player2_y = WIDTH - 30, HEIGHT // 2 - PADDLE_HEIGHT // 2

    score1, score2 = 0, 0

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()

        # Player 1 controls
        if keys[pygame.K_w] and player1_y > 0:
            player1_y -= PADDLE_SPEED
        if keys[pygame.K_s] and player1_y < HEIGHT - PADDLE_HEIGHT:
            player1_y += PADDLE_SPEED

        # Player 2 or AI
        if vs_ai:
            # Simple AI: follows the ball with slight delay
            if ball_y > player2_y + PADDLE_HEIGHT // 2:
                player2_y += PADDLE_SPEED - 2
            elif ball_y < player2_y + PADDLE_HEIGHT // 2:
                player2_y -= PADDLE_SPEED - 2
        else:
            if keys[pygame.K_UP] and player2_y > 0:
                player2_y -= PADDLE_SPEED
            if keys[pygame.K_DOWN] and player2_y < HEIGHT - PADDLE_HEIGHT:
                player2_y += PADDLE_SPEED

        # Ball movement
        ball_x += ball_dx
        ball_y += ball_dy

        # Wall collision
        if ball_y - BALL_RADIUS <= 0 or ball_y + BALL_RADIUS >= HEIGHT:
            ball_dy = -ball_dy

        # Paddle collisions
        if (player1_x < ball_x - BALL_RADIUS < player1_x + PADDLE_WIDTH and 
            player1_y < ball_y < player1_y + PADDLE_HEIGHT):
            ball_dx = -ball_dx
        if (player2_x < ball_x + BALL_RADIUS < player2_x + PADDLE_WIDTH and 
            player2_y < ball_y < player2_y + PADDLE_HEIGHT):
            ball_dx = -ball_dx

        # Scoring
        if ball_x < 0:
            score2 += 1
            ball_x, ball_y = WIDTH // 2, HEIGHT // 2
            ball_dx *= -1
        if ball_x > WIDTH:
            score1 += 1
            ball_x, ball_y = WIDTH // 2, HEIGHT // 2
            ball_dx *= -1

        # --- Check for winner ---
        if score1 == WINNING_SCORE or score2 == WINNING_SCORE:
            winner = "Player 1" if score1 > score2 else "Player 2"
            if vs_ai and winner == "Player 2":
                winner = "AI"
            game_over_screen(winner)
            return  # back to menu

        # Draw everything
        WINDOW.fill(BLACK)
        pygame.draw.rect(WINDOW, WHITE, (player1_x, player1_y, PADDLE_WIDTH, PADDLE_HEIGHT))
        pygame.draw.rect(WINDOW, WHITE, (player2_x, player2_y, PADDLE_WIDTH, PADDLE_HEIGHT))
        pygame.draw.circle(WINDOW, WHITE, (ball_x, ball_y), BALL_RADIUS)
        pygame.draw.aaline(WINDOW, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))

        # Draw scores
        score_text = font_small.render(f"{score1}   {score2}", True, WHITE)
        WINDOW.blit(score_text, (WIDTH // 2 - 30, 20))

        pygame.display.flip()
        clock.tick(60)

        # Exit to menu
        if keys[pygame.K_ESCAPE]:
            running = False


# --- Game Over Screen ---
def game_over_screen(winner):
    while True:
        WINDOW.fill(BLACK)
        draw_text("GAME OVER", font_large, WHITE, WINDOW, WIDTH // 2, HEIGHT // 3)
        draw_text(f"{winner} Wins!", font_medium, WHITE, WINDOW, WIDTH // 2, HEIGHT // 2)
        draw_text("Press ENTER to return to Menu", font_small, (180, 180, 180), WINDOW, WIDTH // 2, HEIGHT * 3 // 4)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return  # go back to main menu


# --- Run the Game ---
main_menu()

