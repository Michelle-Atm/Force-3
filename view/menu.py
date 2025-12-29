import pygame

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 30, bold=True)

    def draw_options(self, title, options):
        sw, sh = self.screen.get_size()
        rects = []
        title_surf = self.font.render(title, True, (255, 255, 255))
        self.screen.blit(title_surf, (sw//2 - title_surf.get_width()//2, sh//6))

        btn_w, btn_h, spacing = 280, 60, 15
        start_y = sh//2 - (len(options)*(btn_h+spacing))//3

        for i, text in enumerate(options):
            rect = pygame.Rect(sw//2 - btn_w//2, start_y + i*(btn_h+spacing), btn_w, btn_h)
            is_hover = rect.collidepoint(pygame.mouse.get_pos())
            color = (100, 40, 40) if text == "Retour" else ((80, 80, 80) if is_hover else (50, 50, 50))
            pygame.draw.rect(self.screen, color, rect, border_radius=10)
            pygame.draw.rect(self.screen, (200, 200, 200), rect, 2, 10)
            txt_surf = self.font.render(text, True, (255, 255, 255))
            self.screen.blit(txt_surf, txt_surf.get_rect(center=rect.center))
            rects.append(rect)
        return rects

    def draw_main_menu(self): return self.draw_options("FORCE 3", ["Play", "Quit"])
    def draw_mode_menu(self): return self.draw_options("Mode", ["1P VS 1P", "1P VS CPU", "CPU VS CPU", "Retour"])
    def draw_color_menu(self): return self.draw_options("Couleur", ["White", "Black", "Retour"])