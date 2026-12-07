import re
from z3 import Real, Int, Solver, sat, unsat


f = open('input.txt')
lines = [line.strip() for line in f]

names = set()
solver = Solver()
for line in lines:
    if m := re.match(r"(.*) is at (\d*),(\d*)", line):
        name, dx, dy = m.groups()
        dx, dy = int(dx), int(dy)
        x, y = (Real(f"{name}_x"), Real(f"{name}_y"))
        solver.add(
            x == dx,
            y == dy
        )
    elif m := re.match(r"(.*) is (.*),(.*) from (.*)", line):
        name, dx, dy, other = m.groups()
        dx, dy = int(dx), int(dy)
        x, y = (Real(f"{name}_x"), Real(f"{name}_y"))
        other_x, other_y = (Real(f"{other}_x"), Real(f"{other}_y"))
        solver.add(
            x == dx + other_x,
            y == dy + other_y
        )
    elif m := re.match(r"(.*) is between (.*) and (.*)", line):
        middle, A, B = m.groups()
        x, y = (Real(f"{middle}_x"), Real(f"{middle}_y"))
        Ax, Ay = (Real(f"{A}_x"), Real(f"{A}_y"))
        Bx, By = (Real(f"{B}_x"), Real(f"{B}_y"))
        solver.add(
            2 * x == Ax + Bx,
            2 * y == Ay + By
        )

result = solver.check()
print("Solver status:", result)

if result == sat:
    model = solver.model()
    x_var = Real("X_x")
    y_var = Real("X_y")
    print(model.eval(x_var).as_fraction())
    print(model.eval(y_var).as_fraction())
elif result == unsat:
    print("The constraints are inconsistent.")
else:
    print("Reason:", solver.reason_unknown())    