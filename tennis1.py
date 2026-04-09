class TennisGame1:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.p1points = 0
        self.p2points = 0
        self.scores = {0: "Love", 1: "Fifteen", 2: "Thirty", 3: "Forty",}

    def won_point(self, player_name):
        if player_name == self.player1_name: # zmiana ze sztywnej nazwy na zmienną
            self.p1points += 1
        else:
            self.p2points += 1

    def score(self):
        result = ""
        if self.p1points == self.p2points:
            result = {
                0: "Love-All",
                1: "Fifteen-All",
                2: "Thirty-All",
            }.get(self.p1points, "Deuce")
        elif self.p1points >= 4 or self.p2points >= 4:
            minus_result = self.p1points - self.p2points
            match minus_result: # zamiana z ifów na case
                case 1:
                    result = "Advantage player1"
                case -1:
                    result = "Advantage player2"
                case p if p >=2:
                    result = "Win for player1"
                case _:
                    result = "Win for player2"
        else:
            result = self.scores[self.p1points] + "-" + self.scores[self.p2points] # przeniesienie słownika + uproszczenie wyniku
        return result
