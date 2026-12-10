class TicTacToe:
    def __init__(self, player1, player2):
        self.count = 0
        self.board = [
            ['_', '_', '_'],
            ['_', '_', '_'],
            ['_', '_', '_']
        ]
        self.result = None
        self.player1 = player1
        self.player2 = player2

    def make_move(self, x, y):
        # TODO: if x and y in [0,1,2]
        if x not in [0, 1, 2] or y not in [0, 1, 2]:
            print("Invalid position!")
            return
        # TODO: if result = None
        if self.result is not None:
            return
         # TODO: check if occupied
        if self.board[x][y] != '_':
            print("This position is already occupied!")
            return

        self.board[x][y] = 'X' if self.count % 2 == 0 else 'O'
        # greshka 1 - nai-rano moje da ima pobeditl sled 5 hod
        # ne e pravilno purvo da proverqvame dali ima pobeditel i sed tova da uvelicha broikata s 1, zatova self.count += 1 otiva gore
        self.count += 1
        if self.count >= 5:
            self.game_over()

        self.print_board()

    def print_board(self):
        print("-------------")
        for row in self.board:
            print("|", row[0], "|", row[1], "|", row[2], "|")
            print("-------------")

    def game_over(self):
        has_winner = self.check_rows() or self.check_columns() or self.check_diagonals()

        if has_winner:
            # necheten count oznachava, che posleden e bil X; cheten count - posleden hod na O / zatova ot 0 stava 1
            # self.result = '1' if self.count % 2 == 1 else '2'
            # return

            # napravih si score-che ^^
            if self.count % 2 == 1:
                self.result = '1'
                self.player1.score += 1
            else:
                self.result = '2'
                self.player2.score += 1
            return

        if self.count == 9: # nqma kak da e 8 kato kletkite sa 9
            self.result = 'Draw'

    def check_rows(self):
        for row in range(3):
            if self.board[row][0] == '_':
                continue
            # tuk imashe proverka samo za X, koeto ne e pravilno i nakraq nqmashe !=
            if self.board[row][0] == self.board[row][1] == self.board[row][2] != '_':
                return True
        return False

    def check_columns(self):
        for col in range(3):
            if self.board[0][col] == '_':
                continue
            # vtoroto self beshe  self.board[col][col] , koeto ne e pravilno, trqbva da e s [1][col] i nakraq nqmashe != '_'
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != '_':
                return True
        return False

    def check_diagonals(self):
        # lipsvaha nakraq != '_' - prazen diagonal ne znachi pobedaa
        main = self.board[0][0] == self.board[1][1] == self.board[2][2] != '_'
        second = self.board[0][2] == self.board[1][1] == self.board[2][0] != '_'
        return main or second