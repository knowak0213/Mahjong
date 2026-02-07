import pygame
import sys
from gameboard import SoundManager

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
BLUE = (70, 130, 180)
HOVER_COLOR = (100, 150, 200)  # Jaśniejszy niebieski dla efektu najechania

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Mahjong Solitaire - Menu")
font = pygame.font.SysFont(None, 48)

# Inicjalizacja menedżera dźwięku
sound_manager = SoundManager()
sound_manager.play_menu_music()

class Button:
    def __init__(self, text, x, y, screen, width=200, height=50):
        self.text = text
        self.x = x
        self.y = y
        self.screen = screen
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x - width//2, y - height//2, width, height)
        self.is_hovered = False
        self.scale = 1.0

    def draw(self):
        # Aktualizacja skali na podstawie najechania
        target_scale = 1.1 if self.is_hovered else 1.0
        self.scale += (target_scale - self.scale) * 0.2  # Płynne przejście
        
        # Obliczanie przeskalowanych wymiarów
        scaled_width = int(self.width * self.scale)
        scaled_height = int(self.height * self.scale)
        
        # Obliczanie pozycji do zachowania punktu centralnego
        draw_x = self.x - scaled_width // 2
        draw_y = self.y - scaled_height // 2
        
        # Rysowanie przycisku
        color = HOVER_COLOR if self.is_hovered else BLUE
        rect = pygame.Rect(draw_x, draw_y, scaled_width, scaled_height)
        pygame.draw.rect(self.screen, color, rect)
        pygame.draw.rect(self.screen, WHITE, rect, 2)
        
        # Rysowanie tekstu
        text_surface = font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=(self.x, self.y))
        self.screen.blit(text_surface, text_rect)
        
        # Aktualizacja prostokąta kolizji
        self.rect = rect

    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)

def menu():
    selected_level = None
    
    # Tworzenie przycisków
    title = "Mahjong"
    level1_btn = Button("Poziom 1", SCREEN_WIDTH // 2, 180, screen)
    level2_btn = Button("Poziom 2", SCREEN_WIDTH // 2, 240, screen)
    level3_btn = Button("Poziom 3", SCREEN_WIDTH // 2, 300, screen)
    quit_btn = Button("Wyjście", SCREEN_WIDTH // 2, 360, screen)
    
    while selected_level is None:
        screen.fill(GRAY)
        
        # Rysowanie tytułu
        title_surface = font.render(title, True, WHITE)
        title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title_surface, title_rect)
        
        # Sprawdzanie stanu najechania dla wszystkich przycisków
        mouse_pos = pygame.mouse.get_pos()
        level1_btn.check_hover(mouse_pos)
        level2_btn.check_hover(mouse_pos)
        level3_btn.check_hover(mouse_pos)
        quit_btn.check_hover(mouse_pos)
        
        # Rysowanie wszystkich przycisków
        level1_btn.draw()
        level2_btn.draw()
        level3_btn.draw()
        quit_btn.draw()
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sound_manager.stop_all()
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if level1_btn.rect.collidepoint(event.pos):
                    from levels import Level1
                    sound_manager.stop_all()
                    selected_level = Level1()
                elif level2_btn.rect.collidepoint(event.pos):
                    from levels import Level2
                    sound_manager.stop_all()
                    selected_level = Level2()
                elif level3_btn.rect.collidepoint(event.pos):
                    from levels import Level3
                    sound_manager.stop_all()
                    selected_level = Level3()
                elif quit_btn.rect.collidepoint(event.pos):
                    sound_manager.stop_all()
                    pygame.quit()
                    sys.exit()
    
    return selected_level

