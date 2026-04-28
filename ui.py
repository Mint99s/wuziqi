import pygame
from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, BOARD_SIZE, CELL_SIZE, BOARD_PADDING,
    BG_TOP, BG_BOTTOM,
    BOARD_BG, BOARD_BORDER_OUTER, BOARD_BORDER_INNER, BOARD_LINE_COLOR, STAR_POINT_COLOR,
    PIECE_BLACK, PIECE_BLACK_HIGHLIGHT, PIECE_WHITE, PIECE_WHITE_SHADOW, LAST_MOVE_MARKER,
    PANEL_BG, PANEL_BORDER, PANEL_TEXT, PANEL_HIGHLIGHT, PANEL_WIDTH, PANEL_PADDING, PANEL_RADIUS,
    BUTTON_BG, BUTTON_HOVER, BUTTON_PRESS, BUTTON_BORDER, BUTTON_TEXT,
    BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_RADIUS, BUTTON_SHADOW_OFFSET,
    FONT_NAME, FONT_SIZE, SMALL_FONT_SIZE, TITLE_FONT_SIZE,
    PLAYER_BLACK, PLAYER_WHITE
)
from board import Board


def draw_gradient_background(screen, top_color, bottom_color):
    height = screen.get_height()
    for y in range(height):
        ratio = y / height
        color = (
            int(top_color[0] + (bottom_color[0] - top_color[0]) * ratio),
            int(top_color[1] + (bottom_color[1] - top_color[1]) * ratio),
            int(top_color[2] + (bottom_color[2] - top_color[2]) * ratio)
        )
        pygame.draw.line(screen, color, (0, y), (screen.get_width(), y))


