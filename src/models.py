from math_utils import binomial_coeficient

class PlinkoPascal_ProbabilityModule():
    def __init__(self, n: int) -> None:
        self.n = n

    def __update(self) -> None:
        self.__total_cases = pow(2, self.__n)
        self.__slot_cases = [binomial_coeficient(self.__n, k) for k in range(self.__n + 1)]
        self.__probabilities = [i / self.__total_cases for i in self.__slot_cases]
        self.__rates = []
        for i in range(self.__n + 1):
            self.__rates.append(1.0)

    def add_rate_by_slot(self, slot: int, rate: float) -> None:
        if slot not in range(1, self.__n + 2) or rate < 0:
            return
        
        self.__rates[slot - 1] = rate

    def __str__(self) -> str:
        return f'n: {self.__n}\ntotal: {self.__total_cases}, cases: {self.__slot_cases},\nprobabilities: {self.__probabilities}\nrates: {self.__rates}\naverage rate: {self.average_rate_rentability}'
    
    @property
    def average_rate_rentability(self) -> float:
        average = 0
        for index, cases in enumerate(self.__slot_cases):
            average += self.__rates[index] * cases

        return average / self.__total_cases
    
    @property
    def total_cases(self) -> int:
        return self.__total_cases

    @property
    def cases(self) -> list[int]:
        return self.__slot_cases

    @property
    def probabilities(self) -> list[float]:
        return self.__probabilities

    @property
    def rates(self) -> list[float]:
        return self.__rates

    @property
    def n(self) -> int:
        return self.__n
    
    @n.setter
    def n(self, n: int) -> None:
        if n >= 0:
            self.__n = n
        else:
            print('Valor inválido, n definido para 1 por padrão')
            self.__n = 1 #preguiça de lidar com essa exceção

        self.__update()

    @rates.setter
    def rates(self, rates: list[float]) -> None:
        self.__rates = rates

a = PlinkoPascal_ProbabilityModule(9)
print(a)
for i in range(1, 11):
    rates = {1: 10.0, 2: 3.0, 3: 1.5, 4: 0.5, 5: 0.2, 6: 0.2, 7: 0.5, 8: 1.5, 9: 3.0, 10: 10.0}
    rate = rates[i]

    a.add_rate_by_slot(i, rate)

print(a)