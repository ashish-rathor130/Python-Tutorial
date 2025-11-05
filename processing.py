from multiprocessing import Process,Value, Array, Lock, Pool 
import os
import time
from queue import Queue


'Example 1'

# def square_numbers():
#     for i in range(1000):
#         i*i
# if __name__ == "__main__":
#     processes = []
#     num_processes = os.cpu_count()
    
#     # number of CPUs  on the machine . Usually  a good choise  for the number  of processes
    
#     # create process and assign a function for each process
    
#     for i in range(num_processes):
#         process = Process(target=square_numbers)
#         processes.append(process)
    
#     # starts all process
#     for p in processes:
#         p.start()
       
       
#     # wait for all processes to finish
#     # block the main program until these process are finished
#     for process in processes:
#         process.join()  


'Example 2 with shared_values'

# def add_100(number):
#     for i in range(100):
#         time.sleep(0.01)
#         lock.aquire()
#         number.value +=1
#         lock.release()

# if __name__ == "__main__":
#     lock = Lock()
#     shared_number = Value('i',0)
#     print("Number at begining is",shared_number.value)
    
#     p1 = Process(target=add_100,args=(shared_number,lock))
#     p2 = Process(target=add_100,args=(shared_number,lock))
    
#     p1.start()      ##it occur a race condition where two thread modify the same variable
#     p2.start()
    
#     p1.join()
#     p2.join()
    
#     print("Number at ending is",shared_number.value)
    
'Example 3 with arrays'

# def add_100(numbers):
#     for i in range(100):
#         time.sleep(0.01)
#         for i in range(len(numbers)):
#             with lock:
#                 numbers[i] +=1
            
# if __name__ == "__main__":
#     lock = Lock()
#     shared_array =Array('d',[100.0,1.0,200.0])
#     print("Number at begining is",shared_array[:])
    
#     p1 = Process(target=add_100,args=(shared_array,lock))
#     p2 = Process(target=add_100,args=(shared_array,lock))
    
#     p1.start()
#     p2.start()
    
#     p1.join()
#     p2.join()
    
#     print("Number at ending is",shared_array[:])


"Other example here"

# def square(numbers,queue):
#     for i in numbers:
#         queue.put(i*i) 

# def makeNegative(numbers,queue):
#     for i in numbers:
#         queue.put(i*-1)
        

# if __name__ == "__main__":
   
#     q = Queue()
#     number = range(1,6)
    
#     p1 = Process(target=square,args=(number,q))
#     p2 = Process(target=makeNegative,args=(number,q))

#     p1.start()
#     p2.start()
    
#     p1.join()
#     p2.join()
    
#     while not q.empty():
#         print(q.get())
    
#     print("Ending")
    
"""
    Process POOL: A process pool can be used to manage multiple processes it process to object control control a pool of work a process  to shots can be submited check on google....
 
"""
    
def cube(number):
    return number*number*number
    
if __name__ ==  "__main__":
    
    numbers= range(10)
    pool = Pool()
    
    # map , apply, join, close
    # pool.apply(cube,numbers)
    
    pool.close()
    pool.join()
    
    result = pool.map(cube, numbers)
    print(result)
    