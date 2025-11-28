"""
Task 49: Best Time to Buy and Sell Stock II

Given an array prices, return the maximum profit you can achieve. You may complete as many transactions as you like (buy one and sell one share multiple times).

Example:
    best_time_to_buy_and_sell_stock_ii(prices=[7,1,5,3,6,4]) -> 7
    best_time_to_buy_and_sell_stock_ii(prices=[1,2,3,4,5]) -> 4

Args:
    prices (list[int]): List of prices (0-indexed)

Returns:
    int: Maximum profit
"""


def best_time_to_buy_and_sell_stock_ii(prices: list[int]) -> int:
    """
    Best Time to Buy and Sell Stock II.

    Args:
        prices (list[int]): List of prices (0-indexed)

    Returns:
        int: Maximum profit
    """
    ans = 0
    buy_price = prices[0]
    for curr_price in prices:
        if curr_price > buy_price:
            ans += curr_price - buy_price
        buy_price = curr_price
    return ans
