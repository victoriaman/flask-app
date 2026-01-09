import threading
import time

def task():
    time.sleep(1)
    print("Done")

threads: list[threading.Thread] = []
for _ in range(3):
    t = threading.Thread(target=task)
    t.start()
    threads.append(t)

for t in threads:
    t.join()