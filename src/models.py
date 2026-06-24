from math_utils import binomial_coeficient

class PlinkoPascal_ProbabilityModule():
    def __init__(self, n: int) -> None:
        self.n = n #n SEMPRE é a quantidade de casas possíveis para a bola cair - 1, sempre e idealmente ( pois representa as escolhas )

    def __n_update(self) -> None:
        self.__cases_total = pow(2, self.__n)
        self.__cases_list = [binomial_coeficient(self.__n, k) for k in range(self.__n + 1)]
        self.__probabilities = [i / self.__cases_total for i in self.__cases_list]
        self.__rates = []
        for i in range(self.__n + 1):
            self.__rates.append(1.0) #rate default, não afeta nos cálculos estatísticos, e serve de placeholder

    def add_rate_by_slot(self, slot: int, rate: float) -> None:
        if slot not in range(1, self.__n + 2) or rate < 0:
            return

        self.__rates[slot - 1] = rate

    def __str__(self) -> str:
        return f'n: {self.__n}\ntotal: {self.__cases_total}, cases: {self.__cases_list},\nprobabilities: {self.__probabilities}\nrates: {self.__rates}\naverage rate: {self.average_rentability}'

    @property
    def average_rentability(self) -> float:
        average = 0
        for index, cases in enumerate(self.__cases_list):
            average += self.__rates[index] * cases

        return average / self.__cases_total

    @property
    def cases_total(self) -> int:
        return self.__cases_total

    @property
    def cases_list(self) -> list[int]:
        return self.__cases_list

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
            self.__n = 1 #vou lidar com essa exceção de outra maneira dps

        self.__n_update()

    @rates.setter
    def rates(self, rates: list[float]) -> None:
        if (len(rates) == self.__n + 1):
            self.__rates = rates
        else:
            pass #rates permanecem

if __name__ == '__main__':
    a = PlinkoPascal_ProbabilityModule(9)
    rates = [50.0, 10.0, 3.0, 0.5, 0.2, 0.2, 0.5, 3.0, 10.0, 50.0]
    for i in range(1, 11):
        a.add_rate_by_slot(i, rates[i-1])

    print(a)
