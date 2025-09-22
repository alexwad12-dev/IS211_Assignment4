import time
import random


def get_me_random_list(n):
    """Generate list of n elements in random order

    :params: n: Number of elements in the list
    :returns: A list with n elements in random order
    """
    a_list = list(range(n))
    random.shuffle(a_list)
    return a_list


def sequential_search(a_list, item):
    pos = 0
    found = False

    while pos < len(a_list) and not found:
        if a_list[pos] == item:
            found = True
        else:
            pos = pos + 1

    return found


def ordered_sequential_search(a_list, item):
    pos = 0
    found = False
    stop = False
    while pos < len(a_list) and not found and not stop:
        if a_list[pos] == item:
            found = True
        else:
            if a_list[pos] > item:
                stop = True
            else:
                pos = pos + 1

    return found


def binary_search_iterative(a_list, item):
    first = 0
    last = len(a_list) - 1
    found = False
    while first <= last and not found:
        midpoint = (first + last) // 2
        if a_list[midpoint] == item:
            found = True
        else:
            if item < a_list[midpoint]:
                last = midpoint - 1
            else:
                first = midpoint + 1

    return found


def binary_search_recursive(a_list, item):
    if len(a_list) == 0:
        return False
    else:
        midpoint = len(a_list) // 2
        if a_list[midpoint] == item:
            return True
        else:
            if item < a_list[midpoint]:
                return binary_search_recursive(a_list[:midpoint], item)
            else:
                return binary_search_recursive(a_list[midpoint + 1:], item)


# Benchmarks

def benchmark_searches():
    sizes = [500, 1000, 5000]
    num_lists = 100
    target = 99999999  # worst-case: not in list

    for the_size in sizes:
        # track totals
        seq_time = 0
        ord_seq_time = 0
        bin_iter_time = 0
        bin_rec_time = 0

        for _ in range(num_lists):
            mylist = get_me_random_list(the_size)

            # Sequential Search (no need to sort)
            start = time.time()
            sequential_search(mylist, target)
            seq_time += time.time() - start

            # Ordered Sequential Search
            mylist.sort()
            start = time.time()
            ordered_sequential_search(mylist, target)
            ord_seq_time += time.time() - start

            # Binary Search Iterative
            start = time.time()
            binary_search_iterative(mylist, target)
            bin_iter_time += time.time() - start

            # Binary Search Recursive
            start = time.time()
            binary_search_recursive(mylist, target)
            bin_rec_time += time.time() - start

        # print averages
        print(f"\nList size: {the_size}")
        print(f"Sequential Search took        {seq_time / num_lists:10.7f} seconds to run, on average")
        print(f"Ordered Sequential Search took {ord_seq_time / num_lists:10.7f} seconds to run, on average")
        print(f"Binary Search Iterative took   {bin_iter_time / num_lists:10.7f} seconds to run, on average")
        print(f"Binary Search Recursive took   {bin_rec_time / num_lists:10.7f} seconds to run, on average")


if __name__ == "__main__":
    benchmark_searches()
