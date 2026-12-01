import math
import time
from multiprocessing import Pool
from Functions import generate_lists_of_range_numbers

def primitive_search(numbers):
    return [number for number in numbers if is_prime(number)]

def is_prime(number):
    if number < 2:
        return False
    if number <= 3:
        return True
    counter = 2
    flag = True
    for counter in range(counter, int(math.sqrt(number)) + 1):
        if number % counter == 0:
            flag = False
    return flag

if __name__ == "__main__":
    # print(primitive_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
    lists = generate_lists_of_range_numbers(1, 1000000, 10)

    start = time.perf_counter()

    with Pool(10) as pool:
       result = pool.map(primitive_search, lists)

    end = time.perf_counter()
    print(result)
    print(f"[параллельно] Затраченное время: {end - start:.4f} сек.")
