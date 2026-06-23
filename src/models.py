from math_utils import binomial_coeficient

class PlinkoPascal_ProbabilityModule():
    def __init__(self, n: int) -> None:
        self.n = n

    def __update(self) -> None:
        self.__total_cases = pow(2, self.__n)
        self.__slot_cases = [binomial_coeficient(self.__n, k) for k in range(self.__n + 1)]
        self.__probabilities = [i / self.__total_cases for i in self.__slot_cases]
        self.__rates = []

    def add_rate_by_slot(self, slot: int, rate: float) -> None:
        if not self.rates:
            for i in range(self.__n):
                self.__rates.append(1.0)

        if slot not in range(1, self.__n + 1) or rate < 0:
            return
        
        self.__rates[slot + 1] = rate

    def __str__(self) -> str:
        return f'n: {self.__n}\ntotal: {self.__total_cases}, cases: {self.__slot_cases},\nprobabilities: {self.__probabilities}\nrates: {self.__rates}'
    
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

a = PlinkoPascal_ProbabilityModule(0)
for i in range(1, 8):
    a.n = i
    print(a)