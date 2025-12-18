import pygame

pygame.init()
screen_width, screen_height = 500, 500
screen = pygame.display.set_mode((screen_width, screen_height)) 
pygame.display.set_caption("Pygame Window with Picture")

#Load and scale the image
Background_image = pygame.transform.scale(pygame.image.load("image.jpeg"), (screen_width, screen_height))

penguin_image = pygame.transform.scale(pygame.image.load("image2.png"), (200, 200))

penguin_rect = penguin_image.get_rect(center=(screen_width // 2, screen_height // 2 - 30))

text = pygame.font.Font(None, 36).render("Hello, Pygame!", True, pygame.Color('Black'))

text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2 + 110))

def Game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.blit(Background_image, (0, 0))  # Draw the background image
        screen.blit(penguin_image, penguin_rect)  # Draw the penguin image
        screen.blit(text, text_rect)  # Draw the text

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()

if __name__ == "__main__":
    Game_loop()