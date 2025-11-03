import multiprocessing
import time

def cpu_bound_task(x):
    print(f"Процесс #{x} начал работу...")
    result = sum(range(100000000))
    print(f"Результат: {result}")
    print(f"Процесс  #{x} завершил работу.")

if __name__ == "__main__":
    with multiprocessing.Pool(processes=10) as pool:
        pool.map(cpu_bound_task, range(1,11))

    
 