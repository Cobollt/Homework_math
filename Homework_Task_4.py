import numpy as np

t = np.array([1, 2, 3, 4, 5])
y = np.array([22, 28, 37, 45, 53])

# Матриця A
A = np.column_stack((t, np.ones(len(t))))

# Метод найменших квадратів
k, b = np.linalg.lstsq(A, y, rcond=None)[0]

print(f"k = {k:.2f}")
print(f"b = {b:.2f}")

print(f"\nРівняння тренду:")
print(f"y = {k:.2f}x + {b:.2f}")

# Прогноз
y6 = k * 6 + b

print(f"\nПрогноз на 6-ту годину:")
print(f"y = {y6:.2f}")