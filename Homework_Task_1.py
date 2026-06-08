import numpy as np

M = np.array([
    [100, 150, 200],
    [50, 100, 150],
    [0, 50, 100]
])

E = np.array([
    [20, 30, 40],
    [10, 20, 30],
    [5, 10, 15]
])

contrast = 0.5 * M
brightness = M + 25
blending = 0.8 * M + 0.2 * E

print("Зміна контрасту:")
print(contrast)

print("\nКорекція яскравості:")
print(brightness)

print("\nЗмішування:")
print(blending)