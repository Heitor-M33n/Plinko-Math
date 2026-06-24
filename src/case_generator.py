import matplotlib as pl
from random import choice

#0.5 means right
#-0.5 means left
#you get the final result by increments of 'n' choices

class Path:
    def __init__(self, n: int, path: list) -> None:
        self.__n = n
        self.__path = path
        
    def to_dict(self) -> None:
        return {'start-point': self.__n / 2, 'end-point': self.__path[-1]}

class Case_Generator:
    def __init__(self, n: int) -> None:
        self.__n = n
        self.__update()

    def __update(self) -> None:
        self.__choices = []
        self.__trajectory = []

        self.pathing()

    def direction_choice(self) -> int:
        return choice((-0.5, 0.5))

    def pathing(self) -> None:
        path = []

        for i in range(self.__n):
            self.__choices.append(self.direction_choice())
            path.append((path[-1] + self.__choices[-1]) if path else ((self.__n / 2) + self.__choices[-1]))

        print(self.__choices, path)

a = Case_Generator(3)