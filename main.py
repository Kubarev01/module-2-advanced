import time


def read_large_log(file_path):
    with open(file_path, "r") as file:
        for line in file:
            yield line

    
if __name__ == "__main__":
    read_large_log(file_path="example.txt")