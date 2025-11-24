import pygame


class GameController:
    """
    :param model: GameModel
    :param view: GameView
    """
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def handle_event(self, event):
        """
        Handles mouse events
        :param event: pygame.event.Event
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_mouse_click(event.pos)

        elif event.type == pygame.MOUSEMOTION and self.model.dragging:
            self.handle_drag_motion(event.pos)

        elif event.type == pygame.MOUSEBUTTONUP and self.model.dragging:
            self.handle_mouse_up(event.pos)

    def handle_mouse_click(self, pos):
        """
        Handles mouse click events on the menu
        :param pos: Mouse position (x, y)
        """
        state = self.view.state
        buttons = self.view.buttons

        if not buttons:
            return

        # Main menu
        if state == "main_menu":
            if buttons[0].collidepoint(pos):  # Play
                self.view.state = "mode_menu"
                pygame.time.delay(200)
            elif buttons[1].collidepoint(pos):  # Quit
                pygame.quit()
                exit()

        # Mode selection
        elif state == "mode_menu":
            if buttons[0].collidepoint(pos):
                self.model.mode = "1vCPU"
                self.view.state = "color_menu"
            elif buttons[1].collidepoint(pos):
                self.model.mode = "1v2"
                self.view.state = "color_menu"
            elif buttons[2].collidepoint(pos):
                self.model.mode = "CPUvCPU"
                self.view.state = "board"
            pygame.time.delay(200)

        # Color selection
        elif state == "color_menu":
            if buttons[0].collidepoint(pos):
                self.model.color = "white"
            elif buttons[1].collidepoint(pos):
                self.model.color = "black"
            self.view.state = "board"
            pygame.time.delay(250)

        # When playing the game
        elif state == "board":
            self.handle_board_click(pos)

    def handle_board_click(self, pos):
        """
        Handles mouse click events on the board
        :param pos: mouse position (x, y)
        """
        ox, oy = self.view.board_offset
        tile_size = self.view.tile_size

        mx, my = pos

        # Convert pixel to board coordinate (row, col)
        col = (mx - ox) // tile_size
        row = (my - oy) // tile_size

        # Check if click is outside board
        if row < 0 or col < 0:
            return

        board = self.model.board.grid

        rows = len(board)
        cols = len(board[0])

        if row >= rows or col >= cols:
            return

        self.on_cell_clicked(row, col)

    def on_cell_clicked(self, row: int, col: int):
        """
        :param row: cell's x coordinate
        :param col: cell's y coordinate
        """
        cell = self.model.board.grid[row][col]  # "white" / "black" / None
        current_color = self.model.color

        # Placing a new piece
        if cell is None:
            if len(self.model.players.get(current_color)) > 0:
                self.model.board.grid[row][col] = current_color  # Change grid piece
                self.model.players[current_color].pop()  # Remove playable pieces
                self.model.color = "black" if current_color == "white" else "white"  # Change player's turn
                return

        # Selecting a piece to drag
        if cell == current_color:
            self.start_drag(row, col)

    def start_drag(self, row: int, col: int):
        """
        :param row: cell's x coordinate
        :param col: cell's y coordinate
        """
        board = self.model.board.grid

        self.model.dragging = True
        self.model.drag_piece_color = self.model.color
        self.model.drag_origin = (row, col)

        # Remove the piece temporarily from the board
        board[row][col] = None

    def handle_drag_motion(self, pos):
        """
        Handles mouse pixel position on the board
        :param pos: mouse position (x, y)
        """
        self.model.drag_pixel_pos = pos

    def handle_mouse_up(self, pos):
        """
        Handles mouse up events on the board
        :param pos: mouse position (x, y)
        """
        # Convert pixel to grid
        ox, oy = self.view.board_offset
        tile = self.view.tile_size
        mx, my = pos

        col = (mx - ox) // tile
        row = (my - oy) // tile

        board = self.model.board.grid
        rows, cols = len(board), len(board[0])

        # If outside board, revert to original
        if not (0 <= row < rows and 0 <= col < cols):
            self.cancel_drag()
            return

        # SUCCESSFUL DROP
        board[row][col] = self.model.color

        # Switch turn
        self.model.color = "black" if self.model.color == "white" else "white"

        # Reset drag state
        self.reset_drag_state()

    def cancel_drag(self):
        """
        Put piece back where it came from
        """
        row, col = self.model.drag_origin
        self.model.board.grid[row][col] = self.model.color
        self.reset_drag_state()

    def reset_drag_state(self):
        """
        Reinitialize state of the board
        """
        self.model.dragging = False
        self.model.drag_origin = None
        self.model.drag_pixel_pos = None


    def ai_agent(self):
        # TODO : Implement AI
        pass

    # TODO: Implement winning logic
