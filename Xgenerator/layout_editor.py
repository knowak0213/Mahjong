import pygame
import sys

TILE_WIDTH = 40
TILE_HEIGHT = 60
BG_COLOR = (30, 30, 30)
GRID_COLOR = (50, 50, 50)

# Tile types and their colors
TILE_TYPES = {
    0: (255, 0, 0),      # Red
    1: (0, 255, 0),      # Green
    2: (0, 0, 255),      # Blue
    3: (255, 255, 0),    # Yellow
    4: (255, 0, 255),    # Magenta
    5: (0, 255, 255),    # Cyan
    6: (255, 128, 0),    # Orange
    7: (128, 0, 255),    # Purple
    8: (0, 128, 255),    # Light Blue
}

class LayoutEditor:
    def __init__(self):
        self.tiles = []  # list of (x, y, z, type)
        self.current_z = 0
        self.current_type = 0
        pygame.font.init()
        self.font = pygame.font.SysFont(None, 24)

    def handle_click(self, pos, button):
        x, y = pos
        x -= x % TILE_WIDTH
        y -= y % TILE_HEIGHT
        tile = (x, y, self.current_z, self.current_type)

        if button == 1:  # Left click = add tile
            # Remove any existing tile at this position
            self.tiles = [t for t in self.tiles if not (t[0] == x and t[1] == y and t[2] == self.current_z)]
            self.tiles.append(tile)
        elif button == 3:  # Right click = remove tile
            self.tiles = [t for t in self.tiles if not (t[0] == x and t[1] == y and t[2] == self.current_z)]

    def change_layer(self, delta):
        self.current_z = max(0, self.current_z + delta)

    def change_type(self, delta):
        self.current_type = (self.current_type + delta) % len(TILE_TYPES)

    def draw(self, screen):
        screen.fill(BG_COLOR)

        offset_x = self.current_z * 20
        offset_y = self.current_z * 30

        # Draw grid with offset
        for x in range(0, screen.get_width(), TILE_WIDTH):
            pygame.draw.line(screen, GRID_COLOR, (x + offset_x, 0), (x + offset_x, screen.get_height()))
        for y in range(0, screen.get_height(), TILE_HEIGHT):
            pygame.draw.line(screen, GRID_COLOR, (0, y + offset_y), (screen.get_width(), y + offset_y))

        # Draw tiles with layer-based offset
        for x, y, z, tile_type in self.tiles:
            draw_x = x + z * 20
            draw_y = y + z * 30
            color = TILE_TYPES[tile_type]
            pygame.draw.rect(screen, color, (draw_x, draw_y, TILE_WIDTH, TILE_HEIGHT), 2)
            text = self.font.render(str(tile_type), True, color)
            screen.blit(text, (draw_x + 2, draw_y + 2))

        # Draw current layer and type info
        layer_text = self.font.render(f"Layer Z: {self.current_z}", True, (255, 255, 255))
        type_text = self.font.render(f"Tile Type: {self.current_type}", True, (255, 255, 255))
        screen.blit(layer_text, (10, 10))
        screen.blit(type_text, (10, 40))

    def save_to_py(self, filename="layout.py"):
        with open(filename, "w") as f:
            f.write("LAYOUT = [\n")
            for x, y, z, tile_type in self.tiles:
                f.write(f"    ({x}, {y}, {z}, {tile_type}),\n")
            f.write("]\n")
        print(f"Saved to {filename}")


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Mahjong Layout Editor")
    clock = pygame.time.Clock()
    editor = LayoutEditor()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                editor.handle_click(event.pos, event.button)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    editor.change_layer(+1)
                elif event.key == pygame.K_s:
                    editor.change_layer(-1)
                elif event.key == pygame.K_a:
                    editor.change_type(-1)
                elif event.key == pygame.K_d:
                    editor.change_type(+1)
                elif event.key == pygame.K_RETURN:
                    editor.save_to_py()

        editor.draw(screen)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
