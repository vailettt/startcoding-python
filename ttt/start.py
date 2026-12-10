from player import Player
from tictactoe import TicTacToe

player1 = Player("X")
player2 = Player("O")

game = TicTacToe(player1, player2)

if __name__ == "__main__":
    print("Tic Tac Toe Starting...")

    while game.result is None:
        # input() vinagi vrushta tekst, dori da vuveda chislo, zatova dobavqme int
        # x = int(input("Choose row (1-3): "))
        # y = int(input("Choose column (1-3): "))

        # x = x - 1
        # y = y - 1

        # game.make_move(x, y)

# a tova tuk go napravih, zashtoto mi beshe mnogo oburkano red, kolona i shtqh da poludeq  inache sum popravila gore int(input())
        game.print_board()

        position = int(input("Choose a position (1-9): "))
        if position not in range(1, 10):
            print("Invalid position! Choose a number between 1 and 9.")
            continue

        x = (position - 1) // 3
        y = (position - 1) % 3

        game.make_move(x, y)

# iskah da mi izliza koi e pobeditel, a ne samo 1, 2 
    if game.result == '1':
        print("X wins!")
    elif game.result == '2':
        print("O wins!")
    else:
        print("It's a draw!")

    print(f"X: {player1.score}")
    print(f"O: {player2.score}")

# krai 

# TODO: finish make_move
# TODO: finish print_board
# TODO: add something from you