import pygame
import random
from collections import Counter

TILE_WIDTH = 40
TILE_HEIGHT = 60
TILE_COLOR = (180, 180, 255)
TILE_BORDER = (100, 100, 255)
TILE_SELECTED = (255, 200, 100)

# Przesunięcia warstw
LAYER_OFFSET_X = 20
LAYER_OFFSET_Y = 30

# Typy płytek i ich kolory
TILE_TYPES = {
    0: (255, 0, 0),      # Czerwony
    1: (0, 255, 0),      # Zielony
    2: (0, 0, 255),      # Niebieski
    3: (255, 255, 0),    # Żółty
    4: (255, 0, 255),    # Magenta
    5: (0, 255, 255),    # Cyjan
    6: (255, 128, 0),    # Pomarańczowy
    7: (128, 0, 255),    # Fioletowy
    8: (0, 128, 255),    # Jasnoniebieski
}

class BaseTile(pygame.sprite.Sprite):
    def __init__(self, position, tile_type=None):
        super().__init__()
        self.x, self.y, self.z = position
        self.visible = True
        self.selected = False
        self.type = tile_type if tile_type is not None else 0
        self.color = TILE_TYPES[self.type]
        self.image = pygame.Surface((TILE_WIDTH, TILE_HEIGHT))
        self.rect = self.image.get_rect()

    def draw(self, surface, scale=1.0, bounce=0):
        if not self.visible:
            return

        # Obliczanie pozycji z uwzględnieniem przesunięcia warstwy i odbicia
        draw_x = self.x + (self.z * LAYER_OFFSET_X)
        draw_y = self.y + (self.z * LAYER_OFFSET_Y) - bounce

        # Obliczanie przeskalowanych wymiarów
        width = int(TILE_WIDTH * scale)
        height = int(TILE_HEIGHT * scale)
        
        # Dostosowanie pozycji do zachowania punktu centralnego
        draw_x += (TILE_WIDTH - width) // 2
        draw_y += (TILE_HEIGHT - height) // 2

        # Rysowanie tła płytki
        rect = pygame.Rect(draw_x, draw_y, width, height)
        color = TILE_SELECTED if self.selected else self.color
        pygame.draw.rect(surface, color, rect)
        pygame.draw.rect(surface, TILE_BORDER, rect, 2)

        # Rysowanie symbolu płytki
        font = pygame.font.SysFont(None, int(24 * scale))
        symbol = str(self.type)
        text = font.render(symbol, True, (0, 0, 0))
        text_rect = text.get_rect(center=(draw_x + width // 2, draw_y + height // 2))
        surface.blit(text, text_rect)

    def matches(self, other_tile):
        return self.type == other_tile.type

    def position(self):
        return (self.x, self.y, self.z)

class Tile(BaseTile):
    def __init__(self, position, tile_type=None):
        super().__init__(position, tile_type)
        self.special_effect = False

    def draw(self, surface, scale=1.0, bounce=0):
        super().draw(surface, scale, bounce)
        if self.special_effect:
            # Dodanie efektu świecenia dla specjalnych płytek
            glow_rect = pygame.Rect(
                self.x + (self.z * LAYER_OFFSET_X) - 5,
                self.y + (self.z * LAYER_OFFSET_Y) - 5,
                TILE_WIDTH + 10,
                TILE_HEIGHT + 10
            )
            pygame.draw.rect(surface, (255, 255, 255, 128), glow_rect, 2)

    @staticmethod
    def validate_tile_distribution(tiles):
        """Sprawdza czy rozkład płytek jest prawidłowy dla możliwego do ukończenia poziomu."""
        # Liczenie wystąpień każdego typu płytki
        type_counts = Counter(tile.type for tile in tiles)

        # Sprawdzenie czy wszystkie typy płytek występują parzystą liczbę razy
        for count in type_counts.values():
            if count % 2 != 0:
                return False

        # Sprawdzenie czy całkowita liczba płytek jest parzysta
        if len(tiles) % 2 != 0:
            return False

        return True



