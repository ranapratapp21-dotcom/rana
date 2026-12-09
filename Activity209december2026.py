def formula_steps(n):
    total = n * (n + 1) // 2
    return 1
def loop_steps(n):
    total, steps = 0, 0
    for student in range(1, n + 1):
        total = total + student
        steps = steps + 1
    return steps
def double_loop_steps(n):
    total, steps = 0, 0
    for student in range(1, n + 1):
        for point in range(1, student + 1):
            total = total + 1
            steps = steps + 1
    return steps
print("     n   Formula      Loop   Double loop")
for n in [4, 10, 100, 1000, 2000]:
    formula_count = formula_steps(n)
    loop_count = loop_steps(n)
    double_loop_count = double_loop_steps(n)
    print(f"{n:>6} {formula_count:>9} {loop_count:>9} {double_loop_count:>13}")
    print("  Formula     x", formula_steps(2000) / formula_steps(1000))
    print("  Loop        x", loop_steps(2000) / loop_steps(1000))
    print("Double loop   x", round(double_loop_steps(2000) / double_loop_steps(1000), 2))
