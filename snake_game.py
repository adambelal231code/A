import pygame
import random
import sys

# تهيئة Pygame
pygame.init()

# الألوان
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

# إعدادات اللعبة
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20
SPEED = 10

# إنشاء الشاشة
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("لعبة الثعبان - Snake Game")

# ساعة الإطارات
clock = pygame.time.Clock()

# الثعبان - يبدأ من منتصف الشاشة
snake = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
direction = (GRID_SIZE, 0)  # اتجاه البداية: يمين

# الطعام
food = (random.randint(0, SCREEN_WIDTH - GRID_SIZE) // GRID_SIZE * GRID_SIZE,
        random.randint(0, SCREEN_HEIGHT - GRID_SIZE) // GRID_SIZE * GRID_SIZE)

# النقاط والحالة
score = 0
game_over = False

def draw_snake():
    """رسم الثعبان"""
    for i, segment in enumerate(snake):
        if i == 0:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], GRID_SIZE, GRID_SIZE))
        else:
            pygame.draw.rect(screen, (0, 200, 0), (segment[0], segment[1], GRID_SIZE, GRID_SIZE))

def draw_food():
    """رسم الطعام"""
    pygame.draw.rect(screen, RED, (food[0], food[1], GRID_SIZE, GRID_SIZE))

def draw_score():
    """رسم النقاط"""
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {score}", True, YELLOW)
    screen.blit(score_text, (10, 10))

def check_collision():
    """التحقق من التصادم"""
    head = snake[0]
    
    # التحقق من التصادم مع الحدود
    if (head[0] < 0 or head[0] >= SCREEN_WIDTH or 
        head[1] < 0 or head[1] >= SCREEN_HEIGHT):
        return True
    
    # التحقق من التصادم مع الجسم
    if head in snake[1:]:
        return True
    
    return False

def move_snake():
    """تحريك الثعبان"""
    global food, score
    
    head = snake[0]
    new_head = (head[0] + direction[0], head[1] + direction[1])
    
    snake.insert(0, new_head)
    
    # التحقق من أكل الطعام
    if new_head == food:
        score += 10
        food = (random.randint(0, SCREEN_WIDTH - GRID_SIZE) // GRID_SIZE * GRID_SIZE,
                random.randint(0, SCREEN_HEIGHT - GRID_SIZE) // GRID_SIZE * GRID_SIZE)
    else:
        snake.pop()

# حلقة اللعبة الرئيسية
while not game_over:
    clock.tick(SPEED)
    
    # معالجة الأحداث
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction[1] == 0:
                direction = (0, -GRID_SIZE)
            elif event.key == pygame.K_DOWN and direction[1] == 0:
                direction = (0, GRID_SIZE)
            elif event.key == pygame.K_LEFT and direction[0] == 0:
                direction = (-GRID_SIZE, 0)
            elif event.key == pygame.K_RIGHT and direction[0] == 0:
                direction = (GRID_SIZE, 0)
    
    # تحريك الثعبان
    move_snake()
    
    # التحقق من الاصطدام
    if check_collision():
        game_over = True
    
    # الرسم
    screen.fill(BLACK)
    draw_snake()
    draw_food()
    draw_score()
    pygame.display.flip()

# عرض رسالة الخسارة
font = pygame.font.Font(None, 72)
game_over_text = font.render("Game Over!", True, RED)
screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 200, SCREEN_HEIGHT // 2 - 50))

font_small = pygame.font.Font(None, 36)
final_score_text = font_small.render(f"Final Score: {score}", True, YELLOW)
screen.blit(final_score_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 + 50))

pygame.display.flip()
pygame.time.wait(3000)

pygame.quit()
sys.exit()
