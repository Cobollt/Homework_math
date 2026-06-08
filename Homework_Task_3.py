import numpy as np

A = np.array([
    [4, 4, 6],   # мотори
    [1, 1, 2],   # контролери
    [1, 2, 4]    # акумулятори
])

b = np.array([460, 130, 240])

det_A = np.linalg.det(A)

print("Визначник матриці A:")
print(det_A)

if det_A != 0:
    x = np.linalg.solve(A, b)

    print("\nКількість зібраних дронів:")
    print(f"Розвідник: {x[0]:.0f}")
    print(f"Камікадзе: {x[1]:.0f}")
    print(f"Вантажний: {x[2]:.0f}")

    check = A @ x

    print("\nПеревірка A @ x:")
    print(check)

    print("\nПочатковий вектор b:")
    print(b)
else:
    print("Система не має єдиного розв'язку.")