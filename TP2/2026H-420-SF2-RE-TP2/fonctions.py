from expression import Expression
import math

class Sin(Expression):
    """Expression representant sin(u)."""
    def __init__(self, u):
        super().__init__()
        self.u = u
    
    def evaluer(self, x: float) -> float:
        return math.sin(self.u.evaluer(x))
    
    def deriver(self) -> Expression:
        return Cos(self.u) * self.u.deriver()  
    
    def __str__(self) -> str:
        return f"sin({self.u})"
    


class Cos(Expression):
    """Expression representant cos(u)."""

    def __init__(self, u):
        super().__init__()
        self.u = u
    
    def evaluer(self, x):
        y = self.u.evaluer(x)
        return math.cos(y)
    
    def deriver(self):
        return -Sin(self.u) * self.u.deriver()
    
    def __str__(self) -> str:
        return f"cos({self.u})"

class Exp(Expression):
    """Expression representant exp(u)."""
    def __init__(self, u):
        super().__init__()
        self.u = u

    def evaluer(self, x):
        e = self.u.evaluer(x)
        return math.exp(e)

    def deriver(self):
        return Exp(self.u) * self.u.deriver()
    
    def __str__(self) -> str:
        return f"exp({self.u})"


