class Game:
    def __init__(self, name, rank, homepage):
        self.name = name
        self.rank = rank
        self.homepage = homepage

    def __str__(self):
        return f"{self.name} / {self.rank}"