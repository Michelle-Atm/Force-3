import copy
import random

class Force3AI:
    def __init__(self, model):
        self.model = model
        # Profondeur de recherche (Depth) :
        # 3 = Rapide et assez intelligent (Prévoit 3 demi-coups)
        # 4 = Très fort, mais peut ajouter un petit délai de réflexion
        self.MAX_DEPTH = 3

    def find_best_move(self):
        """
        Lance l'IA : Cherche le meilleur coup possible en utilisant Minimax.
        """
        ai_color = self.model.color

        # Récupération des coups valides via le modèle
        # (Nécessite que model.get_valid_moves() existe dans model.py)
        possible_moves = self.model.get_valid_moves()

        if not possible_moves:
            return None

        # 1. OPTIMISATION : Gagner tout de suite si possible
        # On vérifie si un coup mène à la victoire immédiate pour éviter de calculer inutilement
        for move in possible_moves:
            sim = self.simulate_move(move, self.model)
            if sim.check_win() and sim.winner == ai_color:
                return move

        # 2. ALGORITHME MINIMAX (Racine)
        best_score = -float('inf')
        best_move = None

        # Initialisation Alpha (Mon meilleur score) et Bêta (Pire score ennemi)
        alpha = -float('inf')
        beta = float('inf')

        # Mélanger les coups pour ne pas être trop prévisible à score égal
        random.shuffle(possible_moves)

        for move in possible_moves:
            # On simule le coup
            sim_model = self.simulate_move(move, self.model)

            # On appelle Minimax pour évaluer ce coup
            # false = C'est au tour de l'adversaire de minimiser notre score
            score = self.minimax(sim_model, self.MAX_DEPTH - 1, alpha, beta, False, ai_color)

            # Si ce coup est meilleur que ce qu'on avait, on le garde
            if score > best_score:
                best_score = score
                best_move = move

            # Mise à jour de Alpha
            alpha = max(alpha, best_score)

            # Pas de coupure Bêta ici car on est à la racine

        return best_move

    def minimax(self, model, depth, alpha, beta, maximizing_player, ai_color):
        """
        Fonction récursive Minimax avec Élagage Alpha-Bêta.
        """
        # --- CONDITIONS D'ARRÊT ---

        # 1. Victoire ou Défaite
        if model.check_win():
            if model.winner == ai_color:
                return 1000 + depth  # Victoire (on préfère gagner vite)
            else:
                return -1000 - depth # Défaite (on préfère perdre tard)

        # 2. Profondeur max atteinte
        if depth == 0:
            return self.evaluate_board(model, ai_color)

        moves = model.get_valid_moves()
        if not moves:
            return 0 # Match nul ou blocage

        # --- RÉCURSION ---

        if maximizing_player:
            # Tour de l'IA (veut maximiser le score)
            max_eval = -float('inf')
            for move in moves:
                sim_model = self.simulate_move(move, model)
                eval_score = self.minimax(sim_model, depth - 1, alpha, beta, False, ai_color)
                max_eval = max(max_eval, eval_score)

                # Élagage
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break # Coupure Bêta
            return max_eval

        else:
            # Tour de l'Adversaire (veut minimiser le score de l'IA)
            min_eval = float('inf')
            for move in moves:
                sim_model = self.simulate_move(move, model)
                eval_score = self.minimax(sim_model, depth - 1, alpha, beta, True, ai_color)
                min_eval = min(min_eval, eval_score)

                # Élagage
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break # Coupure Alpha
            return min_eval

    def evaluate_board(self, model, ai_color):
        """
        Donne une note au plateau (Heuristique).
        Plus le score est haut, mieux c'est pour l'IA.
        """
        score = 0
        opp_color = "black" if ai_color == "white" else "white"
        grid = model.board.grid

        # Matrice de poids positionnels
        # Le centre (1,1) et les cases adjacentes (croix) sont stratégiques pour les glissements
        # Coins = 1, Milieux = 2, Centre = 3
        weights = [
            [1, 2, 1],
            [2, 3, 2],
            [1, 2, 1]
        ]

        for r in range(3):
            for c in range(3):
                pion = grid[r][c]['pion']
                if pion == ai_color:
                    score += weights[r][c]
                elif pion == opp_color:
                    score -= weights[r][c]

        return score

    def simulate_move(self, move, base_model):
        """
        Crée une copie du jeu et joue un coup dessus (sans impact visuel).
        """
        sim = copy.deepcopy(base_model)

        if move['type'] == 'PLACE':
            sim.board.grid[move['row']][move['col']]['pion'] = sim.color
            sim.players[sim.color] -= 1

        elif move['type'] == 'SLIDE':
            # On suppose que la méthode existe dans le model, sinon l'IA plantera
            sim.apply_slide(move['row'], move['col'])

        elif move['type'] == 'FLY':
            fr, fc = move['from']
            tr, tc = move['to']
            sim.board.grid[fr][fc]['pion'] = None
            sim.board.grid[tr][tc]['pion'] = sim.color

        # Après le coup, on vérifie la victoire et on change de joueur dans la simulation
        if not sim.check_win():
            sim.switch_player()

        return sim
