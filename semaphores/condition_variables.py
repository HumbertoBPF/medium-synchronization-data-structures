import threading

from semaphores.custom_semaphore import Semaphore

# Number of threads
n_threads = 8
semaphore = Semaphore(value=0)


def thread_exit():
    # Increment the semaphore's counter for each thread concluded
    semaphore.release()


def thread_join():
    # Decrement the semaphore's counter for each thread we want to wait
    semaphore.acquire()


def iterate_and_print(n_loops: int, idx: int):
    """
    Iterates n_loops times. In each iteration, prints a "Thread number i" message, where i is the index of the thread.
    :param n_loops: number of iterations
    :param idx: index of the thread
    """
    for _ in range(n_loops):
        print("Thread number", idx)

    thread_exit()


def wait_for_threads(n_threads: int):
    """
    This function spawns n_threads threads and waits for the conclusion of all of them. Each thread prints "Thread
    number i" where i is the index of the thread.
    :param n_threads: number of threads to be spawned
    """
    threads = []

    for i in range(n_threads):
        threads.append(threading.Thread(target=iterate_and_print, args=(10, i)))

    # Start the execution of the threads
    for thread in threads:
        thread.start()

    for _ in threads:
        thread_join()


if __name__ == "__main__":
    print("Begin of the execution of multi-threaded code")

    wait_for_threads(n_threads=n_threads)

    print("End of the execution of multi-threaded code")
