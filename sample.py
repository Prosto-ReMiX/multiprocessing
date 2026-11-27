from multiprocessing import Process, Queue


# возводим числа в куб
def cubes(numbers, queue):
    for num in numbers:
        queue.put(num ** 3)  # Отправляем данные в очередь


if __name__ == "__main__":
    numbers_list = [1, 2, 3]
    data_queue = Queue()

    # Передаем очередь как аргумент в процесс
    proc = Process(target=cubes, args=(numbers_list, data_queue))
    proc.start()
    proc.join()

    # Извлекаем данные из очереди в главном процессе
    while not data_queue.empty():
        print(f"Получено из процесса cubes: {data_queue.get()}")