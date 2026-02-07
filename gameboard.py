import pygame
from tileset import TileSet
from tile import Tile
from levels import Level1, Level2, Level3
import math
import os

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.menu_music = pygame.mixer.Sound(os.path.join("sounds", "menu_music.mp3"))
        self.game_music = pygame.mixer.Sound(os.path.join("sounds", "game_music.mp3"))
        self.match_sound = pygame.mixer.Sound(os.path.join("sounds", "match.mp3"))
        self.win_sound = pygame.mixer.Sound(os.path.join("sounds", "win.mp3"))
        self.lose_sound = pygame.mixer.Sound(os.path.join("sounds", "lose.mp3"))

        self.menu_music.set_volume(0.3)
        self.game_music.set_volume(0.3)
        self.match_sound.set_volume(0.15)
        self.win_sound.set_volume(0.15)
        self.lose_sound.set_volume(0.15)

    def play_menu_music(self):
        self.menu_music.play(-1)  # -1 loop

    def play_game_music(self):
        self.game_music.play(-1)

    def play_match_sound(self):
        self.match_sound.play()

    def play_win_sound(self):
        self.win_sound.play()

    def play_lose_sound(self):
        self.lose_sound.play()

    def stop_all(self):
        pygame.mixer.stop()

class GameBoard:
    def __init__(self, level):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Mahjong")
        self.clock = pygame.time.Clock()
        self.running = True

        self.tileset = TileSet()
        self.selected = []
        self.game_over = False
        self.won = False
        
        # Menedżer dźwięku
        self.sound_manager = SoundManager()
        self.sound_manager.play_game_music()
        
        # Śledzenie punktów i czasu
        self.points = 0
        self.start_time = pygame.time.get_ticks()
        self.final_time = None
        
        # Funkcjonalność zapisywania
        self.level_number = 1 if isinstance(level, Level1) else (2 if isinstance(level, Level2) else 3)
        self.name_input = ""
        self.is_inputting_name = False
        
        # Właściwości animacji
        self.animating_tiles = []  # Lista (płytka, typ_animacji, postęp)
        self.win_lose_scale = 1.0
        self.win_lose_scale_dir = 0.01

        # Inicjalizacja płytek z prawidłowym rozkładem
        self.tileset.initialize_tiles(level.get_layout())

        # Load background image
        self.background = pygame.image.load("image/background.jpg")
        self.background = pygame.transform.scale(self.background, (800, 600))

    def check_win(self):
        return all(not tile.visible for tile in self.tileset.tiles)

    def check_lose(self):
        visible_tiles = [tile for tile in self.tileset.tiles if tile.visible]
        for i, tile1 in enumerate(visible_tiles):
            if not self.tileset.is_tile_free(tile1):
                continue
            for tile2 in visible_tiles[i + 1:]:
                if tile1.matches(tile2) and self.tileset.is_tile_free(tile2):
                    return False
        return True

    def draw_game_over(self):
        overlay = pygame.Surface((800, 600))
        overlay.fill((0, 0, 0))
        overlay.set_alpha(128)
        self.screen.blit(overlay, (0, 0))

        # Rysowanie tytułu z animacją pulsowania
        font = pygame.font.SysFont(None, 72)
        title = "Wygrana!" if self.won else "Koniec gry!"
        title_color = (0, 255, 0) if self.won else (255, 0, 0)
        title_surface = font.render(title, True, title_color)
        title_rect = title_surface.get_rect(center=(400, 200))
        
        # Zastosowanie skalowania pulsowania
        scaled_surface = pygame.transform.scale(title_surface, 
            (int(title_rect.width * self.win_lose_scale), 
             int(title_rect.height * self.win_lose_scale)))
        scaled_rect = scaled_surface.get_rect(center=(400, 200))
        self.screen.blit(scaled_surface, scaled_rect)

        # Rysowanie końcowych statystyk
        stats_font = pygame.font.SysFont(None, 48)
        time_text = stats_font.render(f"Czas: {self.final_time} sekund", True, (255, 255, 255))
        points_text = stats_font.render(f"Punkty: {self.points}", True, (255, 255, 255))
        time_rect = time_text.get_rect(center=(400, 250))
        points_rect = points_text.get_rect(center=(400, 300))
        self.screen.blit(time_text, time_rect)
        self.screen.blit(points_text, points_rect)

        # Rysowanie pola do wpisania nazwy jeśli aktywne
        if self.is_inputting_name:
            input_font = pygame.font.SysFont(None, 36)
            input_text = input_font.render(f"Wpisz swoje imię: {self.name_input}", True, (255, 255, 255))
            input_rect = input_text.get_rect(center=(400, 350))
            self.screen.blit(input_text, input_rect)
            submit_btn = self.draw_button("Zapisz", 400, 400)
            return None, None, submit_btn

        # Rysowanie przycisków
        if self.won:
            submit_btn = self.draw_button("Wyniki", 400, 380)
            menu_btn = self.draw_button("Menu", 400, 460)
            quit_btn = self.draw_button("Wyjście", 400, 540)
            return menu_btn, quit_btn, submit_btn
        else:
            menu_btn = self.draw_button("Menu", 400, 380)
            quit_btn = self.draw_button("Wyjście", 400, 460)
            return menu_btn, quit_btn, None

    def draw_button(self, text, x, y, width=200, height=50):
        font = pygame.font.SysFont(None, 48)
        rect = pygame.Rect(x - width//2, y - height//2, width, height)
        
        # Sprawdzenie najechania myszką
        mouse_pos = pygame.mouse.get_pos()
        is_hovered = rect.collidepoint(mouse_pos)
        
        # Rysowanie przycisku
        color = (100, 150, 200) if is_hovered else (70, 130, 180)
        pygame.draw.rect(self.screen, color, rect)
        pygame.draw.rect(self.screen, (255, 255, 255), rect, 2)
        
        # Rysowanie tekstu
        text_surface = font.render(text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=rect.center)
        self.screen.blit(text_surface, text_rect)
        
        return rect

    def run(self):
        while self.running:
            if not self.handle_events():
                return False
            self.update()
            self.draw()
            self.clock.tick(60)
        return self.game_over and self.won

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.sound_manager.stop_all()
                self.running = False
                return False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.game_over:
                    menu_btn, quit_btn, submit_btn = self.draw_game_over()
                    if submit_btn and submit_btn.collidepoint(event.pos):
                        if self.is_inputting_name:
                            self.save_score()
                            self.is_inputting_name = False
                        else:
                            self.is_inputting_name = True
                    elif menu_btn and menu_btn.collidepoint(event.pos):
                        self.sound_manager.stop_all()
                        self.running = False
                        return False
                    elif quit_btn and quit_btn.collidepoint(event.pos):
                        self.sound_manager.stop_all()
                        pygame.quit()
                        exit()
                else:
                    tile = self.tileset.get_tile_at_pos(pygame.mouse.get_pos())
                    if tile and self.tileset.is_tile_free(tile):
                        if tile.selected:
                            tile.selected = False
                            self.selected.remove(tile)
                        else:
                            tile.selected = True
                            self.selected.append(tile)
                            # Dodanie animacji odbicia
                            self.animating_tiles.append((tile, 'bounce', 0))

                        if len(self.selected) == 2:
                            t1, t2 = self.selected
                            if t1.matches(t2):
                                # Dodanie punktów za dopasowanie
                                self.points += 100
                                # Odtworzenie dźwięku dopasowania
                                self.sound_manager.play_match_sound()
                                # Dodanie animacji zmniejszania
                                self.animating_tiles.append((t1, 'scale', 0))
                                self.animating_tiles.append((t2, 'scale', 0))
                            t1.selected = False
                            t2.selected = False
                            self.selected.clear()

            elif event.type == pygame.KEYDOWN and self.is_inputting_name:
                if event.key == pygame.K_RETURN:
                    self.save_score()
                    self.is_inputting_name = False
                elif event.key == pygame.K_BACKSPACE:
                    self.name_input = self.name_input[:-1]
                elif len(self.name_input) < 20:  # Limit długości nazwy
                    self.name_input += event.unicode

        return True

    def update(self):
        if not self.game_over:
            if self.check_win():
                self.game_over = True
                self.won = True
                self.final_time = (pygame.time.get_ticks() - self.start_time) // 1000
                self.sound_manager.stop_all()  # Zatrzymanie muzyki gry
                self.sound_manager.play_win_sound()
            elif self.check_lose():
                self.game_over = True
                self.won = False
                self.final_time = (pygame.time.get_ticks() - self.start_time) // 1000
                self.sound_manager.stop_all()  # Zatrzymanie muzyki gry
                self.sound_manager.play_lose_sound()
        
        # Aktualizacja animacji
        new_animating_tiles = []
        for tile, anim_type, progress in self.animating_tiles:
            progress += 0.1
            if anim_type == 'scale' and progress >= 1:
                tile.visible = False
            elif anim_type == 'bounce' and progress >= 1:
                continue
            else:
                new_animating_tiles.append((tile, anim_type, progress))
        self.animating_tiles = new_animating_tiles

        # Update win/lose screen pulse
        if self.game_over:
            self.win_lose_scale += self.win_lose_scale_dir
            if self.win_lose_scale > 1.1 or self.win_lose_scale < 0.9:
                self.win_lose_scale_dir *= -1

    def draw(self):
        # Draw background
        self.screen.blit(self.background, (0, 0))
        
        # self.screen.fill((30, 30, 30))  # <-- remove or comment out this line
        
        # Draw tiles with animations
        for tile in self.tileset.tiles:
            if not tile.visible:
                continue
                
            # Find animation if exists
            anim = next((a for a in self.animating_tiles if a[0] == tile), None)
            if anim:
                tile, anim_type, progress = anim
                if anim_type == 'scale':
                    scale = 1 - progress
                    tile.draw(self.screen, scale)
                elif anim_type == 'bounce':
                    bounce = abs(math.sin(progress * math.pi)) * 10
                    tile.draw(self.screen, 1, bounce)
                else:
                    tile.draw(self.screen)
            else:
                tile.draw(self.screen)
        
        # Draw points and time
        if not self.game_over:
            font = pygame.font.SysFont(None, 36)
            points_text = font.render(f"Points: {self.points}", True, (255, 255, 255))
            elapsed_time = (pygame.time.get_ticks() - self.start_time) // 1000
            time_text = font.render(f"Time: {elapsed_time}s", True, (255, 255, 255))
            self.screen.blit(points_text, (10, 10))
            self.screen.blit(time_text, (10, 50))
        
        if self.game_over:
            self.draw_game_over()
            
        pygame.display.flip()

    def save_score(self):
        with open("scores.txt", "a") as f:
            f.write(f"{self.name_input},{self.points}pts,{self.final_time}s,Level {self.level_number}\n")
