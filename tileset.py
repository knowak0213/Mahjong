from tile import Tile, TILE_WIDTH, TILE_HEIGHT, LAYER_OFFSET_X, LAYER_OFFSET_Y
import pygame


class TileSet:
    def __init__(self):
        self.tiles = []
        try:
            self.background = pygame.image.load("image/background.jpg")
            self.background = pygame.transform.scale(self.background, (800, 600))
            print("Background loaded OK")
        except Exception as e:
            print("Background load error:", e)

    def add(self, tile):
        self.tiles.append(tile)

    def initialize_tiles(self, positions):
        #Ustawienie plytek w layout
        for pos in positions:
            if len(pos) == 4:
                x, y, z, tile_type = pos
                tile = Tile((x, y, z), tile_type)
            else:
                x, y, z = pos
                tile = Tile((x, y, z), 0)
            self.add(tile)

        # Sprawdzenie czy plansza jest do przejscia
        if not Tile.validate_tile_distribution(self.tiles):
            raise ValueError("Invalid tile distribution - level may not be beatable")

    def draw(self, surface):
        for tile in sorted(self.tiles, key=lambda t: t.z):
            tile.draw(surface)

    def get_tile_at_pos(self, pos):
        candidates = []

        for tile in self.tiles:
            if not tile.visible:
                continue
            draw_x = tile.x + (tile.z * LAYER_OFFSET_X)
            draw_y = tile.y + (tile.z * LAYER_OFFSET_Y)
            rect = pygame.Rect(draw_x, draw_y, TILE_WIDTH, TILE_HEIGHT)
            if rect.collidepoint(pos):
                candidates.append(tile)

        if not candidates:
            return None

        return max(candidates, key=lambda t: t.z)  # Płytka z najwyższej warstwy


    def is_tile_free(self, tile):
        # Płytka jest wolna jeśli:
        # 1. Nie jest przykryta przez płytki z wyższych warstw i ma przynajmniej jeden wolny bok
        x, y, z = tile.x, tile.y, tile.z
        draw_x = x + (z * LAYER_OFFSET_X)
        draw_y = y + (z * LAYER_OFFSET_Y)
        tile_rect = pygame.Rect(draw_x, draw_y, TILE_WIDTH, TILE_HEIGHT)

        # Sprawdzenie czy przykryta
        for other in self.tiles:
            if not other.visible or other == tile:
                continue
            if other.z > z:
                ox, oy, oz = other.x, other.y, other.z
                other_draw_x = ox + (oz * LAYER_OFFSET_X)
                other_draw_y = oy + (oz * LAYER_OFFSET_Y)
                other_rect = pygame.Rect(other_draw_x, other_draw_y, TILE_WIDTH, TILE_HEIGHT)
                if other_rect.colliderect(tile_rect):
                    return False

        # Sprawdzenie boków
        left_free = True
        right_free = True
        margin = 1

        for other in self.tiles:
            if not other.visible or other == tile or other.z != z:
                continue
            ox = other.x + (z * LAYER_OFFSET_X)
            oy = other.y + (z * LAYER_OFFSET_Y)

            # stykanie sie z lewej
            if abs((ox + TILE_WIDTH) - draw_x) <= margin:
                if abs(oy - draw_y) < TILE_HEIGHT:
                    left_free = False

            # stykanie się z prawej
            if abs(ox - (draw_x + TILE_WIDTH)) <= margin:
                if abs(oy - draw_y) < TILE_HEIGHT:
                    right_free = False

        return left_free or right_free

    def can_remove_tiles(self, tile1, tile2):
        # Musza byc wolne i tego samego typu
        return tile1.type == tile2.type and self.is_tile_free(tile1) and self.is_tile_free(tile2)

    def is_tile_selectable(self, tile):
        # Musi być free i nie może być przykryta
        return tile.visible and self.is_tile_free(tile)


