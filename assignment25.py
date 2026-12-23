import time

def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("Time:", end-start)
    return wrapper

@timer
def hello():
    print("Hello Python")

hello()