import pygame
import random

pygame.init()

width, height = 640, 320
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Snake Game")
running = True
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 40)

class Snake: 
    total_body = [[90,20], [80,20], [70,20], [60,20]]
    head_x , head_y = total_body[0]
    score = 0
    direction = ""
    speed = 1
    def __init__(self):
        self.body = Snake.score + 3

    @classmethod
    def snake_movement(cls):
        new_head = [cls.head_x, cls.head_y]
        cls.total_body.insert(0, new_head)
        cls.total_body.pop()
    
    @classmethod
    def food(cls):
        return pygame.Rect(random.randint(0,320), random.randint(0,320), 10, 10)
    
snake_food = pygame.Rect(50, 50, 10, 10)   
text = font.render(f"Score: {Snake.score}", True, (255,255,255))  
text_rect = pygame.Rect(0,0, 50,50)     
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                Snake.direction = "down"
            elif event.key == pygame.K_UP:
                Snake.direction = "up"
            elif event.key == pygame.K_RIGHT:
                Snake.direction = "right"
            elif event.key == pygame.K_LEFT:
                Snake.direction = "left"

    screen.fill((0,0,0))

    
    if Snake.direction == "down":
        Snake.head_y += 5
        Snake.snake_movement()
    elif Snake.direction == "up":
        Snake.head_y -= 5
        Snake.snake_movement()
    elif Snake.direction == "left":
        Snake.head_x -= 5
        Snake.snake_movement()
    elif Snake.direction == "right":
        Snake.head_x += 5
        Snake.snake_movement()
    


    for block in Snake.total_body:
        snake_rect = pygame.Rect(block[0], block[1], 10, 10)
        pygame.draw.rect(screen, (0,255,0), snake_rect)
    
    head_rect = pygame.Rect(Snake.head_x, Snake.head_y, 10, 10)
    pygame.draw.rect(screen, (255,0,0), snake_food)
    if head_rect.colliderect(snake_food):
        Snake.score += 1
        new_tail = Snake.total_body[-1]
        new_tail[0] =  new_tail[0] - 10
        Snake.total_body.append(new_tail)
        snake_food = Snake.food()

    text = font.render(f"Score: {Snake.score}", True, (255,255,255))
    screen.blit(text, text_rect)
    pygame.display.flip()
    clock.tick(30)


    
pygame.quit()