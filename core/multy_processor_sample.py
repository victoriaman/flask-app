import multiprocessing
import time

def cpu_task(n):
    print(f"n: {n}")
    s = 0
    for i in range(n):
        s += i
    return s

if __name__== "__main__":
    start = time.time()

    with multiprocessing.Pool(4) as p:
        p.map(cpu_task, [10_000_000] * 5)

    print("Time: ", time.time() - start)