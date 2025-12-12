def binary_search_upper_limit(arr, target):
    if not arr:
        return (0, None)

    left = 0
    right = len(arr)
    iterations = 0
    
    while left < right:
        iterations += 1

        mid = left + (right - left) // 2

        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    
    if left < len(arr):
        upper_bound = arr[left]
    else:
        upper_bound = None
    
    return (iterations, upper_bound)


print("=" * 50)
print("ТЕСТ 1: Базовий приклад")
print("=" * 50)
arr1 = [1.5, 2.7, 3.2, 4.8, 5.1, 6.9]
target1 = 3.5
result1 = binary_search_upper_limit(arr1, target1)
print(f"Масив: {arr1}")
print(f"Шукаємо верхню межу для: {target1}")
print(f"Результат: {result1}")
print(f"  Кількість ітерацій: {result1[0]}")
print(f"  Верхня межа: {result1[1]} (перший елемент >= {target1})")

print("\n" + "=" * 50)
print("ТЕСТ 2: Великий масив (1000 елементів)")
print("=" * 50)
arr2 = [i * 0.5 for i in range(1, 1001)]
target2 = 250.3
result2 = binary_search_upper_limit(arr2, target2)
print(f"Масив: [0.5, 1.0, 1.5, ..., 499.5]")
print(f"Шукаємо верхню межу для: {target2}")
print(f"Результат: {result2}")
print(f"  Кількість ітерацій: {result2[0]} (логарифмічна складність O(log n)!)")
print(f"  Верхня межа: {result2[1]}")