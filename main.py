import multiprocessing
import time

def producer(queue):
    for i in range(5):
        print(f"Производитель: отправляю {i}")
        queue.put(i)
        time.sleep(1)

    queue.put(None)  


def consumer(queue):
    while True:
        item = queue.get()
        if item is None:  
            break
        print(f"Потребитель: получил {item}")


if __name__ == "__main__":
    q = multiprocessing.Queue()

    p1 = multiprocessing.Process(target=producer, args=(q,))
    p2 = multiprocessing.Process(target=consumer, args=(q,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Обмен данными завершён.")