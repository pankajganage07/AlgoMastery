"""
Task 10: 3Sum

Given nums, return all unique triplets [nums[i], nums[j], nums[k]] such that they sum to zero (0-indexed).

Example:
    three_sum(nums=[-1,0,1,2,-1,-4]) -> [[-1,-1,2],[-1,0,1]]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    list[list[int]]: List of triplets that sum to zero
"""

def three_sum(nums: list[int]) -> list[list[int]]:
    """
    3Sum.

    Args:
        nums (list[int]): List of integers (0-indexed)

    Returns:
        list[list[int]]: List of triplets that sum to zero
    """
    nums.sort()
    ans = []
    for x in range(len(nums)):
        # skip duplicate first elements
        if x > 0 and nums[x] == nums[x-1]:
            continue

        req = -nums[x]
        i, j = x+1, len(nums)-1

        while(i<j):
            sumi = nums[i] + nums[j]
            if sumi < req:
                # try and increase the sumi
                i += 1
            elif sumi > req:
                # try and reduce the sumi
                j -= 1
            else:
                temp = [nums[x], nums[i], nums[j]]
                ans.append(temp)
                i+=1
                j-=1

                # skip duplicated for i and j
                while i<j and nums[i] == nums[i-1]:
                    i+=1
                while i<j and nums[j] == nums[j+1]:
                    j-=1
    return ans
