import pygame
from .menu import Menu

class GameView:
    def __init__(self, screen, model):
        self.screen = screen
        self.model = model
        self.menu = Menu(screen)
        self.state = "main_menu"
        self.buttons = []
        self.tile_size = 100
        self.board_offset = (0, 0)
        
        try:
            self.font_ui = pygame.font.SysFont("Arial", 30, bold=True)
            self.font_winner = pygame.font.SysFont("Arial", 50, bold=True)
            self.font_instr = pygame.font.SysFont("Arial", 25, italic=True)
            self._bg_raw = pygame.image.load("view/images/img.png").convert()
            self.update_background()
        except:
            self.font_ui = self.font_winner = self.font_instr = self._bg_raw = self.background = None

    def update_background(self):
        if self._bg_raw:
            self.background = pygame.transform.scale(self._bg_raw, self.screen.get_size())

    def draw(self):
        if self.state in ["main_menu", "mode_menu", "color_menu"] and self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill((30, 30, 30))

        if self.state == "main_menu": self.buttons = self.menu.draw_main_menu()
        elif self.state == "mode_menu": self.buttons = self.menu.draw_mode_menu()
        elif self.state == "color_menu": self.buttons = self.menu.draw_color_menu()
        elif self.state == "board":
            self.draw_board()
            self._draw_status()

        if self.model.winner:
            self._draw_winner_overlay()

        pygame.display.flip()

    def _draw_status(self):
        color_txt = "Blanc" if self.model.color == "white" else "Noir"
        color_rgb = (255, 255, 255) if self.model.color == "white" else (150, 150, 150)
        surf = self.font_ui.render(f"Tour : {color_txt}", True, color_rgb)
        self.screen.blit(surf, (20, 20))

    def draw_board(self):
        board = self.model.board.grid
        sw, sh = self.screen.get_size()
        self.tile_size = min(sw // 5, sh // 5)
        ox, oy = (sw - 3*self.tile_size)//2, (sh - 3*self.tile_size)//2
        self.board_offset = (ox, oy)

        for r in range(3):
            for c in range(3):
                x, y = ox + c * self.tile_size, oy + r * self.tile_size
                cell = board[r][c]
                color = (200, 160, 40) if cell['is_tile'] else (40, 40, 40)
                pygame.draw.rect(self.screen, color, (x, y, self.tile_size, self.tile_size))
                if cell['is_tile']:
                    pygame.draw.rect(self.screen, (255, 255, 255), (x, y, self.tile_size, self.tile_size), 2)
                if cell['pion']: self.draw_piece(cell['pion'], x, y)
        if self.model.dragging: self.draw_dragged_piece()

    def draw_piece(self, color, x, y):
        radius = int(self.tile_size * 0.35)
        cx, cy = x + self.tile_size//2, y + self.tile_size//2
        rgb = (255, 255, 255) if color == "white" else (0, 0, 0)
        pygame.draw.circle(self.screen, rgb, (cx, cy), radius)
        pygame.draw.circle(self.screen, (100, 100, 100), (cx, cy), radius, 2)

    def draw_dragged_piece(self):
        if self.model.drag_pixel_pos:
            mx, my = self.model.drag_pixel_pos
            rgb = (255, 255, 255) if self.model.drag_piece_color == "white" else (0, 0, 0)
            pygame.draw.circle(self.screen, rgb, (mx, my), int(self.tile_size*0.35))

    def _draw_winner_overlay(self):
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))

        winner_name = "BLANC" if self.model.winner == "white" else "NOIR"
        surf = self.font_winner.render(f"VICTOIRE DES {winner_name} !", True, (255, 215, 0))
        self.screen.blit(surf, surf.get_rect(center=(self.screen.get_size()[0]//2, self.screen.get_size()[1]//2 - 40)))

        instr = "Appuyez sur [R] pour rejouer ou [ESC] pour quitter"
        instr_surf = self.font_instr.render(instr, True, (255, 255, 255))
        self.screen.blit(instr_surf, instr_surf.get_rect(center=(self.screen.get_size()[0]//2, self.screen.get_size()[1]//2 + 50)))