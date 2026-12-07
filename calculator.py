"""Операции калькулятора."""
def plus(a, b): return a + b
def minus(a, b): return a - b
def times(a, b): return a * b
def over(a, b): return a / b if b != 0 else "error: division by zero"
def show_menu(): print("1) plus  2) minus  3) times  4) over")
def valid_choice(n): return n in (1, 2, 3, 4)
def get_history(): return []
