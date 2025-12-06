import pygame
from view.menu import Menu

class GameView:
    """
    :param screen: pygame display surface
    :param model: GameModel
    """
    def __init__(self, screen, model):
        self.screen = screen
        self.model = model
        self.menu = Menu(screen)

        self.state = "main_menu"
        self.buttons = []
        self.tile_size = 150

        self.board_offset = (0, 0)
        self.board_size = (0, 0)

        self.clock = pygame.time.Clock()

        # Police pour afficher les messages (victoire / aide)
        # pygame.init() doit déjà être appelé par main.py
        try:
            self.font_title = pygame.font.SysFont(None, 64)
            self.font_small = pygame.font.SysFont(None, 28)
        except Exception:
            self.font_title = None
            self.font_small = None

        # Chargement de l'image de fond (si elle existe)
        try:
            self.background = pygame.image.load("view/images/img.png").convert()
            self.background = pygame.transform.scale(self.background, (self.screen.get_size()[0], self.screen.get_size()[1]))
        except:
            self.background = None

    def draw(self):
        """
        Draw the whole screen with its content
        """
        pygame.display.set_caption("Force 3")
        # If a background image was loaded, use it for menu screens; otherwise, fill with a neutral color
        menu_states_with_bg = {"main_menu", "mode_menu", "color_menu"}
        if self.background and self.state in menu_states_with_bg:
            # Background was already scaled to screen size in __init__
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill((30, 30, 30))

        if self.state == "main_menu":
            self.buttons = self.menu.draw_main_menu()

        elif self.state == "mode_menu":
            self.buttons = self.menu.draw_mode_menu()

        elif self.state == "color_menu":
            self.buttons = self.menu.draw_color_menu()

        elif self.state == "board":
            self.draw_board()

        # Si la partie est terminée, afficher un message par-dessus le plateau
        if self.model.winner is not None:
            self._draw_winner_overlay()

        pygame.display.flip()
        self.clock.tick(60)

    def draw_board(self):
        """
        Draw the board taking into account Dictionary structure
        """
        # self.screen.blit(self.background, (0, 0))

        board = self.model.board.grid
        rows, cols = len(board), len(board[0])

        board_width = cols * self.tile_size
        board_height = rows * self.tile_size

        screen_w, screen_h = self.screen.get_size()
        offset_x = (screen_w - board_width) // 2
        offset_y = (screen_h - board_height) // 2

        self.board_offset = (offset_x, offset_y)
        self.board_size = (board_width, board_height)

        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                x = offset_x + j * self.tile_size
                y = offset_y + i * self.tile_size

                # --- 1. DESSINER LE FOND (Tuile ou Trou) ---
                # C'est ici que ça bloquait avant : on lit le dictionnaire
                if cell['is_tile']:
                    # C'est une tuile carrée (couleur ocre/claire)
                    pygame.draw.rect(self.screen, (200, 165, 0), (x, y, self.tile_size, self.tile_size))
                    # Bordure blanche
                    pygame.draw.rect(self.screen, (255, 255, 255), (x, y, self.tile_size, self.tile_size), width=2)
                else:
                    # C'est le TROU (pas de tuile) -> Fond sombre
                    pygame.draw.rect(self.screen, (50, 50, 50), (x, y, self.tile_size, self.tile_size))
                    # Pas de bordure pour le trou

                # --- 2. DESSINER LE PION (Si présent) ---
                if cell['pion'] is not None:
                    self.draw_piece(cell['pion'], x, y)

        # Dessiner le pion en cours de déplacement (Drag & Drop)
        if self.model.dragging:
            self.draw_dragged_piece()

    def draw_piece(self, color_str, x, y):
        """
        Draw a piece
        :param color_str: "white" or "black"
        :param x: top-left x
        :param y: top-left y
        """
        cx = x + self.tile_size // 2
        cy = y + self.tile_size // 2

        if color_str == "black":
            # Contour gris pour voir le noir sur fond noir si besoin
            pygame.draw.circle(self.screen, (100, 100, 100), (cx, cy), 42)
            pygame.draw.circle(self.screen, (0, 0, 0), (cx, cy), 40)

        elif color_str == "white":
            pygame.draw.circle(self.screen, (100, 100, 100), (cx, cy), 42)
            pygame.draw.circle(self.screen, (255, 255, 255), (cx, cy), 40)

    def draw_dragged_piece(self):
        """
        Draw the dragged piece in motion
        """
        # On regarde la couleur du joueur actuel ou celle enregistrée lors du start_drag
        if self.model.drag_piece_color:
            piece_color = self.model.drag_piece_color
        else:
            piece_color = self.model.color

        if not self.model.drag_pixel_pos:
            return

        mx, my = self.model.drag_pixel_pos
        
        # Dessin du cercle sous la souris
        rgb = (0, 0, 0) if piece_color == "black" else (255, 255, 255)
        pygame.draw.circle(self.screen, (100, 100, 100), (mx, my), 42)
        pygame.draw.circle(self.screen, rgb, (mx, my), 40)

    def _draw_winner_overlay(self):
        """Dessine un panneau indiquant le vainqueur et les touches disponibles."""
        screen_w, screen_h = self.screen.get_size()

        # Fond semi-transparent
        overlay = pygame.Surface((screen_w, screen_h), flags=pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))

        raw = self.model.winner if self.model.winner else "?"
        winner = "Blanc" if raw == "white" else ("Noir" if raw == "black" else raw)
        title_text = f"Victoire de {winner} !"

        if self.font_title:
            title_surf = self.font_title.render(title_text, True, (255, 255, 255))
            title_rect = title_surf.get_rect(center=(screen_w//2, screen_h//2 - 20))
            self.screen.blit(title_surf, title_rect)

        # Instruction small
        if self.font_small:
            info = "Appuyez sur R pour recommencer, ESC pour quitter"
            info_surf = self.font_small.render(info, True, (220, 220, 220))
            info_rect = info_surf.get_rect(center=(screen_w//2, screen_h//2 + 30))
            self.screen.blit(info_surf, info_rect)
