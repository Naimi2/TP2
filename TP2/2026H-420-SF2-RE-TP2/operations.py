from expression import Expression


class Addition(Expression):
    """Expression representant u + v."""
    def __init__(self, u, v):
        super().__init__()
        self.u = u
        self.v = v
    
    def evaluer(self, x):
        return self.u.evaluer(x) + self.v.evaluer(x)

    def deriver(self):
        return self.u.deriver() + self.v.deriver()
    
    def __str__(self) -> str:
        return f"({self.u}) + ({self.v})"
    



class Multiplication(Expression):
    """Expression representant u * v."""

    def __init__(self, u, v):
        super().__init__()
        self.u = u
        self.v = v

    
    def evaluer(self, x):
        return self.u.evaluer(x) * self.v.evaluer(x)

    def deriver(self):
        return self.u.deriver() * self.v + self.u * self.v.deriver()
    
    def __str__(self) -> str:
        return f"({self.u}) * ({self.v})"
