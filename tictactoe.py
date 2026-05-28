"""
╔════════════════════════════════════════╗
║        TIC TAC TOE - BATTLE ZONE       ║
║         Created by: Bhavya        ║
║         Python Project | InternPe      ║
╚════════════════════════════════════════╝
"""

import os
import time

# ──────────────────────────────────────────
#  CONSTANTS & DISPLAY
# ──────────────────────────────────────────

PLAYER_X = "X"
PLAYER_O = "O"
EMPTY    = " "

BANNER = """
  ████████╗██╗ ██████╗    ████████╗ █████╗  ██████╗    ████████╗ ██████╗ ███████╗
     ██╔══╝██║██╔════╝       ██╔══╝██╔══██╗██╔════╝       ██╔══╝██╔═══██╗██╔════╝
     ██║   ██║██║            ██║   ███████║██║            ██║   ██║   ██║█████╗
     ██║   ██║██║            ██║   ██╔══██║██║            ██║   ██║   ██║██╔══╝
     ██║   ██║╚██████╗       ██║   ██║  ██║╚██████╗       ██║   ╚██████╔╝███████╗
     ╚═╝   ╚═╝ ╚═════╝       ╚═╝   ╚═╝  ╚═╝ ╚═════╝       ╚═╝    ╚═════╝ ╚══════╝
                         ⚔️  BATTLE ZONE  ⚔️
"""

# ──────────────────────────────────────────
#  BOARD UTILITIES
# ──────────────────────────────────────────

def create_board():
    """Returns a fresh 3x3 board."""
    return [[EMPTY] * 3 for _ in range(3)]


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def display_board(board, scores):
    """Renders the board with score panel."""
    clear_screen()
    print(BANNER)
    print(f"   🏆  Player X: {scores[PLAYER_X]}  |  Player O: {scores[PLAYER_O]}  🏆\n")

    print("     POSITION GUIDE          YOUR BOARD")
    print("   ┌───┬───┬───┐           ┌───┬───┬───┐")

    labels = [["1","2","3"],["4","5","6"],["7","8","9"]]
    markers = {PLAYER_X: "✖", PLAYER_O: "◉", EMPTY: " "}

    for r in range(3):
        row_guide = f"   │ {labels[r][0]} │ {labels[r][1]} │ {labels[r][2]} │"
        cells = [markers[board[r][c]] for c in range(3)]
        row_board = f"           │ {cells[0]} │ {cells[1]} │ {cells[2]} │"
        print(row_guide + row_board)
        if r < 2:
            print("   ├───┼───┼───┤           ├───┼───┼───┤")

    print("   └───┴───┴───┘           └───┴───┴───┘")
    print()


# ──────────────────────────────────────────
#  GAME LOGIC
# ──────────────────────────────────────────

WINNING_COMBOS = [
    [(0,0),(0,1),(0,2)],  # rows
    [(1,0),(1,1),(1,2)],
    [(2,0),(2,1),(2,2)],
    [(0,0),(1,0),(2,0)],  # columns
    [(0,1),(1,1),(2,1)],
    [(0,2),(1,2),(2,2)],
    [(0,0),(1,1),(2,2)],  # diagonals
    [(0,2),(1,1),(2,0)],
]


def check_winner(board):
    """Returns the winning player symbol or None."""
    for combo in WINNING_COMBOS:
        values = [board[r][c] for r, c in combo]
        if values[0] != EMPTY and all(v == values[0] for v in values):
            return values[0]
    return None


def is_board_full(board):
    return all(board[r][c] != EMPTY for r in range(3) for c in range(3))


def pos_to_coords(pos):
    """Converts 1-9 position to (row, col)."""
    pos -= 1
    return pos // 3, pos % 3


def get_move(board, player):
    """Prompts until a valid move is entered."""
    icon = "✖" if player == PLAYER_X else "◉"
    while True:
        try:
            raw = input(f"  Player {player} ({icon})  → Enter position (1-9): ").strip()
            pos = int(raw)
            if pos < 1 or pos > 9:
                print("  ⚠  Please enter a number from 1 to 9.")
                continue
            row, col = pos_to_coords(pos)
            if board[row][col] != EMPTY:
                print("  ⚠  That spot is already taken! Try another.")
                continue
            return row, col
        except ValueError:
            print("  ⚠  Invalid input. Enter a number between 1 and 9.")


# ──────────────────────────────────────────
#  AI OPPONENT (MINIMAX)
# ──────────────────────────────────────────

def minimax(board, is_maximizing):
    """Classic minimax – AI always plays optimally."""
    winner = check_winner(board)
    if winner == PLAYER_O:
        return 10
    if winner == PLAYER_X:
        return -10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best = -1000
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY:
                    board[r][c] = PLAYER_O
                    best = max(best, minimax(board, False))
                    board[r][c] = EMPTY
        return best
    else:
        best = 1000
        for r in range(3):
            for c in range(3):
                if board[r][c] == EMPTY:
                    board[r][c] = PLAYER_X
                    best = min(best, minimax(board, True))
                    board[r][c] = EMPTY
        return best


def ai_move(board):
    """Returns the best (row, col) for the AI."""
    best_score = -1000
    best_pos   = None
    for r in range(3):
        for c in range(3):
            if board[r][c] == EMPTY:
                board[r][c] = PLAYER_O
                score = minimax(board, False)
                board[r][c] = EMPTY
                if score > best_score:
                    best_score = score
                    best_pos   = (r, c)
    return best_pos


# ──────────────────────────────────────────
#  ROUND & GAME FLOW
# ──────────────────────────────────────────

def play_round(scores, vs_ai):
    """Plays one round (game). Returns updated scores."""
    board   = create_board()
    current = PLAYER_X

    while True:
        display_board(board, scores)

        if vs_ai and current == PLAYER_O:
            print("  🤖  AI is thinking…")
            time.sleep(0.8)
            row, col = ai_move(board)
        else:
            row, col = get_move(board, current)

        board[row][col] = current

        winner = check_winner(board)
        if winner:
            display_board(board, scores)
            scores[winner] += 1
            icon = "✖" if winner == PLAYER_X else "◉"
            if vs_ai and winner == PLAYER_O:
                print(f"  🤖  AI wins this round! Better luck next time.\n")
            elif vs_ai:
                print(f"  🎉  You win this round! Great move!\n")
            else:
                print(f"  🎉  Player {winner} ({icon}) wins this round!\n")
            break

        if is_board_full(board):
            display_board(board, scores)
            print("  🤝  It's a draw! Well played by both sides.\n")
            break

        current = PLAYER_O if current == PLAYER_X else PLAYER_X

    return scores


def show_menu():
    clear_screen()
    print(BANNER)
    print("  ┌────────────────────────────┐")
    print("  │        GAME  MODES         │")
    print("  ├────────────────────────────┤")
    print("  │  1 ›  Two Players (PvP)    │")
    print("  │  2 ›  vs AI  (you = X)     │")
    print("  │  3 ›  Quit                 │")
    print("  └────────────────────────────┘")
    return input("  Select option: ").strip()


def main():
    scores = {PLAYER_X: 0, PLAYER_O: 0}

    while True:
        choice = show_menu()

        if choice == "1":
            vs_ai = False
        elif choice == "2":
            vs_ai = True
        elif choice == "3":
            clear_screen()
            print("\n  Thanks for playing TIC TAC TOE - BATTLE ZONE! 👾\n")
            break
        else:
            continue

        while True:
            scores = play_round(scores, vs_ai)
            again = input("  Play another round? (y / n): ").strip().lower()
            if again != "y":
                break


if __name__ == "__main__":
    main()
