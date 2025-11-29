import chess
import chess.pgn
import random
import time


def play_random_game():
    board = chess.Board()
    game = chess.pgn.Game()

    # We need to track the "node" to add moves sequentially
    node = game

    while not board.is_game_over():
        legal_moves = list(board.legal_moves)
        move = random.choice(legal_moves)

        # Add move to the PGN record
        node = node.add_variation(move)

        # Update the actual board
        board.push(move)

    return game


def generate_dataset(num_games=500, filename="my_games.pgn"):
    print(f"Generating {num_games} random games...")
    start_time = time.time()

    with open(filename, "w", encoding="utf-8") as f:
        for i in range(num_games):
            game = play_random_game()
            print(game, file=f, end="\n\n")

            if (i + 1) % 100 == 0:
                print(f"  - {i + 1} games done.")

    print(f"✅ Done! Saved to '{filename}' in {time.time() - start_time:.2f} seconds.")


if __name__ == "__main__":
    generate_dataset()
