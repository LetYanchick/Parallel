import multiprocessing
import time

def waiter(orders):
    while True:
        try:
            order = orders.get_nowait()
            time.sleep(0.1)
            time.sleep(0.3)
        except:
            break

def run_mp():
    orders = multiprocessing.Queue()

    for i in range(6):
        orders.put(i)

    processes = []
    for _ in range(3):
        p = multiprocessing.Process(target=waiter, args=(orders,))
        p.start()
        processes.append(p)

    for p in processes:
        p.join()


if __name__ == "__main__":
    runs = 5
    total = 0

    for _ in range(runs):
        start = time.perf_counter()
        run_mp()
        end = time.perf_counter()
        total += (end - start)

    print(f"Multiprocessing avg: {total / runs:.4f} sec")