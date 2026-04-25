import threading
import time
import queue

def run_threading():
    orders = queue.Queue()

    def client(i):
        orders.put(i)

    def chef(order):
        time.sleep(0.3)

    def waiter():
        while True:
            try:
                order = orders.get(timeout=1)
                time.sleep(0.1)
                chef(order)
                orders.task_done()
            except queue.Empty:
                break

    threads = []

    for i in range(6):
        t = threading.Thread(target=client, args=(i,))
        t.start()
        threads.append(t)

    for i in range(3):
        t = threading.Thread(target=waiter)
        t.start()
        threads.append(t)

    orders.join()

    for t in threads:
        t.join()


def measure():
    runs = 5
    total = 0

    for _ in range(runs):
        start = time.perf_counter()
        run_threading()
        end = time.perf_counter()
        total += (end - start)

    print(f"Threading avg: {total / runs:.4f} sec")


measure()