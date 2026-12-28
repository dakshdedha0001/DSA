# Question 1: Contains Duplicate
# Return True if any number appears more than once, otherwise return False.

from typing import List


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasshet = set()
        for n in nums:
            if n in hasshet:
                return True
            hasshet.add(n)
        return False


# Test cases
s = Solution()

print(s.hasDuplicate([1, 2, 3, 3]))  # True
print(s.hasDuplicate([1, 2, 3, 4]))  # False
print(s.hasDuplicate([7, 1, 2, 7]))  # True
print(s.hasDuplicate([5]))           # False
print(s.hasDuplicate([]))            # False
