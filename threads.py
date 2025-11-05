# from threading import Thread,Lock
# import time 

# database_value = 0

# def increaseValue(lock):
#    global database_value
   
# #    lock.acquire()
# #    local_value = database_value
# #    #processing 
# #    local_value +=1 
# #    time.sleep(0.1)
   
# #    database_value = local_value
# #    lock.release()
 
#     #"USE CONTEXT MANAGER"
#    with lock:
#        local_copy = database_value
#        #processing
#        local_copy +=1
#        time.sleep(0.1)
#        database_value = local_copy
    
# if __name__ == "__main__":
    
#     lock = Lock()
#     print("start value ",database_value)

#     thread1 = Thread(target=increaseValue , args = (lock,))
#     thread2 = Thread(target=increaseValue, args = (lock,))

#     thread1.start()
#     thread2.start()
    
#     thread1.join()
#     thread2.join()
    
#     print(database_value)
#     print("End...")
    
"QUEUE"

from queue import Queue
from threading import Thread, Lock, current_thread
import time

# if __name__ == "__main__":
#     q = Queue()
    
#     q.put(1)    
#     q.put(2)    
#     q.put(3)    
    
#     # -> 3 2 1 -->
    
#     first = q.get()
#     print(first)
    
#     q.task_done()
#     q.join()    # it block the main threads until all the key elements processed 
    
#     print(q.empty()) # print true if empty otherwise false 
    
#     print("End...")


def worker(q,lock):
    while True:
        value = q.get()
        # processing
        print(f"in {current_thread().name} got {value} ")
        q.task_done()
        
        '''if don't use the daemon'''
        # if ...:
        #     break 
        
if __name__ == "__main__":
    q = Queue()
    
    num_threads = 10
    # creating threads
    
    for i in range(num_threads):
        thread = Thread(target=worker,args=(q,Lock))
        thread.daemon = True  # it is the background thread which dies when the main thread dies (default = false)
        
        thread.start()
    
    for i in range(1,21):
        q.put(i)
    q.join() # wait until the stores the all key values
    
    print("End...")