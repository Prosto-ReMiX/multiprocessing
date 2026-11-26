import random
import time
from multiprocessing import Pool

if __name__ == '__main__':
    my_numbers = [random.randint(1, 100) for _ in range(1000000)]
    lists = [my_numbers[i:i + 250000] for i in range(0, len(my_numbers), 250000)]

    start = time.perf_counter()

    with Pool(processes=4) as pool:
        results = pool.map(sum, lists)

    end = time.perf_counter()

    print(sum(results))
    print(f"[2] Затраченное время: {end - start:.4f} сек.")