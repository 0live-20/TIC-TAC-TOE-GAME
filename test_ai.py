#to show evidence that the AI cannot be beaten
import random
from game import create_board, make_move, check_winner, get_legal_moves
from ai import get_best_move

DEPTH = 9  # Hard level = full depth = perfect play


def other(p):
    return 'O' if p == 'X' else 'X'


def play_vs_random(ai_symbol):
    """AI plays against a player that picks random moves. Returns the result."""
    board = create_board()
    current = 'X'
    while check_winner(board) is None:
        if current == ai_symbol:
            move = get_best_move(board, ai_symbol, DEPTH)
        else:
            move = random.choice(get_legal_moves(board))
        board = make_move(board, move, current)
        current = other(current)
    return check_winner(board)


def play_ai_vs_ai():
    """Two perfect AIs play each other. Optimal play should always draw."""
    board = create_board()
    current = 'X'
    while check_winner(board) is None:
        move = get_best_move(board, current, DEPTH)
        board = make_move(board, move, current)
        current = other(current)
    return check_winner(board)


if __name__ == "__main__":
    GAMES = 50   # per side; increase for stronger evidence (slower)

    print(f"TEST 1: AI vs random player ({GAMES} games as X, {GAMES} as O)")
    results = {'wins': 0, 'draws': 0, 'losses': 0}
    for ai_symbol in ('X', 'O'):
        for _ in range(GAMES):
            r = play_vs_random(ai_symbol)
            if r == ai_symbol:
                results['wins'] += 1
            elif r == 'draw':
                results['draws'] += 1
            else:
                results['losses'] += 1
    print(f"  AI wins: {results['wins']}  draws: {results['draws']}  "
          f"losses: {results['losses']}")
    print("  PASS" if results['losses'] == 0 else "  FAIL: the AI lost a game!")

    print("\nTEST 2: AI vs AI (perfect play should end in a draw)")
    r = play_ai_vs_ai()
    print(f"  Result: {r}")
    print("  PASS" if r == 'draw' else "  FAIL: expected a draw")