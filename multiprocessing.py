# from multiprocessing import Process
import os
import time
from threading import Thread

# def square_nums():
#     for i in range(10):
#         i*i
#         time.sleep(0.1)

# processes = []
# num_process = os.cpu_count()

# # Create processes

# for i in range(num_process):
#     p = Process(target=square_nums)
#     processes.append(p)

# # Start processes

# for p in processes:
#     p.start()

# # Join " It waits untill the first process is completed"
# for p in processes:
#     p.join()

"Thread"

def square_nums():
    for i in range(10):
        i*i
        time.sleep(0.1)

threadings = []
num_threads =10

# Create threadings

for i in range(num_threads):
    t = Thread(target=square_nums)
    threadings.append(t)

# Start threadings

for t in threadings:
    t.start()

# Join " It waits untill the first process is completed"
for t in threadings:
    t.join()

print("End Threads...")