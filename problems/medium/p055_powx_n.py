"""
Task 55: Pow(x, n)

Implement pow(x, n), which calculates x raised to the power n (i.e., x^n).

Example 1:
    Input: x = 2.00000, n = 10
    Output: 1024.00000

Example 2:
    Input: x = 2.10000, n = 3
    Output: 9.26100

Example 3:
    Input: x = 2.00000, n = -2
    Output: 0.25000

Args:
    x (float): Base value
    n (int): Exponent

Returns:
    float: x raised to the power n
"""


def powx_n(x: float, n: int) -> float:
    """
    Pow(x, n).

    Args:
        x (float): Base value
        n (int): Exponent

    Returns:
        float: x raised to the power n
    """
    if n < 0:
        new_n = -1 * n
    else:
        new_n = n

    def util(x, n):
        if n == 0:
            return 1
        if n % 2 == 0:
            ans = util(x * x, n / 2)
        else:
            ans = util(x * x, n // 2)
            ans = ans * x
        return ans

    ans = util(x, new_n)

    if n < 0:
        return 1 / ans
    else:
        return ans
