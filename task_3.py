import random
import timeit


def insertion_sort(arr):
    array = arr.copy()

    for i in range(1, len(array)):
        key = array[i]
        j = i - 1

        while j >= 0 and key < array[j]:
            array[j + 1] = array[j]
            j -= 1

        array[j + 1] = key

    return array


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    middle = len(arr) // 2
    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def timsort(arr):
    return sorted(arr)


def measure_time(sort_function, data):
    return timeit.timeit(lambda: sort_function(data), number=5)


def main():
    sizes = [100, 1000, 5000]

    print("Порівняння алгоритмів сортування")
    print("-" * 50)

    for size in sizes:
        data = [random.randint(0, 10000) for _ in range(size)]

        insertion_time = measure_time(insertion_sort, data)
        merge_time = measure_time(merge_sort, data)
        timsort_time = measure_time(timsort, data)

        print(f"\nРозмір масиву: {size}")
        print(f"Insertion sort: {insertion_time:.6f} сек")
        print(f"Merge sort:     {merge_time:.6f} сек")
        print(f"Timsort:        {timsort_time:.6f} сек")


if __name__ == "__main__":
    main()