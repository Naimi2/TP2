from abc import ABC, abstractmethod


class Expression(ABC):
    """Base commune pour toutes les expressions symboliques."""

    def __init__(self):
        pass

    @abstractmethod
    def evaluer(self, x: float) -> float:
        """Retourne la valeur de l'expression pour une valeur de x."""
        pass

    @abstractmethod
    def deriver(self) -> "Expression":
        """Retourne l'expression symbolique de la derivee."""
        pass

    @abstractmethod
    def __str__(self) -> str:
        pass

    def __add__(self, other: "Expression") -> "Expression":
        from operations import Addition
        return Addition(self, other)

    def __mul__(self, other: "Expression") -> "Expression":
        from operations import Multiplication
        return Multiplication(self, other)

    @abstractmethod
    def __str__(self) -> str:
        """Retourne une representation en string de l'expression."""
        pass