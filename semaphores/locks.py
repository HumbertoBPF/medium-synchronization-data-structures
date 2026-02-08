import threading

from semaphores.custom_semaphore import Semaphore

semaphore = Semaphore()
shared_counter = 0


def increment_counter(n: int):
    semaphore.acquire()

    global shared_counter
    for _ in range(n):
        shared_counter += 1

    semaphore.release()


def wait_for_threads(n_threads: int):
    """
    This function spawns n_threads threads and waits for the conclusion of all of them. Each thread prints "Thread
    number i" where i is the index of the thread.
    :param n_threads: number of threads to be spawned
    """
    threads = []

    for i in range(n_threads):
        threads.append(threading.Thread(target=increment_counter, args=(1000000,)))

    # Start the execution of the threads
    for thread in threads:
        thread.start()

    # Wait for the conclusion of all of them
    for thread in threads:
        thread.join()


if __name__ == "__main__":
    wait_for_threads(n_threads=2)
    print("Final value for the shared counter =", shared_counter)
