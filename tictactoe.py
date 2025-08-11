import random

def display_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def get_user_move(board):
    while True:
        move = input("Enter your move (1-9): ")
        if move.isdigit() and 1 <= int(move) <= 9:
            row = (int(move) - 1) // 3
            col = (int(move) - 1) % 3
            if board[row][col] == ' ':
                return row, col
        print("Invalid input. Try again.")

def get_computer_move(board):
    empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] == ' ']
    return random.choice(empty_cells)

def check_winner(board):
    # Rows, columns and diagonals
    lines = []
    lines.extend(board)  # rows
    lines.extend([[board[r][c] for r in range(3)] for c in range(3)])  # columns
    lines.append([board[i][i] for i in range(3)])  # main diagonal
    lines.append([board[i][2 - i] for i in range(3)])  # anti diagonal
    for line in lines:
        if line.count(line[0]) == 3 and line[0] != ' ':
            return line[0]  # Return 'X' or 'O'
    return None

def is_tie(board):
    return all(cell != ' ' for row in board for cell in row)

def main():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'  # User starts

    while True:
        display_board(board)
        if current_player == 'X':
            row, col = get_user_move(board)
        else:
            print("Computer's turn:")
            row, col = get_computer_move(board)
        board[row][col] = current_player

        winner = check_winner(board)
        if winner:
            display_board(board)
            print(f"{winner} wins!")
            break
        if is_tie(board):
            display_board(board)
            print("It's a tie!")
            break

        current_player = 'O' if current_player == 'X' else 'X'  # Switch player

if __name__ == "__main__":
    main()
