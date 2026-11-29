import random
import time
from multiprocessing import Pool

def generate_list_of_lists(a, b, count_of_numbers, count_of_lists, is_random):
    counter = count_of_numbers / count_of_lists
    if is_random:
        numbers = [random.randint(a, b) for _ in range(count_of_numbers)]
    else:
        numbers = [i for i in range(a, b)]
    return [numbers[i:i + int(counter)] for i in range(0, len(numbers), int(counter))]

if __name__ == '__main__':
    lists = generate_list_of_lists(1, 100, 1000000, 4, True)

    start = time.perf_counter()

    with Pool(processes=4) as pool:
        results = pool.map(sum, lists)

    end = time.perf_counter()

    print(sum(results))
    print(f"[2] Затраченное время: {end - start:.4f} сек.")