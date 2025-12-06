class Board:
    def __init__(self):
        # La grille 3x3.
        # Chaque case est un dictionnaire pour savoir :
        # 1. Si c'est une tuile (carré de couleur claire) ou le trou.
        # 2. S'il y a un pion dessus (blanc/noir) ou rien.
        self.grid = []
        self.reset()

    def reset(self):
        # Initialisation : On met des tuiles partout sans pions
        self.grid = [[{'is_tile': True, 'pion': None} for _ in range(3)] for _ in range(3)]

        # Règle du jeu : "Les 8 pions carrés sont disposés sur le plateau autour de la case centrale"
        # Donc la case centrale (1, 1) est le trou (pas de tuile).
        self.grid[1][1]['is_tile'] = False
        self.grid[1][1]['pion'] = None

    def get_hole_pos(self):
        """
        Fonction utilitaire pour retrouver où est le trou.
        Nécessaire pour calculer les glissements.
        :return: (row, col)
        """
        for r in range(3):
            for c in range(3):
                if not self.grid[r][c]['is_tile']:
                    return r, c
        return None
