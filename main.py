import pygame
import sys

from config import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, TIME_LIMIT, AI_DELAY
from board import Board
from ai import AI
from ui import GameUI

class Game:
    def __init__(self):
        pygame.init()
        
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Gomoku - Five in a Row")
        
        self.clock = pygame.time.Clock()
        self.board = Board()
        self.ai = AI(player=Board.WHITE)
        self.ui = GameUI(self.screen)
        
        self.black_time = TIME_LIMIT
        self.white_time = TIME_LIMIT
        self.last_time_update = pygame.time.get_ticks()
        
        self.ai_thinking = False
        self.ai_move_time = 0
        
        self.running = True
        self.game_state = "playing"

    def run(self):
        while self.running:
            current_time = pygame.time.get_ticks()
            
            self._handle_events()
            
            if not self.board.game_over and self.game_state == "playing":
                self._update_timer(current_time)
                self._handle_ai_turn(current_time)
            
            self._render()
            
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

    def _handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self._handle_click(mouse_pos)
            
            elif event.type == pygame.MOUSEMOTION:
                for button in self.ui.buttons:
                    button.update_hover(mouse_pos[0], mouse_pos[1])

    def _handle_click(self, mouse_pos):
        button_action = self.ui.handle_button_click(mouse_pos[0], mouse_pos[1])
        
        if button_action == "Undo":
            self._handle_undo()
        elif button_action == "Restart":
            self._handle_restart()
        elif button_action == "Exit":
            self.running = False
        else:
            self._handle_board_click(mouse_pos)

    def _handle_board_click(self, mouse_pos):
        if self.board.game_over or self.ai_thinking:
            return
        
        if self.board.current_player == Board.BLACK:
            grid_pos = self.ui.get_grid_position(mouse_pos[0], mouse_pos[1])
            if grid_pos:
                row, col = grid_pos
                if self.board.make_move(row, col):
                    print(f"Black moved to ({row}, {col})")
                    self.last_time_update = pygame.time.get_ticks()
                    
                    if not self.board.game_over:
                        self.ai_thinking = True
                        self.ai_move_time = pygame.time.get_ticks() + AI_DELAY

    def _handle_ai_turn(self, current_time):
        if self.ai_thinking and self.board.current_player == Board.WHITE:
            if current_time >= self.ai_move_time:
                best_move = self.ai.get_best_move(self.board)
                if best_move:
                    row, col = best_move
                    if self.board.make_move(row, col):
                        print(f"White (AI) moved to ({row}, {col})")
                        self.last_time_update = pygame.time.get_ticks()
                self.ai_thinking = False

    def _handle_undo(self):
        if self.board.get_move_count() < 2:
            return
        
        if self.board.get_move_count() >= 2:
            self.board.undo_moves(2)
            self.ai_thinking = False
            self.last_time_update = pygame.time.get_ticks()
            print("Undo: reverted last two moves")

    def _handle_restart(self):
        self.board.reset()
        self.black_time = TIME_LIMIT
        self.white_time = TIME_LIMIT
        self.last_time_update = pygame.time.get_ticks()
        self.ai_thinking = False
        self.game_state = "playing"
        print("Game restarted")

    def _update_timer(self, current_time):
        delta_time = (current_time - self.last_time_update) / 1000.0
        self.last_time_update = current_time
        
        if self.board.current_player == Board.BLACK:
            self.black_time -= delta_time
            if self.black_time <= 0:
                self.black_time = 0
                self.board.game_over = True
                self.board.winner = Board.WHITE
                print("Black time out! White wins!")
        else:
            self.white_time -= delta_time
            if self.white_time <= 0:
                self.white_time = 0
                self.board.game_over = True
                self.board.winner = Board.BLACK
                print("White time out! Black wins!")

    def _render(self):
        self.ui.draw_background()
        self.ui.draw_panel()
        self.ui.draw_board()
        self.ui.draw_pieces(self.board, self.board.get_last_move())
        self.ui.draw_buttons()
        self.ui.draw_info(
            self.board.current_player,
            self.black_time,
            self.white_time,
            self.board.game_over,
            self.board.winner
        )
        
        pygame.display.flip()


if __name__ == "__main__":
    game = Game()
    game.run()
