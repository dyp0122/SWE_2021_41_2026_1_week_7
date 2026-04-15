from typing import List
def twoSum(nums: List[int], target: int) -> List[int]:
# YOUR ANSWER
    prev_map = {}
    for i, n in enumerate(nums):
        diff = target -n
        if diff in prev_map:
            return [prev_map[diff], i]
        prev_map[n] = i
    return