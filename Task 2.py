import os
import shutil
import time
from multiprocessing import Pool, Process
from pathlib import Path

from PIL import Image, ImageOps

def convert_to_gray(path_image, output_path):
    ImageOps.grayscale(Image.open(path_image).convert("RGB")).save(output_path)

def clear_dir(path_dir):
    folder = Path(path_dir)
    if os.path.exists(path_dir):
        for item in folder.iterdir():
            if item.is_file():
                item.unlink()
    pass

if __name__ == "__main__":
    clear_dir("F:/OutputImages/")
    images = os.listdir("F:/Images/")
    output_images = ["F:/OutputImages/" + image for image in images]
    input_images = ["F:/Images/" + image for image in images]
    # processes = []

    with Pool(4) as pool:
        pool.starmap(convert_to_gray, zip(input_images, output_images,))

    # Решение через последовательные процессы
    # for i in range(4):
    #     my_process = Process(target=convert_to_gray, args=(f"F:/Images/{images[i]}", output_images + images[i]))
    #     my_process.start()
    #     processes.append(my_process)
    # for process in processes:
    #     process.join()