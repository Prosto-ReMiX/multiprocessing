import random
import time
from multiprocessing import Pool
from Functions import generate_lists_of_random_numbers

if __name__ == '__main__':
    lists = generate_lists_of_random_numbers(1, 100, 1000000, 4, True)

    start = time.perf_counter()

    with Pool(processes=4) as pool:
        results = pool.map(sum, lists)

    end = time.perf_counter()

    print(sum(results))
    print(f"[2] Затраченное время: {end - start:.4f} сек.")