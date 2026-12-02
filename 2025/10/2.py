from z3 import Optimize, Int, Sum, sat

def solve_min_sum(A, B, lb=None, ub=None):
    """
    Solve integer linear system A * X = B with X integer and minimize sum(X).

    Args:
        A (list[list[int]]): m x n integer matrix.
        B (list[int]): length-m integer vector (right-hand side).
        lb (int | None): Optional common lower bound for all variables X_j.
        ub (int | None): Optional common upper bound for all variables X_j.
        var_names (list[str] | None): Optional variable names for readability.

    Returns:
        dict with keys:
            - 'status': 'sat' | 'unsat' | 'unknown'
            - 'X': list[int] if sat else None
            - 'sum_X': int if sat else None
    """
    # ---- Basic validation ----
    if not isinstance(A, list) or len(A) == 0 or not all(isinstance(row, list) for row in A):
        raise ValueError("A must be a non-empty list of lists of ints (m x n).")
    m = len(A)
    n = len(A[0])
    if any(len(row) != n for row in A):
        raise ValueError("All rows in A must have the same length.")
    if not isinstance(B, list) or len(B) != m:
        raise ValueError("B must be a list of length m (number of rows in A).")
    if not all(isinstance(x, int) for row in A for x in row):
        raise ValueError("All entries of A must be integers.")
    if not all(isinstance(ci, int) for ci in B):
        raise ValueError("All entries of B must be integers.")

    # ---- Create Z3 Optimize context ----
    opt = Optimize()

    # ---- Variables ----
    var_names = [f"x_{j}" for j in range(n)]
    X = [Int(name) for name in var_names]

    # ---- Optional bounds ----
    if lb is not None:
        for x in X:
            opt.add(x >= lb)
    if ub is not None:
        for x in X:
            opt.add(x <= ub)

    # ---- Linear equality constraints: B * X = c ----
    for i in range(m):
        lhs = Sum([A[i][j] * X[j] for j in range(n)])
        opt.add(lhs == B[i])

    # ---- Objective: minimize sum(X) ----
    objective = opt.minimize(Sum(X))

    # ---- Optimize ----
    result = opt.check()
    if result != sat:
        return {"status": str(result), "X": None, "sum_X": None}

    model = opt.model()
    X_val = [model.eval(X[j]).as_long() for j in range(n)]
    sum_val = sum(X_val)

    return {"status": "sat", "X": X_val, "sum_X": sum_val}


f = open('input.txt', 'r')
lines = f.readlines()

total = 0
for i, line in enumerate(lines):
    print("Processing diagram", i+1)
    _, *buttons_str, joltage_str = line.strip().split(' ')
    joltage_str = joltage_str[1:-1]
    joltage = list(map(int, joltage_str.split(',')))
    buttons = [list(map(int, b[1:-1].split(','))) for b in buttons_str]

    B = [[ int(j in buttons[i]) for i in range(len(buttons)) ] for j in range(len(joltage))]
    result = solve_min_sum(B, joltage, lb=0, ub=None)
    total += result["sum_X"]

print(total)
f.close()