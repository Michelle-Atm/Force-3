from .board import Board
import copy

class GameModel:
    def __init__(self):
        self.board = Board()
        self.players = {
            "black": 3,  # Nombre de pions en main
            "white": 3,
        }
        self.color = "white"  # Blanc commence
        self.mode = None
        self.winner = None

        self.ai_color = None # "white", "black" ou "both" (pour CPUvCPU)
        # Gestion du Drag & Drop
        self.dragging = False
        self.drag_origin = None
        self.drag_pixel_pos = None
        self.drag_piece_color = None

        # Gestion Anti-Jeu (Ko)
        # Format: {'type': 'SLIDE', 'dir': (dr, dc), 'count': 1 ou 2}
        self.last_move = None

    def reset(self, keep_mode=True):
        """Reinitialise le modèle pour une nouvelle partie.
        Si keep_mode est True, on conserve self.mode et self.ai_color afin de
        relancer la même configuration (1vCPU / 1v2 / CPUvCPU)."""
        self.board.reset()
        self.players = {"black": 3, "white": 3}
        # self.color = "white"
        self.winner = None
        self.dragging = False
        self.drag_origin = None
        self.drag_pixel_pos = None
        self.drag_piece_color = None
        self.last_move = None
        # On conserve self.mode et self.ai_color si keep_mode reste True
        if not keep_mode:
            self.mode = None
            self.ai_color = None

    def switch_player(self):
        self.color = "black" if self.color == "white" else "white"

    def check_win(self):
        """Vérifie si le joueur courant a gagné"""
        lines = []
        # Lignes et Colonnes
        for i in range(3):
            lines.append([(i, 0), (i, 1), (i, 2)])
            lines.append([(0, i), (1, i), (2, i)])
        # Diagonales
        lines.append([(0, 0), (1, 1), (2, 2)])
        lines.append([(0, 2), (1, 1), (2, 0)])

        for line in lines:
            # CORRECTION ICI : on utilise 'pion' et pas 'pawn'
            pawns = [self.board.grid[r][c]['pion'] for r, c in line]
            
            if all(p == "white" for p in pawns):
                self.winner = "white"
                return True
            if all(p == "black" for p in pawns):
                self.winner = "black"
                return True
        return False

    # --- LOGIQUE DE GLISSEMENT (SLIDE) ---
    
    def get_slide_move(self, r, c):
        """Vérifie si la tuile (r,c) peut glisser et retourne les détails du mouvement"""
        # On ne clique pas sur le trou, mais sur une tuile
        if not self.board.grid[r][c]['is_tile']: 
            return None 
        
        h_r, h_c = self.board.get_hole_pos()
        dr, dc = r - h_r, c - h_c # Direction depuis le trou vers la tuile

        # Vérifier alignement (l'un des deltas doit être 0)
        if dr != 0 and dc != 0: 
            return None 
        
        dist = abs(dr) + abs(dc)
        
        # Mouvement simple (voisin direct)
        if dist == 1:
            return {'count': 1, 'dir': (dr, dc), 'tiles': [(r,c)]}
        
        # Mouvement double (trou au bord + poussée de 2 tuiles)
        if dist == 2:
            mid_r, mid_c = h_r + dr//2, h_c + dc//2
            # On vérifie qu'on pousse bien une tuile intermédiaire
            if self.board.grid[mid_r][mid_c]['is_tile']:
                return {'count': 2, 'dir': (dr//2, dc//2), 'tiles': [(mid_r, mid_c), (r,c)]}

        return None

    def apply_slide(self, r, c):
        """Applique le glissement si valide et non interdit par Ko"""
        move = self.get_slide_move(r, c)
        if not move: 
            return False

        # Vérification KO (Anti-répétition)
        if self.last_move and self.last_move['type'] == 'SLIDE':
            if self.last_move['count'] == 2 and move['count'] == 2:
                ld = self.last_move['dir']
                cd = move['dir']
                # Si direction exactement opposée sur un coup double
                if ld[0] == -cd[0] and ld[1] == -cd[1]:
                    print("Mouvement interdit (Règle du Ko)")
                    return False

        # Exécution du glissement
        h_r, h_c = self.board.get_hole_pos()
        
        # On déplace les tuiles en partant de celle la plus proche du trou
        tiles_to_move = move['tiles'] 
        curr_empty = (h_r, h_c)
        
        for t_r, t_c in tiles_to_move:
            # On échange les contenus complets (tuile + pion)
            temp = copy.deepcopy(self.board.grid[curr_empty[0]][curr_empty[1]])
            self.board.grid[curr_empty[0]][curr_empty[1]] = self.board.grid[t_r][t_c]
            self.board.grid[t_r][t_c] = temp
            
            curr_empty = (t_r, t_c) # Le trou s'est déplacé ici

        self.last_move = {'type': 'SLIDE', 'dir': move['dir'], 'count': move['count']}
        return True
    

    
    def get_valid_moves(self):
        """
        Retourne une liste de tous les coups possibles pour le joueur courant.
        Format d'un coup : {'type': 'PLACE'/'SLIDE'/'FLY', 'args': ...}
        """
        moves = []
        current = self.color
        
        # 1. PHASE DE PLACEMENT (Si on a des pions en main)
        if self.players[current] > 0:
            for r in range(3):
                for c in range(3):
                    cell = self.board.grid[r][c]
                    if cell['is_tile'] and cell['pion'] is None:
                        moves.append({'type': 'PLACE', 'row': r, 'col': c})
            return moves # Si on doit placer, on ne peut rien faire d'autre

        # 2. PHASE DE MOUVEMENT (Si plus de pions en main)
        
        # A. Possibilités de GLISSEMENT (Slide)
        # On teste toutes les tuiles pour voir si elles peuvent glisser
        for r in range(3):
            for c in range(3):
                if self.board.grid[r][c]['is_tile']:
                    # On utilise ta fonction existante pour vérifier
                    slide_data = self.get_slide_move(r, c)
                    if slide_data:
                        # On vérifie juste si ce n'est pas interdit par le Ko
                        # (On simplifie ici, l'IA vérifiera le Ko en jouant)
                        moves.append({'type': 'SLIDE', 'row': r, 'col': c})

        # B. Possibilités de VOL (Fly) - Déplacer un pion vers une case vide
        # On récupère les positions de mes pions et des cases vides
        my_pawns = []
        empty_tiles = []
        for r in range(3):
            for c in range(3):
                cell = self.board.grid[r][c]
                if cell['pion'] == current:
                    my_pawns.append((r, c))
                if cell['is_tile'] and cell['pion'] is None:
                    empty_tiles.append((r, c))
        
        for p_r, p_c in my_pawns:
            for e_r, e_c in empty_tiles:
                moves.append({'type': 'FLY', 'from': (p_r, p_c), 'to': (e_r, e_c)})
                
        return moves
