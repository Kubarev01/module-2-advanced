import multiprocessing
import time

def cpu_bound_task():
    print("Процесс начал работу...")
    result = sum(range(100_000_000))
    print(f"Результат: {result}")
    print("Процесс завершил работу.")

if __name__ == "__main__":
    # Создаем процесс
    print("Создаем новый процесс...")
    process = multiprocessing.Process(target=cpu_bound_task)

    # Запускаем процесс
    process.start()
    print("Основной поток продолжает выполнение...")

    
 