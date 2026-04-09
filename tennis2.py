class TennisGame2:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.p1points = 0
        self.p2points = 0
        self.scores = {0: "Love", 1: "Fifteen", 2: "Thirty", 3: "Forty",}

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.p1_score()
        else:
            self.p2_score()

    def score(self):
        result = ""
        if self.p1points == self.p2points and self.p1points < 3: # mocne uproszczenie wielu ifów
            result = self.scores[self.p1points]+"-All"
        if self.p1points == self.p2points and self.p1points > 2:
            result = "Deuce"

        if self.p1points > 0 and self.p1points < 4  and self.p2points == 0:
            result = self.scores[self.p1points]

        if (self.p1points > self.p2points and self.p1points < 4) or (self.p2points > self.p1points and self.p2points < 4):
            result = self.scores[self.p1points] + "-" + self.scores[self.p2points]

        if self.p1points > self.p2points and self.p2points >= 3:
            result = "Advantage player1"

        if self.p2points > self.p1points and self.p1points >= 3:
            result = "Advantage player2"

        if (
            self.p1points >= 4
            and self.p2points >= 0
            and (self.p1points - self.p2points) >= 2
        ):
            result = "Win for player1"
        if (
            self.p2points >= 4
            and self.p1points >= 0
            and (self.p2points - self.p1points) >= 2
        ):
            result = "Win for player2"
        return result

    def p1_score(self):
        self.p1points += 1

    def p2_score(self):
        self.p2points += 1
