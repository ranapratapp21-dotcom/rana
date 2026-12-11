import tracemalloc


def sum_running(n):
    """Keep a running total: only total and k are stored, whatever n is."""
    total = 0
    for k in range(1, n + 1):
        total = total + k
    return total, 2


def sum_with_list(n):
    """Store every score in a list first, then add the list up."""
    points = []
    for k in range(1, n + 1):
        points.append(k)
    total = 0
    for point in points:
        total = total + point
    return total, len(points)


def peak_bytes(algorithm, n):
    """Run algorithm(n) and return the most memory it used at one time, in bytes."""
    tracemalloc.start()
    algorithm(n)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak


print("n = 4 :", "running total keeps", sum_running(4)[1], "numbers (total and k);",
      "the list keeps", sum_with_list(4)[1], "numbers; both totals =", sum_running(4)[0])
print()
print("       n | numbers kept: running   list | peak bytes: running      list")
for n in [1000, 10000, 100000]:
    kept_r, kept_l = sum_running(n)[1], sum_with_list(n)[1]
    peak_r, peak_l = peak_bytes(sum_running, n), peak_bytes(sum_with_list, n)
    print(f"{n:>8} | {kept_r:>21} {kept_l:>6} | {peak_r:>19} {peak_l:>9}")
print()
print("Running total: memory stays the same. List: 10 times more n, about 10 times more memory.")
