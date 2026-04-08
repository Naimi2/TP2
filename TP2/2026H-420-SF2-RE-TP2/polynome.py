from expression import Expression


class Polynome(Expression):
    """Polynome represente par une liste de coefficients [a0, a1, a2, ...]."""

    def __init__(self, coefficients):
        super().__init__()
        self.coefficients = coefficients

    def evaluer(self, x: float) -> float:

        y = 0.0
        for i in range(len(self.coefficients)):
            y = y + (x**i * self.coefficients[i])
        return y

    def deriver(self) -> Expression:
        if len(self.coefficients) <= 1:
            return Polynome([0])
        new_coeffs = [i * self.coefficients[i] for i in range(1, len(self.coefficients))]
        return Polynome(new_coeffs)

    def __str__(self) -> str:
        list = []
        for i in range(len(self.coefficients)):
            if self.coefficients[i] != 0:
                if i == 0:
                    list.append(f"{self.coefficients[i]}")
                elif i == 1:
                    list.append(f"{self.coefficients[i]}x")
                elif i > 1:
                    list.append(f"{self.coefficients[i]}x^{i}")
                else:
                    raise ValueError("Erreur, coefficient négatif")
        return " + ".join(list)
