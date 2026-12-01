import csv
import os
import time
import matplotlib.pyplot as plt
from game import create_board, make_move, check_winner, get_legal_moves

# Both algorithms are copied here with a node counter, so this file works on its
# own and does not change ai.py. "Nodes expanded" = positions examined.

nodes = 0


def minimax(board, depth, is_max, ai, human, max_depth):
    global nodes
    nodes += 1
    w = check_winner(board)
    if w == ai:
        return 10 - depth
    if w == human:
        return depth - 10
    if w == 'draw' or depth >= max_depth:
        return 0

    current = ai if is_max else human
    scores = [minimax(make_move(board, m, current), depth + 1, not is_max,
                      ai, human, max_depth)
              for m in get_legal_moves(board)]
    return max(scores) if is_max else min(scores)


def alphabeta(board, depth, is_max, alpha, beta, ai, human, max_depth):
    global nodes
    nodes += 1
    w = check_winner(board)
    if w == ai:
        return 10 - depth
    if w == human:
        return depth - 10
    if w == 'draw' or depth >= max_depth:
        return 0

    current = ai if is_max else human
    if is_max:
        best = float('-inf')
        for m in get_legal_moves(board):
            best = max(best, alphabeta(make_move(board, m, current), depth + 1,
                                       False, alpha, beta, ai, human, max_depth))
            alpha = max(alpha, best)
            if beta <= alpha:
                break          # prune
        return best
    best = float('inf')
    for m in get_legal_moves(board):
        best = min(best, alphabeta(make_move(board, m, current), depth + 1,
                                   True, alpha, beta, ai, human, max_depth))
        beta = min(beta, best)
        if beta <= alpha:
            break              # prune
    return best


def search(board, ai, max_depth, use_alpha_beta):
    """Evaluates every root move like get_best_move. Returns (best score, nodes)."""
    global nodes
    nodes = 0
    human = 'O' if ai == 'X' else 'X'
    best = float('-inf')
    alpha = float('-inf')
    for m in get_legal_moves(board):
        child = make_move(board, m, ai)
        if use_alpha_beta:
            score = alphabeta(child, 1, False, alpha, float('inf'),
                              ai, human, max_depth)
            alpha = max(alpha, score)
        else:
            score = minimax(child, 1, False, ai, human, max_depth)
        best = max(best, score)
    return best, nodes


def build_board(moves):
    """Plays the given cell numbers (0-8) alternately, X first."""
    board = create_board()
    player = 'X'
    for m in moves:
        board = make_move(board, m, player)
        player = 'O' if player == 'X' else 'X'
    return board, player   # player = who moves next


POSITIONS = {
    'Empty board': [],
    'After 1 move': [4],
    'Mid-game': [4, 0, 8, 2],
}
DEPTHS = [1, 3, 5, 7, 9]
REPEATS = 3   # timing is averaged over this many runs


def run():
    rows = []
    for pos_name, moves in POSITIONS.items():
        board, ai = build_board(moves)
        for depth in DEPTHS:
            scores = {}
            for name, use_ab in (('minimax', False), ('alpha-beta', True)):
                times = []
                for _ in range(REPEATS):
                    start = time.perf_counter()
                    score, n = search(board, ai, depth, use_ab)
                    times.append(time.perf_counter() - start)
                scores[name] = score
                rows.append({
                    'position': pos_name, 'depth': depth, 'algorithm': name,
                    'nodes': n, 'time_s': round(sum(times) / REPEATS, 5),
                    'best_score': score,
                })
            assert scores['minimax'] == scores['alpha-beta'], \
                f"Scores differ at {pos_name}, depth {depth}!"
            print(f"{pos_name:13} depth {depth}: done")
    return rows


def save_csv(rows):
    os.makedirs('results', exist_ok=True)
    with open('results/results.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def print_table(rows, position='Empty board'):
    print(f"\nResults for: {position}")
    print(f"{'Depth':>5} {'Minimax nodes':>14} {'Alpha-beta nodes':>17} "
          f"{'Reduction':>10} {'Minimax s':>10} {'Alpha-beta s':>13}")
    for d in DEPTHS:
        mm = next(r for r in rows if r['position'] == position
                  and r['depth'] == d and r['algorithm'] == 'minimax')
        ab = next(r for r in rows if r['position'] == position
                  and r['depth'] == d and r['algorithm'] == 'alpha-beta')
        red = 100 * (1 - ab['nodes'] / mm['nodes'])
        print(f"{d:>5} {mm['nodes']:>14,} {ab['nodes']:>17,} {red:>9.1f}% "
              f"{mm['time_s']:>10.4f} {ab['time_s']:>13.4f}")


def make_charts(rows, position='Empty board'):
    def series(alg, key):
        return [next(r[key] for r in rows if r['position'] == position
                     and r['depth'] == d and r['algorithm'] == alg)
                for d in DEPTHS]

    for key, title, ylabel, fname in (
            ('nodes', 'Positions examined vs depth', 'Nodes expanded (log scale)',
             'nodes_vs_depth.png'),
            ('time_s', 'Runtime vs depth', 'Seconds (log scale)',
             'time_vs_depth.png')):
        plt.figure(figsize=(7, 4.5))
        plt.plot(DEPTHS, series('minimax', key), marker='o', label='Minimax')
        plt.plot(DEPTHS, series('alpha-beta', key), marker='o', label='Alpha-beta')
        plt.yscale('log')
        plt.xlabel('Search depth')
        plt.ylabel(ylabel)
        plt.title(f'{title} ({position.lower()})')
        plt.xticks(DEPTHS)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join('results', fname), dpi=150)
        plt.close()


if __name__ == '__main__':
    results = run()
    save_csv(results)
    for p in POSITIONS:
        print_table(results, p)
    make_charts(results)
    print("\nSaved results/results.csv, results/nodes_vs_depth.png, "
          "results/time_vs_depth.png")
