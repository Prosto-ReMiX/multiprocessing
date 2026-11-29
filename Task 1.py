import random
import time
from multiprocessing import Pool, Queue
from multiprocessing import Process
from task_1_1 import generate_list_of_lists

def sum_numbers(gen, queue):
    queue.put(sum(gen))

if __name__ == "__main__":
    lists = generate_list_of_lists(1, 100, 1000000, 4, True)
    data_queue = Queue()
    result = 0
    processes = []

    start = time.perf_counter()

    for counter in range(0, 4):
        process = Process(target=sum_numbers, args=(lists[counter], data_queue,))
        processes.append(process)
        process.start()
    for process in processes:
        process.join()

    end = time.perf_counter()

    for _ in range(4):
        result += data_queue.get()
    # while not data_queue.empty():
    #     result += data_queue.get()

    print(result)
    print(f"[1] Затраченное время: {end - start:.4f} сек.")