def draw_rounded_rect(surface, color, rect, radius):
    x, y, w, h = rect
    r = min(radius, w // 2, h // 2)

    pygame.draw.rect(surface, color, (x + r, y, w - 2 * r, h))
    pygame.draw.rect(surface, color, (x, y + r, w, h - 2 * r))

    pygame.draw.circle(surface, color, (x + r, y + r), r)
    pygame.draw.circle(surface, color, (x + w - r, y + r), r)
    pygame.draw.circle(surface, color, (x + r, y + h - r), r)
    pygame.draw.circle(surface, color, (x + w - r, y + h - r), r)


class GameUI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(FONT_NAME, FONT_SIZE)
        self.small_font = pygame.font.Font(FONT_NAME, SMALL_FONT_SIZE)
        self.title_font = pygame.font.Font(FONT_NAME, TITLE_FONT_SIZE)

        self.board_grid_width = (BOARD_SIZE - 1) * CELL_SIZE
        self.board_grid_height = (BOARD_SIZE - 1) * CELL_SIZE

        self.board_total_width = self.board_grid_width + BOARD_PADDING * 2
        self.board_total_height = self.board_grid_height + BOARD_PADDING * 2

        self.panel_x = WINDOW_WIDTH - PANEL_WIDTH - 30
        self.panel_y = 30
        self.panel_height = WINDOW_HEIGHT - 60

        self.board_area_width = self.panel_x - 30
        self.board_x = 30 + (self.board_area_width - self.board_total_width) // 2
        self.board_y = (WINDOW_HEIGHT - self.board_total_height) // 2

        self.board_grid_x = self.board_x + BOARD_PADDING
        self.board_grid_y = self.board_y + BOARD_PADDING

        self.buttons = self._create_buttons()

    def _create_buttons(self):
        buttons = []

        button_x = self.panel_x + PANEL_PADDING
        
        info_section_height = 160
        button_start_y = self.panel_y + PANEL_PADDING + 100 + info_section_height

        buttons.append(Button(
            x=button_x,
            y=button_start_y,
            width=BUTTON_WIDTH,
            height=BUTTON_HEIGHT,
            text="Undo",
            font=self.small_font
        ))

        buttons.append(Button(
            x=button_x,
            y=button_start_y + BUTTON_HEIGHT + 20,
            width=BUTTON_WIDTH,
            height=BUTTON_HEIGHT,
            text="Restart",
            font=self.small_font
        ))

        buttons.append(Button(
            x=button_x,
            y=button_start_y + (BUTTON_HEIGHT + 20) * 2,
            width=BUTTON_WIDTH,
            height=BUTTON_HEIGHT,
            text="Exit",
            font=self.small_font
        ))

        return buttons

    def draw_background(self):
        draw_gradient_background(self.screen, BG_TOP, BG_BOTTOM)

    def draw_panel(self):
        draw_rounded_rect(
            self.screen, PANEL_BG,
            (self.panel_x, self.panel_y, PANEL_WIDTH, self.panel_height),
            PANEL_RADIUS
        )
        pygame.draw.rect(
            self.screen, PANEL_BORDER,
            (self.panel_x, self.panel_y, PANEL_WIDTH, self.panel_height),
            2, border_radius=PANEL_RADIUS
        )

        title_surface = self.title_font.render("Gomoku", True, PANEL_HIGHLIGHT)
        title_rect = title_surface.get_rect(
            centerx=self.panel_x + PANEL_WIDTH // 2,
            y=self.panel_y + PANEL_PADDING + 10
        )
        self.screen.blit(title_surface, title_rect)

        subtitle_surface = self.small_font.render("Five in a Row", True, PANEL_TEXT)
        subtitle_rect = subtitle_surface.get_rect(
            centerx=self.panel_x + PANEL_WIDTH // 2,
            y=self.panel_y + PANEL_PADDING + 50
        )
        self.screen.blit(subtitle_surface, subtitle_rect)

    def draw_board(self):
        board_rect = (self.board_x, self.board_y, self.board_total_width, self.board_total_height)
        draw_rounded_rect(self.screen, BOARD_BG, board_rect, 15)

        pygame.draw.rect(
            self.screen, BOARD_BORDER_OUTER,
            (self.board_x - 2, self.board_y - 2, self.board_total_width + 4, self.board_total_height + 4),
            4, border_radius=17
        )
        pygame.draw.rect(
            self.screen, BOARD_BORDER_INNER,
            (self.board_x + 6, self.board_y + 6, self.board_total_width - 12, self.board_total_height - 12),
            2, border_radius=10
        )

        for i in range(BOARD_SIZE):
            start_x = self.board_grid_x
            start_y = self.board_grid_y + i * CELL_SIZE
            end_x = self.board_grid_x + self.board_grid_width
            end_y = start_y
            pygame.draw.line(self.screen, BOARD_LINE_COLOR, (start_x, start_y), (end_x, end_y), 1)

            start_x = self.board_grid_x + i * CELL_SIZE
            start_y = self.board_grid_y
            end_x = start_x
            end_y = self.board_grid_y + self.board_grid_height
            pygame.draw.line(self.screen, BOARD_LINE_COLOR, (start_x, start_y), (end_x, end_y), 1)

        star_points = [
            (3, 3), (3, 7), (3, 11),
            (7, 3), (7, 7), (7, 11),
            (11, 3), (11, 7), (11, 11)
        ]
        for row, col in star_points:
            x = self.board_grid_x + col * CELL_SIZE
            y = self.board_grid_y + row * CELL_SIZE
            pygame.draw.circle(self.screen, STAR_POINT_COLOR, (x, y), 5)

    def draw_pieces(self, board, last_move=None):
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                piece = board.get_piece_at(row, col)
                if piece != Board.EMPTY:
                    x = self.board_grid_x + col * CELL_SIZE
                    y = self.board_grid_y + row * CELL_SIZE
                    self._draw_piece(x, y, piece)

        if last_move:
            row, col, _ = last_move
            x = self.board_grid_x + col * CELL_SIZE
            y = self.board_grid_y + row * CELL_SIZE
            pygame.draw.rect(self.screen, LAST_MOVE_MARKER, (x - 7, y - 7, 14, 14), 3, border_radius=2)

    def _draw_piece(self, x, y, piece_type):
        radius = 13

        if piece_type == Board.WHITE:
            pygame.draw.circle(self.screen, PIECE_WHITE_SHADOW, (x + 1, y + 1), radius)

            pygame.draw.circle(self.screen, PIECE_WHITE, (x, y), radius)

            pygame.draw.circle(self.screen, (255, 255, 255), (x - 4, y - 4), 4)
            pygame.draw.circle(self.screen, (250, 250, 250), (x - 2, y - 5), 2)
        else:
            pygame.draw.circle(self.screen, (5, 5, 5), (x + 2, y + 2), radius)

            pygame.draw.circle(self.screen, PIECE_BLACK, (x, y), radius)

            pygame.draw.circle(self.screen, PIECE_BLACK_HIGHLIGHT, (x - 4, y - 4), 4)
            pygame.draw.circle(self.screen, (80, 80, 90), (x - 2, y - 5), 2)

    def draw_buttons(self):
        for button in self.buttons:
            button.draw(self.screen)

    def draw_info(self, current_player, black_time, white_time, game_over, winner):
        info_start_y = self.panel_y + PANEL_PADDING + 100
        info_x = self.panel_x + PANEL_PADDING

        turn_label = self.small_font.render("Current Turn:", True, PANEL_TEXT)
        self.screen.blit(turn_label, (info_x, info_start_y))

        if current_player == Board.BLACK:
            turn_text = "Black (You)"
            turn_color = PIECE_BLACK
        else:
            turn_text = "White (AI)"
            turn_color = PANEL_HIGHLIGHT

        turn_surface = self.font.render(turn_text, True, turn_color)
        turn_rect = turn_surface.get_rect(x=info_x, y=info_start_y + 25)
        self.screen.blit(turn_surface, turn_rect)

        indicator_x = turn_rect.right + 10
        indicator_y = turn_rect.centery
        if current_player == Board.BLACK:
            pygame.draw.circle(self.screen, PIECE_BLACK, (indicator_x, indicator_y), 8)
            pygame.draw.circle(self.screen, PIECE_BLACK_HIGHLIGHT, (indicator_x - 2, indicator_y - 2), 2)
        else:
            pygame.draw.circle(self.screen, PIECE_WHITE, (indicator_x, indicator_y), 8)
            pygame.draw.circle(self.screen, (255, 255, 255), (indicator_x - 2, indicator_y - 2), 2)

        timer_start_y = info_start_y + 70

        black_label = self.small_font.render("Black:", True, PANEL_TEXT)
        self.screen.blit(black_label, (info_x, timer_start_y))

        black_time_str = self._format_time(black_time)
        black_time_color = PANEL_HIGHLIGHT if current_player == Board.BLACK else PANEL_TEXT
        black_time_surface = self.font.render(black_time_str, True, black_time_color)
        self.screen.blit(black_time_surface, (info_x + 60, timer_start_y - 2))

        white_label = self.small_font.render("White:", True, PANEL_TEXT)
        self.screen.blit(white_label, (info_x, timer_start_y + 40))

        white_time_str = self._format_time(white_time)
        white_time_color = PANEL_HIGHLIGHT if current_player == Board.WHITE else PANEL_TEXT
        white_time_surface = self.font.render(white_time_str, True, white_time_color)
        self.screen.blit(white_time_surface, (info_x + 60, timer_start_y + 38))

        if game_over:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 120))
            self.screen.blit(overlay, (0, 0))

            popup_width = 400
            popup_height = 180
            popup_x = (WINDOW_WIDTH - popup_width) // 2
            popup_y = (WINDOW_HEIGHT - popup_height) // 2

            draw_rounded_rect(self.screen, (40, 50, 70), (popup_x, popup_y, popup_width, popup_height), 15)
            pygame.draw.rect(
                self.screen, PANEL_HIGHLIGHT,
                (popup_x, popup_y, popup_width, popup_height),
                3, border_radius=15
            )

            if winner:
                result_text = "Black Wins!" if winner == Board.BLACK else "White Wins!"
            else:
                result_text = "It's a Draw!"

            result_surface = self.title_font.render(result_text, True, PANEL_HIGHLIGHT)
            result_rect = result_surface.get_rect(
                centerx=popup_x + popup_width // 2,
                y=popup_y + 40
            )
            self.screen.blit(result_surface, result_rect)

            restart_hint = self.small_font.render("Click Restart to play again", True, PANEL_TEXT)
            restart_rect = restart_hint.get_rect(
                centerx=popup_x + popup_width // 2,
                y=popup_y + 100
            )
            self.screen.blit(restart_hint, restart_rect)

    def _format_time(self, seconds):
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes:02d}:{secs:02d}"

    def get_grid_position(self, mouse_x, mouse_y):
        relative_x = mouse_x - self.board_grid_x
        relative_y = mouse_y - self.board_grid_y

        if relative_x < -CELL_SIZE // 2 or relative_x > self.board_grid_width + CELL_SIZE // 2:
            return None
        if relative_y < -CELL_SIZE // 2 or relative_y > self.board_grid_height + CELL_SIZE // 2:
            return None

        col = round(relative_x / CELL_SIZE)
        row = round(relative_y / CELL_SIZE)

        col = max(0, min(col, BOARD_SIZE - 1))
        row = max(0, min(row, BOARD_SIZE - 1))

        snap_x = self.board_grid_x + col * CELL_SIZE
        snap_y = self.board_grid_y + row * CELL_SIZE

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
    def __init__(self, x, y, width, height, text, font):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.font = font
        self.hovered = False
        self.pressed = False

    def draw(self, screen):
        shadow_offset = BUTTON_SHADOW_OFFSET

        shadow_color = (
            int(BUTTON_BG[0] * 0.7),
            int(BUTTON_BG[1] * 0.7),
            int(BUTTON_BG[2] * 0.7)
        )

        if self.hovered:
            bg_color = BUTTON_HOVER
        else:
            bg_color = BUTTON_BG

        draw_rounded_rect(
            screen, shadow_color,
            (self.x + shadow_offset, self.y + shadow_offset, self.width, self.height),
            BUTTON_RADIUS
        )

        draw_rounded_rect(
            screen, bg_color,
            (self.x, self.y, self.width, self.height),
            BUTTON_RADIUS
        )

        pygame.draw.rect(
            screen, BUTTON_BORDER,
            (self.x, self.y, self.width, self.height),
            2, border_radius=BUTTON_RADIUS
        )

        highlight_color = (
            min(255, bg_color[0] + 40),
            min(255, bg_color[1] + 40),
            min(255, bg_color[2] + 40)
        )
        pygame.draw.rect(
            screen, highlight_color,
            (self.x + 2, self.y + 2, self.width - 4, self.height // 3),
            border_top_left_radius=BUTTON_RADIUS - 2,
            border_top_right_radius=BUTTON_RADIUS - 2
        )

        text_surface = self.font.render(self.text, True, BUTTON_TEXT)
        text_rect = text_surface.get_rect(
            center=(self.x + self.width // 2, self.y + self.height // 2)
        )
        screen.blit(text_surface, text_rect)

    def is_clicked(self, mouse_x, mouse_y):
        return (self.x <= mouse_x <= self.x + self.width and
                self.y <= mouse_y <= self.y + self.height)

    def update_hover(self, mouse_x, mouse_y):
        self.hovered = self.is_clicked(mouse_x, mouse_y)
