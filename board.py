from config import BOARD_SIZE, WIN_COUNT

class Board:
    EMPTY = 0
    BLACK = 1
    WHITE = 2

    def __init__(self):
        self.board = [[self.EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.history = []  # Store move history for undo
        self.current_player = self.BLACK
        self.winner = None
        self.game_over = False

    def reset(self):
        self.board = [[self.EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.history = []
        self.current_player = self.BLACK
        self.winner = None
        self.game_over = False

    def is_valid_move(self, row, col):
        if row < 0 or row >= BOARD_SIZE or col < 0 or col >= BOARD_SIZE:
            return False
        return self.board[row][col] == self.EMPTY

    def make_move(self, row, col):
        if not self.is_valid_move(row, col) or self.game_over:
            return False

        self.board[row][col] = self.current_player
        self.history.append((row, col, self.current_player))

        if self.check_win(row, col):
            self.winner = self.current_player
            self.game_over = True
        elif self.is_full():
            self.game_over = True
            self.winner = None  # Draw
        else:
            self.current_player = self.WHITE if self.current_player == self.BLACK else self.BLACK

        return True

    def undo_move(self):
        if not self.history:
            return False

        row, col, player = self.history.pop()
        self.board[row][col] = self.EMPTY
        self.current_player = player
        self.winner = None
        self.game_over = False
        return True

    def undo_moves(self, count):
        for _ in range(count):
            if not self.undo_move():
                return False
        return True

    def check_win(self, row, col):
        directions = [
            (0, 1),   # Horizontal
            (1, 0),   # Vertical
            (1, 1),   # Diagonal down-right
            (1, -1)   # Diagonal down-left
        ]

        player = self.board[row][col]
        if player == self.EMPTY:
            return False

        for dr, dc in directions:
            count = 1  # Current piece

            # Check in one direction
            r, c = row + dr, col + dc
            while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and self.board[r][c] == player:
                count += 1
                r += dr
                c += dc

            # Check in the opposite direction
            r, c = row - dr, col - dc
            while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and self.board[r][c] == player:
                count += 1
                r -= dr
                c -= dc

            if count >= WIN_COUNT:
                return True

        return False

    def is_full(self):
        for row in self.board:
            if self.EMPTY in row:
                return False
        return True

    def get_valid_moves(self):
        moves = []
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if self.board[row][col] == self.EMPTY:
                    moves.append((row, col))
        return moves

    def get_adjacent_moves(self):
        adjacent = set()
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if self.board[row][col] != self.EMPTY:
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            if dr == 0 and dc == 0:
                                continue
                            r, c = row + dr, col + dc
                            if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and self.board[r][c] == self.EMPTY:
                                adjacent.add((r, c))
        return list(adjacent)

    def copy(self):
        new_board = Board()
        new_board.board = [row[:] for row in self.board]
        new_board.history = self.history[:]
        new_board.current_player = self.current_player
        new_board.winner = self.winner
        new_board.game_over = self.game_over
        return new_board

    def get_last_move(self):
        if not self.history:
            return None
        return self.history[-1]

    def get_move_count(self):
        return len(self.history)

    def get_piece_at(self, row, col):
        if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
            return self.board[row][col]
        return None

    def print_board(self):
        print("   " + "  ".join([str(i) for i in range(BOARD_SIZE)]))
        for i in range(BOARD_SIZE):
            row = []
            for j in range(BOARD_SIZE):
                if self.board[i][j] == self.EMPTY:
                    row.append(".")
                elif self.board[i][j] == self.BLACK:
                    row.append("B")
                else:
                    row.append("W")
            print(f"{i:2}: " + "  ".join(row))
