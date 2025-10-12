"""
Task 22: Letter Combinations of a Phone Number

Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

Example:
    letter_combinations_of_a_phone_number(digits="23") -> ["ad","ae","af","bd","be","bf","cd","ce","cf"]

Args:
    digits (str): The input digit string (0-indexed)

Returns:
    list[str]: All possible letter combinations
"""

def letter_combinations_of_a_phone_number(digits: str) -> list[str]:
    """
    Letter Combinations of a Phone Number.

    Args:
        digits (str): The input digit string (0-indexed)

    Returns:
        list[str]: All possible letter combinations
    """
    if not digits:
        return []
    
    mapping = {
        '2': 'abc',
        '3': 'def',
        '4': 'ghi',
        '5': 'jkl',
        '6': 'mno',
        '7': 'pqrs',
        '8': 'tuv',
        '9': 'wxyz',
    }

# ========== using backtracking ============ #
    # def backtrack(idx, comb):
    #     if idx == len(digits):
    #         ans.append(comb)
    #         return
        
    #     for letter in mapping[digits[idx]]:
    #         backtrack(idx+1, comb+letter)
    
    # ans = []
    # backtrack(0, "")
    # return ans

# =========== using bfs =================#
    res = ['']
    for dig in digits:
        res = [prefix + ch for prefix in res for ch in mapping[dig]]
    return res
