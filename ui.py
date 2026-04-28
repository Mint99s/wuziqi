import pygame
from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, BOARD_SIZE, CELL_SIZE, MARGIN,
    WOOD_COLOR, DARK_WOOD, BLACK, WHITE, GRAY, LIGHT_GRAY,
    FONT_NAME, FONT_SIZE, SMALL_FONT_SIZE, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_RADIUS,
    PLAYER_BLACK, PLAYER_WHITE
)
from board import Board

class GameUI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(FONT_NAME, FONT_SIZE)
        self.small_font = pygame.font.Font(FONT_NAME, SMALL_FONT_SIZE)

        self.board_x = MARGIN
        self.board_y = MARGIN
        self.board_width = (BOARD_SIZE - 1) * CELL_SIZE
        self.board_height = (BOARD_SIZE - 1) * CELL_SIZE

        self.button_area_x = self.board_x + self.board_width + 30
        self.button_area_y = self.board_y + 20

        self.buttons = self._create_buttons()

    def _create_buttons(self):
        buttons = []
        button_y = self.button_area_y

        buttons.append(Button(
            x=self.button_area_x,
            y=button_y,
            width=BUTTON_WIDTH,
            height=BUTTON_HEIGHT,
            text="Undo",
            font=self.small_font
        ))

        button_y += BUTTON_HEIGHT + 15
        buttons.append(Button(
            x=self.button_area_x,
            y=button_y,
            width=BUTTON_WIDTH,
            height=BUTTON_HEIGHT,
            text="Restart",
            font=self.small_font
        ))

        button_y += BUTTON_HEIGHT + 15
        buttons.append(Button(
            x=self.button_area_x,
            y=button_y,
            width=BUTTON_WIDTH,
            height=BUTTON_HEIGHT,
            text="Exit",
            font=self.small_font
        ))

        return buttons

    def draw_board(self):
        self.screen.fill(WOOD_COLOR)

        pygame.draw.rect(
            self.screen, DARK_WOOD,
            (self.board_x - 10, self.board_y - 10,
             self.board_width + 20, self.board_height + 20),
            3
        )

        for i in range(BOARD_SIZE):
            start_x = self.board_x
            start_y = self.board_y + i * CELL_SIZE
            end_x = self.board_x + self.board_width
            end_y = start_y
            pygame.draw.line(self.screen, BLACK, (start_x, start_y), (end_x, end_y), 1)

            start_x = self.board_x + i * CELL_SIZE
            start_y = self.board_y
            end_x = start_x
            end_y = self.board_y + self.board_height
            pygame.draw.line(self.screen, BLACK, (start_x, start_y), (end_x, end_y), 1)

        star_points = [
            (3, 3), (3, 7), (3, 11),
            (7, 3), (7, 7), (7, 11),
            (11, 3), (11, 7), (11, 11)
        ]
        for row, col in star_points:
            x = self.board_x + col * CELL_SIZE
            y = self.board_y + row * CELL_SIZE
            pygame.draw.circle(self.screen, BLACK, (x, y), 4)

    def draw_pieces(self, board, last_move=None):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = board.get_piece_at(row, col)
                if piece != Board.EMPTY:
                    x = self.board_x + col * CELL_SIZE
                    y = self.board_y + row * CELL_SIZE
                    color = PLAYER_BLACK if piece == Board.BLACK else PLAYER_WHITE

                    if piece == Board.WHITE:
                        pygame.draw.circle(self.screen, GRAY, (x + 1, y + 1), 14)

                    pygame.draw.circle(self.screen, color, (x, y), 14)

                    if piece == Board.BLACK:
                        pygame.draw.circle(self.screen, (50, 50, 50), (x - 3, y - 3), 4)
                    else:
                        pygame.draw.circle(self.screen, (200, 200, 200), (x - 3, y - 3), 4)

        if last_move:
            row, col, _ = last_move
            x = self.board_x + col * CELL_SIZE
            y = self.board_y + row * CELL_SIZE
            pygame.draw.rect(self.screen, (255, 0, 0), (x - 6, y - 6, 12, 12), 2)

    def draw_buttons(self):
        for button in self.buttons:
            button.draw(self.screen)

    def draw_info(self, current_player, black_time, white_time, game_over, winner):
        info_y = self.button_area_y + BUTTON_HEIGHT * 3 + 60

        turn_text = "Black's Turn" if current_player == Board.BLACK else "White's Turn"
        turn_surface = self.font.render(turn_text, True, BLACK)
        turn_rect = turn_surface.get_rect(centerx=self.button_area_x + BUTTON_WIDTH // 2, y=info_y)
        self.screen.blit(turn_surface, turn_rect)

        info_y += 40

        black_text = f"Black: {self._format_time(black_time)}"
        black_surface = self.small_font.render(black_text, True, BLACK)
        self.screen.blit(black_surface, (self.button_area_x, info_y))

        info_y += 30

        white_text = f"White: {self._format_time(white_time)}"
        white_surface = self.small_font.render(white_text, True, BLACK)
        self.screen.blit(white_surface, (self.button_area_x, info_y))

        if game_over:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            overlay.fill((200, 200, 200, 150))
            self.screen.blit(overlay, (0, 0))

            if winner:
                result_text = "Black Wins!" if winner == Board.BLACK else "White Wins!"
            else:
                result_text = "It's a Draw!"

            result_surface = self.font.render(result_text, True, (255, 0, 0))
            result_rect = result_surface.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
            )
            self.screen.blit(result_surface, result_rect)

            restart_hint = self.small_font.render("Click Restart to play again", True, BLACK)
            restart_rect = restart_hint.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40)
            )
            self.screen.blit(restart_hint, restart_rect)

    def _format_time(self, seconds):
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes:02d}:{secs:02d}"

    def get_grid_position(self, mouse_x, mouse_y):
        relative_x = mouse_x - self.board_x
        relative_y = mouse_y - self.board_y

        if relative_x < -CELL_SIZE // 2 or relative_x > self.board_width + CELL_SIZE // 2:
            return None
        if relative_y < -CELL_SIZE // 2 or relative_y > self.board_height + CELL_SIZE // 2:
            return None

        col = round(relative_x / CELL_SIZE)
        row = round(relative_y / CELL_SIZE)

        col = max(0, min(col, BOARD_SIZE - 1))
        row = max(0, min(row, BOARD_SIZE - 1))

        snap_x = self.board_x + col * CELL_SIZE
        snap_y = self.board_y + row * CELL_SIZE

        distance = ((mouse_x - snap_x) ** 2 + (mouse_y - snap_y) ** 2) ** 0.5
        if distance <= CELL_SIZE // 2:
            return (row, col)
        return None

    def handle_button_click(self, mouse_x, mouse_y):
        for button in self.buttons:
            if button.is_clicked(mouse_x, mouse_y):
                return button.text
        return None


class Button:
    def __init__(self, x, y, width, height, text, font,
                 bg_color=LIGHT_GRAY, hover_color=GRAY, text_color=BLACK):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.font = font
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.hovered = False

    def draw(self, screen):
        color = self.hover_color if self.hovered else self.bg_color

        pygame.draw.rect(
            screen, color,
            (self.x, self.y, self.width, self.height),
            border_radius=BUTTON_RADIUS
        )
        pygame.draw.rect(
            screen, BLACK,
            (self.x, self.y, self.width, self.height),
            2, border_radius=BUTTON_RADIUS
        )

        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(
            center=(self.x + self.width // 2, self.y + self.height // 2)
        )
        screen.blit(text_surface, text_rect)

    def is_clicked(self, mouse_x, mouse_y):
        return (self.x <= mouse_x <= self.x + self.width and
                self.y <= mouse_y <= self.y + self.height)

    def update_hover(self, mouse_x, mouse_y):
        self.hovered = self.is_clicked(mouse_x, mouse_y)
