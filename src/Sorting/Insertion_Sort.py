import unittest

from typing import List

def InsertionSort(arr: List) -> List:
    for i in range(1, len(arr)):
        j = i-1
        key = arr[i]
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j-=1
        arr[j+1] = key
    return arr


print([x for x in range(10, -1, -1)])
arr = [5,2,4,21]
sorted_arr = InsertionSort(arr)
print(sorted_arr)



class Test_InsertionSort(unittest.TestCase):
    def test_when_given_nothing_returns_nothing(self):
        arr = []
        sorted_arr = InsertionSort(arr)
        self.assertEqual(len(sorted_arr), 0)

    def test_when_given_one_num_return_that(self):
        arr = [1]
        sorted_arr = InsertionSort(arr)
        self.assertEqual(arr, sorted_arr)

    def test_when_given_sorted_array_returns_that(self):
        arr = [1,2,3,4]
        sorted_arr = InsertionSort(arr)
        self.assertEqual(arr, sorted_arr)

    def test_when_simple_unsorted_data_is_passed_gets_sorted(self):
        arr = [227,5,42,2,4,21]
        sorted_arr = InsertionSort(arr)
        self.assertEqual(sorted_arr, [2,4,5,21,42,227])


if __name__ == "__main__":
    unittest.main()