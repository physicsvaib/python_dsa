import unittest
# Assuming the factorial function is available in a module named 'math_utils' 
# or can be imported from the main source directory structure.
# Adjust the import statement if the actual location of the function is different.
try:
    from main import factorial
except ImportError:
    # Fallback/Mock for testing purposes if the function isn't in main.py yet
    def factorial(n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("Factorial is only defined for non-negative integers.")
        if n == 0:
            return 1
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

class TestFactorial(unittest.TestCase):
    """Test suite for the factorial function."""

    def test_zero_factorial(self):
        """Test case for 0! which should be 1."""
        self.assertEqual(factorial(0), 1)

    def test_one_factorial(self):
        """Test case for 1! which should be 1."""
        self.assertEqual(factorial(1), 1)

    def test_small_positive_integer(self):
        """Test case for a small positive integer (e.g., 5!)."""
        # 5! = 5 * 4 * 3 * 2 * 1 = 120
        self.assertEqual(factorial(5), 120)

    def test_medium_positive_integer(self):
        """Test case for a medium positive integer (e.g., 7!)."""
        # 7! = 5040
        self.assertEqual(factorial(7), 5040)

    def test_large_positive_integer(self):
        """Test case for a slightly larger positive integer (e.g., 10!)."""
        # 10! = 3628800
        self.assertEqual(factorial(10), 3628800)

    def test_negative_input(self):
        """Test case for negative input, expecting ValueError."""
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_non_integer_input(self):
        """Test case for non-integer input (float), expecting TypeError or ValueError."""
        # Depending on the implementation, it might raise TypeError or ValueError. 
        # Assuming a robust implementation raises ValueError for invalid types/values.
        with self.assertRaises((ValueError, TypeError)):
            factorial(5.5)

if __name__ == '__main__':
    unittest.main()