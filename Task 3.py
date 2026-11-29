import time
from multiprocessing import Pool, Process
from task_1_1 import generate_list_of_lists

def primitive_search(numbers):
    output_list = []
    for counter_i in range(len(numbers)):
        for counter_j in range(1, len(numbers)):
            if numbers[counter_i] % numbers[counter_j] != 0:
                output_list.append(numbers[counter_i])
    return output_list
    pass

if __name__ == "__main__":
    lists = generate_list_of_lists(1, 1000000, 1000000, 10, False)
    processes = []

    start = time.perf_counter()

    with Pool(10) as pool:
       result = pool.map(primitive_search, lists)

    end = time.perf_counter()
    print(f"[параллельно] Затраченное время: {end - start:.4f} сек.")
