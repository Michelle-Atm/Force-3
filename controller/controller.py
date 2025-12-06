import pygame
import time
from model.challenger import Force3AI

class GameController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.ai = Force3AI(model)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_mouse_click(event.pos)
        elif event.type == pygame.KEYDOWN:
            self.handle_keydown(event)
        elif event.type == pygame.MOUSEMOTION and self.model.dragging:
            self.handle_drag_motion(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP and self.model.dragging:
            self.handle_mouse_up(event.pos)

    def handle_mouse_click(self, pos):
        state = self.view.state
        buttons = self.view.buttons

        if not buttons and state != "board":
            return

        # Main menu
        if state == "main_menu":
            if buttons[0].collidepoint(pos):
                self.view.state = "mode_menu"
                pygame.time.delay(200)
            elif buttons[1].collidepoint(pos):
                pygame.quit()
                exit()

        # Mode selection
        elif state == "mode_menu":
            # Buttons were reordered: 0 -> 1v2 (1P vs 1P), 1 -> 1vCPU, 2 -> CPUvCPU
            if buttons[0].collidepoint(pos):
                # 1P vs 1P (two human players)
                self.model.mode = "1v2"
                self.view.state = "color_menu"
            elif buttons[1].collidepoint(pos):
                # 1P vs CPU
                self.model.mode = "1vCPU"
                self.view.state = "color_menu"
            elif buttons[2].collidepoint(pos):
                # CPU VS CPU
                self.model.mode = "CPUvCPU"
                self.model.ai_color = "both" # L'IA joue les deux
                self.view.state = "board"
                self.start_game_check() # <--- DÉMARRAGE AUTO
            pygame.time.delay(200)

        # Color selection (Seulement pour 1v1 ou 1vCPU)
        elif state == "color_menu":
            user_color = None
            if buttons[0].collidepoint(pos): # User chooses WHITE
                user_color = "white"
                self.model.color = "white"
            elif buttons[1].collidepoint(pos): # User chooses BLACK
                user_color = "black"
                self.model.color = "black"

            if user_color:
                # Configuration de l'IA selon le choix du joueur
                if self.model.mode == "1vCPU":
                    if user_color == "white":
                        self.model.ai_color = "black"
                    else:
                        self.model.ai_color = "white"
                else:
                    self.model.ai_color = None # Pas d'IA en 1v2

                # IMPORTANT : Blanc commence toujours
                # self.model.color = "white"
                
                self.view.state = "board"
                self.start_game_check() # <--- DÉMARRAGE AUTO
                pygame.time.delay(250)

        # When playing the game
        elif state == "board":
            self.handle_board_click(pos)

    def start_game_check(self):
        """Vérifie si l'IA doit jouer le tout premier coup."""
        self.view.draw() # Force un premier affichage du plateau vide
        pygame.display.flip()
        
        # Si c'est le tour de l'IA (ex: Joueur a pris Noir, donc IA est Blanc)
        if self.should_ai_play():
            self.trigger_ai_turn()

    def should_ai_play(self):
        """Retourne True si c'est au tour de l'IA de jouer."""
        if self.model.winner: return False
        
        # Mode CPU vs CPU : L'IA joue toujours
        if self.model.mode == "CPUvCPU":
            return True
            
        # Mode 1 vs CPU : L'IA joue si c'est sa couleur
        if self.model.mode == "1vCPU" and self.model.color == self.model.ai_color:
            return True
            
        return False

    def handle_board_click(self, pos):
        # Si c'est au tour de l'IA, on empêche l'humain de cliquer
        if self.should_ai_play():
            return

        if self.model.winner:
            # Déjà terminé, on signale qui a gagné dans le terminal en français
            winner_label = "Blanc" if self.model.winner == "white" else "Noir"
            print(f"Victoire de {winner_label} !")
            return

        ox, oy = self.view.board_offset
        tile_size = self.view.tile_size
        mx, my = pos
        col = (mx - ox) // tile_size
        row = (my - oy) // tile_size

        if row < 0 or col < 0: return
        board = self.model.board.grid
        rows = len(board)
        cols = len(board[0])
        if row >= rows or col >= cols: return

        self.on_cell_clicked(row, col)

    def on_cell_clicked(self, row: int, col: int):
        cell = self.model.board.grid[row][col]
        current_color = self.model.color
        
        # 1. PLACEMENT
        if self.model.players[current_color] > 0:
            if cell['is_tile'] and cell['pion'] is None:
                self.model.board.grid[row][col]['pion'] = current_color
                self.model.players[current_color] -= 1
                self.finish_turn()
            return

        # 2. MOUVEMENT
        # A. Drag (Vol)
        if cell['pion'] == current_color:
            self.start_drag(row, col)
            return

        # B. Slide
        if cell['is_tile']:
            if self.model.apply_slide(row, col):
                self.finish_turn()

    # ... (start_drag, handle_drag_motion, handle_mouse_up, cancel_drag, reset_drag_state restent IDENTIQUES) ...
    # ... Recopie les depuis le code précédent ...
    
    # Pour être sûr, je remets start_drag et handle_mouse_up ici :
    def start_drag(self, row: int, col: int):
        self.model.dragging = True
        self.model.drag_piece_color = self.model.color
        self.model.drag_origin = (row, col)
        self.model.board.grid[row][col]['pion'] = None

    def handle_drag_motion(self, pos):
        self.model.drag_pixel_pos = pos

    def handle_mouse_up(self, pos):
        ox, oy = self.view.board_offset
        tile = self.view.tile_size
        col = (pos[0] - ox) // tile
        row = (pos[1] - oy) // tile

        board = self.model.board.grid
        rows, cols = len(board), len(board[0])
        
        drop_valid = False
        if 0 <= row < rows and 0 <= col < cols:
            target = board[row][col]
            if target['is_tile'] and target['pion'] is None:
                drop_valid = True

        if drop_valid:
            board[row][col]['pion'] = self.model.color
            self.reset_drag_state()
            self.finish_turn()
        else:
            self.cancel_drag()

    def cancel_drag(self):
        row, col = self.model.drag_origin
        self.model.board.grid[row][col]['pion'] = self.model.color
        self.reset_drag_state()

    def reset_drag_state(self):
        self.model.dragging = False
        self.model.drag_origin = None
        self.model.drag_pixel_pos = None

    # --- FIN DES MÉTHODES IDENTIQUES ---

    def finish_turn(self):
        """Appelé après chaque coup valide."""
        # 1. Victoire ?
        if self.model.check_win():
            winner_label = "Blanc" if self.model.winner == "white" else "Noir"
            print(f"Victoire de {winner_label} !")
            # Force un redraw pour afficher le panneau de victoire immédiatement
            self.view.draw()
            return

        # 2. Changement de joueur
        self.model.switch_player()
        self.view.draw() # Mise à jour visuelle immédiate

        # 3. Est-ce que c'est à l'IA de jouer maintenant ?
        if self.should_ai_play():
            self.trigger_ai_turn()

    def trigger_ai_turn(self):
        """Lance le tour de l'IA"""
        pygame.event.pump()
        time.sleep(0.5) # Petit délai pour le réalisme
        print(f"IA ({self.model.color}) réfléchit...")
        self.ai_agent()

    def ai_agent(self):
        best_move = self.ai.find_best_move()
        
        if not best_move:
            print("IA bloquée (Pas de coup possible)")
            return

        if best_move['type'] == 'PLACE':
            r, c = best_move['row'], best_move['col']
            self.model.board.grid[r][c]['pion'] = self.model.color
            self.model.players[self.model.color] -= 1

        elif best_move['type'] == 'SLIDE':
            r, c = best_move['row'], best_move['col']
            self.model.apply_slide(r, c)

        elif best_move['type'] == 'FLY':
            fr, fc = best_move['from']
            tr, tc = best_move['to']
            self.model.board.grid[fr][fc]['pion'] = None
            self.model.board.grid[tr][tc]['pion'] = self.model.color

        self.finish_turn()

    # --- NOUVELLES FONCTIONS : gestion clavier et réinitialisation ---
    def handle_keydown(self, event):
        """Gère les touches clavier utiles en jeu (p.ex. R pour recommencer, ESC pour quitter)."""
        # Ne rien faire si la partie n'est pas terminée
        if not self.model.winner:
            return

        # Quand la partie est terminée : R = recommencer, ESC = quitter
        if event.key == pygame.K_r:
            print("Redémarrage de la partie (R)")
            self.reset_game()
        elif event.key == pygame.K_ESCAPE:
            print("Quitter (ESC)")
            pygame.quit()
            exit()

    def reset_game(self):
        """Réinitialise le modèle et relance le plateau. Conserve le mode et l'assignation IA."""
        # Reset du modèle mais on conserve le mode (si l'utilisateur redémarre)
        self.model.reset(keep_mode=True)

        # Reset visuel et état
        self.view.state = "board"
        self.view.draw()

        # Si l'IA doit jouer le premier coup, la déclencher
        if self.should_ai_play():
            self.trigger_ai_turn()
