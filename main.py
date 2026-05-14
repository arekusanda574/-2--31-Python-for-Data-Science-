import numpy as np

arr = np.random.randint(-100, 101, size=200)
positive_numbers = arr[arr > 0]
arr[arr < 0] = 0
mean_value = np.mean(arr)

print("Середнє значення:", mean_value)