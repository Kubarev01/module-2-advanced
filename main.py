import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Execution time: {round(end_time - start_time,2)} seconds")
        return result
    return wrapper


@timer
def task():
    time.sleep(1)
    
if __name__ == "__main__":
    task()