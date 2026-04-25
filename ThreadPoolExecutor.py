from concurrent.futures import ThreadPoolExecutor
import time
import queue

def run_pool():
    orders = queue.Queue()

    def client(i):
        orders.put(i)

    def chef(order):
        time.sleep(0.3)

    def waiter():
        while True:
            try:
                order = orders.get_nowait()
                time.sleep(0.1)
                chef(order)
            except:
                break

    for i in range(6):
        client(i)

    with ThreadPoolExecutor(max_workers=3) as executor:
        list(executor.map(lambda _: waiter(), range(3)))


def measure():
    runs = 5
    total = 0

    for _ in range(runs):
        start = time.perf_counter()
        run_pool()
        end = time.perf_counter()
        total += (end - start)

    print(f"ThreadPool avg: {total / runs:.4f} sec")


measure()