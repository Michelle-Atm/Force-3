import pygame
from pandas.core.util.hashing import hash_pandas_object


class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.screen_w, self.screen_h = self.screen.get_size()

        pygame.font.init()
        self.font = pygame.font.SysFont("Times New Roman", 40)

    def draw_main_menu(self):
        """
        Draw the main menu to launch the game
        """
        btn_width, btn_height = 250, 60
        spacing = 20
        title = "Force 3"
        options = ["Play", "Quit"]
        buttons = []

        # Draw title
        title_font = pygame.font.SysFont(None, 64)
        title_surf = title_font.render(title, True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(self.screen_w // 2, self.screen_h // 4))
        self.screen.blit(title_surf, title_rect)

        # compute total block height for buttons
        total_h = len(options) * btn_height + (len(options) - 1) * spacing
        start_y = (self.screen_h // 2) - (total_h // 2)

        mouse_pos = pygame.mouse.get_pos()
        hovered_any = False

        for i, text in enumerate(options):
            x = (self.screen_w - btn_width) // 2
            y = start_y + i * (btn_height + spacing)
            rect = pygame.Rect(x, y, btn_width, btn_height)

            # Hover color
            if rect.collidepoint(mouse_pos):
                color = (70, 70, 70)
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                hovered_any = True
            else:
                color = (50, 50, 50)

            # Background + border
            pygame.draw.rect(self.screen, color, rect, border_radius=8)
            pygame.draw.rect(self.screen, (200, 200, 200), rect, 2, 8)

            # Draw text
            label = self.font.render(text, True, (255, 255, 255))
            label_rect = label.get_rect(center=rect.center)
            self.screen.blit(label, label_rect)

        if not hovered_any:
            # Reset to arrow if not hovering any button
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)


    def draw_second_menu(self):
        """
        Draw the second menu to choose game mode
        """
        btn_width, btn_height = 240, 40
        title = "Choose game mode"
        spacing = 26
        options = ["1P V 2P", "1P V CP", "CP V CP"]

        # Draw title
        title_font = pygame.font.SysFont(None, 60)
        title_surf = title_font.render(title, True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(self.screen_w // 2, self.screen_h // 4))
        self.screen.blit(title_surf, title_rect)

        # compute total block height for buttons
        total_h = len(options) * btn_height + (len(options) - 1) * spacing
        start_y = (self.screen_h // 2) - (total_h // 2)
        # buttons = []

        mouse_pos = pygame.mouse.get_pos()
        hovered_any = False

        for i, text in enumerate(options):
            x = (self.screen_w - btn_width) // 2
            y = start_y + i * (btn_height + spacing)
            rect = pygame.Rect(x, y, btn_width, btn_height)
            # buttons.append((text, rect))

            # Hover color
            if rect.collidepoint(mouse_pos):
                color = (70, 70, 70)
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                hovered_any = True
            else:
                color = (50, 50, 50)

            pygame.draw.rect(self.screen, color, rect, border_radius=8)
            pygame.draw.rect(self.screen, (200, 200, 200), rect, 2, 8)

            # Draw text
            label = self.font.render(text, True, (255, 255, 255))
            label_rect = label.get_rect(center=rect.center)
            self.screen.blit(label, label_rect)

        if not hovered_any:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)


    def draw_third_menu(self):
        """
        Draw the third menu to choose piece color
        """
        btn_width, btn_height = 250, 60
        title = "Choose piece color"
        spacing = 20
        options = ["White", "Black"]

        # Draw title
        title_font = pygame.font.SysFont(None, 64)
        title_surf = title_font.render(title, True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(self.screen_w // 2, self.screen_h // 4))
        self.screen.blit(title_surf, title_rect)

        # Compute vertical center for the whole block of buttons
        total_y = len(options) * btn_height + (len(options) - 1) * spacing
        start_y = (self.screen_h // 2) - (total_y // 2)

        mouse_pos = pygame.mouse.get_pos()
        hovered_any = False

        for i, text in enumerate(options):
            x = (self.screen_w - btn_width) // 2
            y = start_y + i * (btn_height + spacing)
            rect = pygame.Rect(x, y, btn_width, btn_height)

            # Hover color
            if rect.collidepoint(mouse_pos):
                color = (70, 70, 70)
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                hovered_any = True
            else:
                color = (50, 50, 50)

            pygame.draw.rect(self.screen, color, rect, border_radius=8)
            pygame.draw.rect(self.screen, (200, 200, 200), rect, 2, 8)

            # Draw text
            label = self.font.render(text, True, (255, 255, 255))
            label_rect = label.get_rect(center=rect.center)
            self.screen.blit(label, label_rect)

        if not hovered_any:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
