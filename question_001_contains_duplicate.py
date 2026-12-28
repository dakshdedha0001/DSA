# =============================================================================
# QUESTION 1: CONTAINS DUPLICATE
# =============================================================================
# Topic      : Arrays & Hashing
# Difficulty : Easy
# Technique  : Hash set
#
# -----------------------------------------------------------------------------
# THE QUESTION (short form)
# -----------------------------------------------------------------------------
# Given a list of integers `nums`, return True if any value appears more than
# once. Return False if every value is different.
#
#   nums = [1, 2, 3, 3]  ->  True    (3 appears twice)
#   nums = [1, 2, 3, 4]  ->  False   (all values are different)
#
# -----------------------------------------------------------------------------
# EXPLANATION
# -----------------------------------------------------------------------------
# Walk through the list once. At every number, ask one question:
#
#       "Have I seen this number before?"
#
#   - Yes -> it is a duplicate, so return True immediately.
#   - No  -> remember it, and move to the next number.
#
# If the loop finishes without a "yes", there is no duplicate: return False.
#
# To answer that question quickly, we need a place to store the numbers seen so
# far where searching is fast. That is what a set gives us.
#
# DRY RUN with nums = [1, 2, 3, 3]
#
#   n | hasshet before | n in hasshet? | what happens
#   --+----------------+---------------+-------------------------
#   1 | {}             | No            | add 1 -> {1}
#   2 | {1}            | No            | add 2 -> {1, 2}
#   3 | {1, 2}         | No            | add 3 -> {1, 2, 3}
#   3 | {1, 2, 3}      | Yes           | duplicate -> return True
#
# DRY RUN with nums = [1, 2]
#
#   1 | {}             | No            | add 1 -> {1}
#   2 | {1}            | No            | add 2 -> {1, 2}
#   loop ends, nothing repeated -> return False

# =============================================================================
# CODE
# =============================================================================

from typing import List


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasshet = set()
        for n in nums:
            if n in hasshet:
                return True
            hasshet.add(n)
        return False


# =============================================================================
# LINE BY LINE
# =============================================================================
# from typing import List
#     Lets us write the type hint List[int]. NeetCode already has this import,
#     but the file needs it to run on our own machine.
#
# def hasDuplicate(self, nums: List[int]) -> bool:
#     Takes a list of integers and returns True or False.
#
# hasshet = set()
#     An empty set that will hold every number seen so far.
#     Use set(), not {}: in Python, {} creates an empty dictionary.
#
# for n in nums:
#     Go through the numbers one at a time. We only need the value, not its
#     index, so there is no need for range(len(nums)).
#
# if n in hasshet:
#     Check whether this number was already seen.
#
# return True
#     It was, so we have a duplicate. Returning here stops the loop early, and
#     the rest of the list is never checked.
#
# hasshet.add(n)
#     It was not, so remember it for later.
#     This must come AFTER the check. If we added n first, the check would find
#     the n we had just added and return True for every non-empty list.
#
# return False
#     This is outside the loop, so it runs only when the whole list has been
#     checked. If it were inside the loop, we would stop after the first number.
#
# =============================================================================
# WHAT I USED AND WHY
# =============================================================================
# Used: a hash set (Python's set).
#
# Why a set and not a list?
#     `n in some_list` compares with the elements one by one: O(n).
#     `n in some_set` uses the hash of n to jump to where it would be stored:
#     O(1) on average.
#     We do this check for every number, so a list would make it O(n^2) in total.
#
# Why a set and not a dictionary?
#     A dictionary stores key -> value. Here we only need to know whether the
#     number was seen, so there is no value to store.
#
# =============================================================================
# COMPLEXITY
# =============================================================================
# Time : O(n)
#     One loop over n numbers. Each one costs one lookup and at most one add,
#     and both are O(1) on average.
#     Best case is O(1), when the first two numbers are the same.
#
# Space: O(n)
#     If there is no duplicate, all n numbers end up in the set.
#
# =============================================================================
# OTHER WAYS TO SOLVE IT
# =============================================================================
#   Approach                      | Time       | Space
#   ------------------------------+------------+------------------------------
#   Compare every pair (2 loops)  | O(n^2)     | O(1)
#   Sort, then compare neighbours | O(n log n) | Depends on the sort
#   Hash set (this solution)      | O(n)       | O(n)
#
#   One-line version: return len(set(nums)) != len(nums)
#     Also O(n), but it always builds the full set. This solution can stop at
#     the first duplicate.
#
# =============================================================================
# REMEMBER THIS
# =============================================================================
# "Have I seen this before?" -> think of a hash set.
# Check first, add after.

# =============================================================================
# TEST CASES
# =============================================================================
# Run with: python3 question_001_contains_duplicate.py

if __name__ == "__main__":
    # (name, nums, expected)
    test_cases = [
        ("duplicate at the end", [1, 2, 3, 3], True),
        ("all different", [1, 2, 3, 4], False),
        ("duplicates far apart", [7, 1, 2, 3, 7], True),
        ("duplicate at the start", [5, 5, 1, 2], True),
        ("many duplicates", [1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ("empty list", [], False),
        ("single element", [1], False),
        ("two same elements", [2, 2], True),
        ("negative duplicates", [-1, -2, -1], True),
        ("same digits, different sign", [-1, 1], False),
        ("zero repeated", [0, 4, 0], True),
        ("large list, no duplicate", list(range(100_000)), False),
        ("large list, duplicate at the end", list(range(100_000)) + [0], True),
    ]

    solution = Solution()
    passed = 0

    for name, nums, expected in test_cases:
        result = solution.hasDuplicate(nums)
        if result == expected:
            passed += 1
            print(f"PASS  {name}")
        else:
            print(f"FAIL  {name}: expected {expected}, got {result}")

    print(f"\n{passed}/{len(test_cases)} test cases passed")

    # Exit with an error if any test case failed.
    if passed != len(test_cases):
        raise SystemExit(1)
