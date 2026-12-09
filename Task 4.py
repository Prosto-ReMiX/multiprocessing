from multiprocessing import Queue, Process

def task(inputs:Queue, outputs: Queue):
    while True:
        number = inputs.get()
        if number is None: break
        outputs.put(number ** 2)

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    inputs = Queue()
    outputs = Queue()
    processes = []
    count_processes = int(input())

    # создание процессов, добавление в список, запуск
    for _ in range(count_processes):
        process = Process(target=task, args=(inputs, outputs))
        processes.append(process)
    # заполнение очереди
    for number in numbers:
        inputs.put(number)
    # важный момент! добавление n-маркеров завершения работы каждого из n-процессов
    for _ in range(len(processes)):
        inputs.put(None)
    for process in processes:
        process.start()
    # ожидание завершения
    for process in processes:
        process.join()

    for i in numbers:
        print(f"{i}: {outputs.get()}")