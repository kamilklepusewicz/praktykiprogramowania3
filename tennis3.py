class TennisGame3:
    def __init__(self, player1_name, player2_name):
        self.p1_n = player1_name
        self.p2_n = player2_name
        self.p1points = 0
        self.p2points = 0
        self.score_names = ["Love", "Fifteen", "Thirty", "Forty"]

    def won_point(self, n):
        if n == self.p1_n:
            self.p1points += 1
        else:
            self.p2points += 1

    def score(self):
        if (self.p1points < 4 and self.p2points < 4) and (self.p1points + self.p2points < 6):
            if (self.p1points == self.p2points):
                return self.score_names[self.p1points] + "-All"  # uproszczenie i wyrzucenie zmiennej z nazwami do góry
            else:
                return self.score_names[self.p1points] + "-" + self.score_names[self.p2points]
        else:
            if self.p1points == self.p2points:
                return "Deuce"
            s = self.p1_n if self.p1points > self.p2points else self.p2_n
            if abs(self.p1points - self.p2points) == 1: # bez mnożenia przez siebie, jest wartość bezwzględna
                return "Advantage " + s
            else:
                return "Win for " + s