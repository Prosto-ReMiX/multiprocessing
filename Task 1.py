import random
import time
from multiprocessing import Pool, Queue
from multiprocessing import Process

def sum_numbers(gen, queue):
    queue.put(sum(gen))

if __name__ == "__main__":
    my_numbers = [random.randint(1, 100) for _ in range(1000000)]
    lists = [my_numbers[i:i + 250000] for i in range(0, len(my_numbers), 250000)]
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

