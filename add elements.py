import pygame
pygame.init()
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("My First Game")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
font = pygame.font.SysFont(None, 40)
text = font.render("Hello Game!", True, WHITE)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BLUE)
    pygame.draw.rect(screen, WHITE, (200, 150, 100, 50))
    screen.blit(text, (180, 100))
    pygame.display.update()
pygame.quit()