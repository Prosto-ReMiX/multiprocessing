import random

def generate_lists_of_random_numbers(a, b, count_of_numbers, count_of_lists):
    numbers = [random.randint(a, b) for _ in range(count_of_numbers)]
    return [
        numbers[i::count_of_lists]
        for i in range(count_of_lists)
    ]

def generate_lists_of_range_numbers(a, b, count_of_lists):
    numbers = list(range(a, b))
    return [ numbers[i::count_of_lists] for i in range(count_of_lists) ]