import threading

# Number of threads done with their work
threads_done = 0
# Number of threads
n_threads = 8
# Condition variable associated with a lock
condition_variable = threading.Condition()


def thread_exit():
    # Increment the counter atomically to ensure we increment it for each terminating thread
    condition_variable.acquire()

    global threads_done
    threads_done += 1

    if threads_done == n_threads:
        condition_variable.notify()

    condition_variable.release()


def thread_join():
    # The underlying lock must be acquired and released, wrapping the call to the wait method
    condition_variable.acquire()
    while threads_done != n_threads:
        condition_variable.wait()
    condition_variable.release()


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

    thread_join()


if __name__ == "__main__":
    print("Begin of the execution of multi-threaded code")

    wait_for_threads(n_threads=n_threads)

    print("End of the execution of multi-threaded code")
