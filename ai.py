from board import Board
from config import BOARD_SIZE

class AI:
    def __init__(self, player=Board.WHITE):
        self.player = player
        self.opponent = Board.BLACK if player == Board.WHITE else Board.WHITE

    def get_best_move(self, board):
        valid_moves = board.get_adjacent_moves()
        
        if not valid_moves:
            valid_moves = board.get_valid_moves()
            if not valid_moves:
                return None

        best_move = None
        best_score = -float('inf')

        for move in valid_moves:
            row, col = move
            score = self.evaluate_position(board, row, col)
            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def evaluate_position(self, board, row, col):
        attack_score = self._evaluate_direction(board, row, col, self.player)
        defense_score = self._evaluate_direction(board, row, col, self.opponent)
        
        total_score = attack_score * 1.0 + defense_score * 0.9
        
        center_bonus = self._center_bonus(row, col)
        total_score += center_bonus
        
        return total_score

    def _evaluate_direction(self, board, row, col, player):
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        total_score = 0

        for dr, dc in directions:
            count = 1
            blocked = 0
            space = 0

            r, c = row + dr, col + dc
            while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                if board.board[r][c] == player:
                    count += 1
                    r += dr
                    c += dc
                elif board.board[r][c] == Board.EMPTY:
                    space += 1
                    break
                else:
                    blocked += 1
                    break

            r, c = row - dr, col - dc
            while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                if board.board[r][c] == player:
                    count += 1
                    r -= dr
                    c -= dc
                elif board.board[r][c] == Board.EMPTY:
                    space += 1
                    break
                else:
                    blocked += 1
                    break

            score = self._get_pattern_score(count, blocked, space)
            total_score += score

        return total_score

    def _get_pattern_score(self, count, blocked, space):
        if count >= 5:
            return 100000
        elif count == 4:
            if blocked == 0:
                return 10000
            elif blocked == 1:
                return 1000
            else:
                return 10
        elif count == 3:
            if blocked == 0:
                return 1000
            elif blocked == 1:
                return 100
            else:
                return 5
        elif count == 2:
            if blocked == 0:
                return 100
            elif blocked == 1:
                return 10
            else:
                return 1
        elif count == 1:
            if blocked == 0:
                return 10
            else:
                return 1
        else:
            return 0

    def _center_bonus(self, row, col):
        center = BOARD_SIZE // 2
        distance = abs(row - center) + abs(col - center)
        return max(0, 20 - distance * 2)
