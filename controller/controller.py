import pygame


class GameController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_mouse_click(event.pos)

    def handle_mouse_click(self, pos):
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
                self.model.current_color = "white"
            elif buttons[1].collidepoint(pos):
                self.model.current_color = "black"
            self.view.state = "board"
            pygame.time.delay(200)

        # When playing the game
        elif state == "board":
            self.handle_board_click(pos)

    def handle_board_click(self, pos):
        # TODO : Board interactions
        pass
