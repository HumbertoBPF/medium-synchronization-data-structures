import threading


def iterate_and_print(n_loops: int, idx: int):
    """
    Iterates n_loops times. In each iteration, prints a "Thread number i" message, where i is the index of the thread.
    :param n_loops: number of iterations
    :param idx: index of the thread
    """
    for _ in range(n_loops):
        print("Thread number", idx)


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

    # Wait for the conclusion of all of them
    for thread in threads:
        thread.join()


if __name__ == "__main__":
    print("Begin of the execution of multi-threaded code")

    wait_for_threads(n_threads=8)

    print("End of the execution of multi-threaded code")
