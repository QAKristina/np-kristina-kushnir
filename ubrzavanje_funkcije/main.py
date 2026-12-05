import timeit
import numpy as np
import dask.array as da
import matplotlib.pyplot as plt


def cpu_task(n):
    return sum(i * i for i in range(n))


def numpy_task(n):
    x = np.arange(n, dtype=np.int64)
    return int(np.sum(x * x))


def dask_task(n):
    x = da.arange(n, chunks=100_000, dtype=np.int64)
    return int((x * x).sum().compute())


def measure(func, n):
    return min(timeit.repeat(lambda: func(n), number=1, repeat=5))


n = 200_000
large = 2_000_000

# Provjera rezultata
assert cpu_task(n) == numpy_task(n)
assert cpu_task(large) == numpy_task(large) == dask_task(large)

# Mjerenje vremena
t1 = measure(cpu_task, n)
t2 = measure(numpy_task, n)
t3 = measure(cpu_task, large)
t4 = measure(numpy_task, large)
t5 = measure(dask_task, large)

# Ubrzanje
s1 = t1 / t2
s2 = t3 / t4
s3 = t3 / t5

# Rezultati
print(f"Python: {t1:.6f} s")
print(f"NumPy: {t2:.6f} s, ubrzanje: {s1:.2f}x")
print(f"Python large: {t3:.6f} s")
print(f"NumPy large: {t4:.6f} s, ubrzanje: {s2:.2f}x")
print(f"Dask large: {t5:.6f} s, ubrzanje: {s3:.2f}x")

# Grafik ubrzanja
plt.bar(
    ['Python', 'NumPy', 'Python large', 'NumPy large', 'Dask'],
    [1, s1, 1, s2, s3]
)
plt.axhline(5, linestyle='--', label='Cilj: 5x')
plt.ylabel('Ubrzanje (x)')
plt.legend()
plt.tight_layout()
plt.savefig('ubrzanje.png')
plt.show()