import random 
import sys
from abc import ABC, abstractmethod

class Board:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]

    def display(self):
        print("\n 0 1 2")
        print(" -----")
        for i, row in enumerate(self.board):
            print(f"{i}| {'|'.join(row)}|")
        print(" -----\ n")

    def is_valid_move(self, row, col):
        if not (0 <= row < 3 and 0 <= col <3):
            return False
        return self.board[row][col] == ' '
    
    def make_move(self, row, col, player):
        if self.is_valid_move(row, col):
            self.board[row][col] = player
            return True
        return False
    
    def check_winner(self):
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] and self.board[i][0] != ' ':
                return self.board[i][0]
            
            if self.board[0][i] == self.board[1][i] == self.board[2][i] and self.board[0][i] != ' ':
                return self.board[0][i]
            
        if self.board[0][0] == self.board[1][1] == self.board[2][0] and self.board[0][2] != ' ':
            return self.board[0][2]
        
        return None
    
    def is_full(self):
        return all(self.board[r][c] != ' ' for r in range(3) for c in range(3))
    
    def get_empty_cells(self):
        return[(r, c) for r in range (3) for c in range(3) if self.board[r][c] == ' ']
    
class MoveStrategy(ABC):
    @abstractmethod
    def get_move(self, board, player_marker):
        pass

class RandomMoveStrategy(MoveStrategy):
    def get_move(self, board, player_marker):
        empty_cells = board.get_empty_cells()
        return random.choice(empty_cells)

class DefensiveMoveStrategy(MoveStrategy):
    def get_move(self, board, player_marker):
        opponent_marker = '0' if player_marker == 'X' else 'X'
        empty_cells = board.get_empty_cells()

        def find_winning_move(marker):
            for r, c in empty_cells: 
                board.board[r][c] = marker
                if board.check_winner() == marker:
                    board.board[r][c] = ' '
                    return (r, c)
                board.board[r][c] = ' '
            return None
        
        winning_move = find_winning_move(player_marker)
        if winning_move:
            print("AI found a winning move!")
            return winning_move
        
        blocking_move = find_winning_move(opponent_marker)
        if blocking_move:
            print("AI is blocking the opponent!")
            return blocking_move
        
        if (1, 1) in empty_cells:
            return (1, 1)
        
        return random.choice(empty_cells)
    
class TicTacToeGame:
    def __init__(self):
        self.board = Board()
        self.current_player = "X"
        self.ai_strategy = None
        self.is_two_player = False

    def setup_game(self):
        print("Welcome to Tic-Tac-Toe!")
        while True:
            mode = input("Select mode (1 for 1-player vs AI, 2 for 2-player): ").strip()
            if mode == '2':
                self.is_two_player = True
                print("Starting 2-player mode.")
                break
            elif mode == '1':
                self.is_two_player = False
                while True:
                    difficulty = input("Select AI difficulty (E for Easy, D for Defensive): ").strip().upper()
                    if difficulty == 'E':
                        self.ai_strategy = RandomMoveStrategy()
                        print("Starting 1-player mode (Easy AI).")
                        break
                    elif difficulty == 'D':
                        self.ai_strategy = DefensiveMoveStrategy()
                        print("Starting 1-player mode (Defensive AI).")
                        break
                    else:
                        print("Invalid choice. Please enter E or D.")
                break
            else:
                print("Invalid mode. Please enter 1 or 2.")

    def handle_player_turn(self):
        while True:
            try:
                move = input(f"Player {self.current_player}, enter your move (row, col): ").strip().split(',')
                if len(move) != 2:
                    raise ValueError
                row = int(move[0].strip())
                col = int(move[1].strip())

                if self.board.make_move(row, col, self.current_player):
                    break
                else:
                    print("Invalid move. Cell is taken or coordinates are out of bounds. Try again.")
            except ValueError:
                print("Invalid input format. Please enter move as 'row, col' (e.g., 1, 2).")
            except IndexError:
                print("Coordinates out of range.")
    
    def handle_ai_turn(self):
        """Handles the AI's move calculation using the selected strategy."""
        print(f"\nAI ({self.current_player}) is thinking...")
        r, c = self.ai_strategy.get_move(self.board, self.current_player)
       
        self.board.make_move(r, c, self.current_player)
        print(f"AI plays at ({r}, {c}).")

    def switch_player(self):
        """Switches the turn to the next player."""
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def play(self):
        """Main game loop."""
        self.setup_game()
        
        while True:
            self.board.display()
            winner = self.board.check_winner()
            
            if winner:
                print(f"*** GAME OVER! Player {winner} WINS! ***")
                break
            
            if self.board.is_full():
                print("*** GAME OVER! It's a DRAW! ***")
                break

            is_ai_turn = (not self.is_two_player and self.current_player == 'O')
            
            if is_ai_turn:
                self.handle_ai_turn()
            else:
                self.handle_player_turn()

            self.switch_player()


if __name__ == "__main__":
    try:
        game = TicTacToeGame()
        game.play()
    except KeyboardInterrupt:
        print("\nGame interrupted. Goodbye!")
        sys.exit(0)

