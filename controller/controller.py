import pygame
import time
from model.challenger import Force3AI



class GameController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.ai = Force3AI(model)

    def handle_event(self, event):
        if event.type == pygame.VIDEORESIZE:
            self.view.screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            self.view.update_background()
        
        # --- GESTION DU CLAVIER ---
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                # Echap fonctionne maintenant partout pour revenir au menu
                self.model.reset(keep_mode=False)
                self.view.state = "main_menu"
            
            elif self.model.winner and event.key == pygame.K_r:
                # R pour rejouer seulement quand la partie est finie
                self.model.reset(keep_mode=True)
                self.view.state = "board"
                if self.is_ai_turn(): self.trigger_ai()

        # --- GESTION DE LA SOURIS ---
        elif event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_click(event.pos)
        elif event.type == pygame.MOUSEMOTION and self.model.dragging:
            self.model.drag_pixel_pos = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and self.model.dragging:
            self.handle_mouse_up(event.pos)

    def handle_click(self, pos):
        state, btns = self.view.state, self.view.buttons
        if state == "main_menu":
            if btns[0].collidepoint(pos): self.view.state = "mode_menu"
            elif btns[1].collidepoint(pos): pygame.quit(); exit()
        elif state == "mode_menu":
            if btns[0].collidepoint(pos): self.model.mode = "1v2"; self.view.state = "color_menu"
            elif btns[1].collidepoint(pos): self.model.mode = "1vCPU"; self.view.state = "color_menu"
            elif btns[2].collidepoint(pos): 
                self.model.mode = "CPUvCPU"; self.model.ai_color = "both"; self.view.state = "board"; self.trigger_ai()
            elif btns[3].collidepoint(pos): self.view.state = "main_menu"
        elif state == "color_menu":
            if btns[0].collidepoint(pos): self.start_game("white")
            elif btns[1].collidepoint(pos): self.start_game("black")
            elif btns[2].collidepoint(pos): self.view.state = "mode_menu"
        elif state == "board" and not self.is_ai_turn() and not self.model.winner:
            self.handle_board_click(pos)

    def start_game(self, color):
        self.model.color = "white"
        if self.model.mode == "1vCPU":
            self.model.ai_color = "black" if color == "white" else "white"
        self.view.state = "board"
        if self.is_ai_turn(): self.trigger_ai()

    def is_ai_turn(self):
        if self.model.winner: return False
        if self.model.mode == "CPUvCPU": return True
        return self.model.mode == "1vCPU" and self.model.color == self.model.ai_color

    def handle_board_click(self, pos):
        ox, oy, ts = self.view.board_offset[0], self.view.board_offset[1], self.view.tile_size
        c, r = (pos[0]-ox)//ts, (pos[1]-oy)//ts
        if 0 <= r < 3 and 0 <= c < 3:
            cell = self.model.board.grid[r][c]
            if self.model.players[self.model.color] > 0:
                if cell['is_tile'] and not cell['pion']:
                    cell['pion'] = self.model.color; self.model.players[self.model.color] -= 1; self.finish_turn()
            elif cell['pion'] == self.model.color:
                self.model.dragging, self.model.drag_origin, self.model.drag_piece_color = True, (r,c), self.model.color
                cell['pion'] = None
            elif cell['is_tile'] and self.model.apply_slide(r, c): self.finish_turn()

    def handle_mouse_up(self, pos):
        ox, oy, ts = self.view.board_offset[0], self.view.board_offset[1], self.view.tile_size
        c, r = (pos[0]-ox)//ts, (pos[1]-oy)//ts
        orig_r, orig_c = self.model.drag_origin
        if 0 <= r < 3 and 0 <= c < 3 and self.model.board.grid[r][c]['is_tile'] and not self.model.board.grid[r][c]['pion']:
            self.model.board.grid[r][c]['pion'] = self.model.color
            self.model.dragging = False; self.finish_turn()
        else:
            self.model.board.grid[orig_r][orig_c]['pion'] = self.model.color; self.model.dragging = False

    def finish_turn(self):
        if not self.model.check_win():
            self.model.switch_player()
            if self.is_ai_turn(): self.trigger_ai()

    def trigger_ai(self):
        self.view.draw()
        time.sleep(0.6)
        move = self.ai.find_best_move()
        if move:
            if move['type'] == 'PLACE':
                self.model.board.grid[move['row']][move['col']]['pion'] = self.model.color
                self.model.players[self.model.color] -= 1
            elif move['type'] == 'SLIDE': self.model.apply_slide(move['row'], move['col'])
            elif move['type'] == 'FLY':
                fr, fc = move['from']; tr, tc = move['to']
                self.model.board.grid[fr][fc]['pion'] = None; self.model.board.grid[tr][tc]['pion'] = self.model.color
            self.finish_turn()