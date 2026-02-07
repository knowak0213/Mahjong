from menu import menu
from gameboard import GameBoard

def main():
    while True:
        level = menu()
        if level is None:
            break

        game = GameBoard(level)
        if not game.run():
            continue

if __name__ == "__main__":
    main()
