from collections import deque
import time

def record_hit(queue, window_size=300, timestamp=None):
    if timestamp is None:
        timestamp = time.time()
    queue.append(timestamp)
    limit = timestamp - window_size
    if queue and queue[0] < limit:
        queue.popleft()
        
def get_hits(queue, window_size=300, current_time=None):
    if current_time is None:
        current_time = time.time()
    limit = current_time - window_size
    while queue and queue[0] < limit:
        queue.popleft()
    return len(queue)

if __name__ == "__main__":
    my_queue = deque()
    window = 300 

    record_hit(my_queue, window_size=window, timestamp=100)
    record_hit(my_queue, window_size=window, timestamp=140)
    record_hit(my_queue, window_size=window, timestamp=300)
    
    print(f'So hit tai s=300: {get_hits(my_queue, window_size=window, current_time=300)}') 
    record_hit(my_queue, window_size=window, timestamp=350)
    print(f'So hit tai s=420: {get_hits(my_queue, window_size=window, current_time=420)}')