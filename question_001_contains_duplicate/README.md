# Question 1: Contains Duplicate

**Topic:** Arrays & Hashing | **Difficulty:** Easy | **Used:** Hash set

## Question

Given a list of numbers, return `True` if any number appears more than once.
Return `False` if all the numbers are different.

| Input | Output | Why |
|-------|--------|-----|
| `[1, 2, 3, 3]` | `True` | 3 appears twice |
| `[1, 2, 3, 4]` | `False` | all numbers are different |

## Code

```python
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasshet = set()
        for n in nums:
            if n in hasshet:
                return True
            hasshet.add(n)
        return False
```

## Explanation

Go through the list one number at a time and ask: **have I seen this number before?**

- **Yes:** it is a duplicate, so return `True`.
- **No:** save it in the set and go to the next number.

If the loop ends and nothing was repeated, return `False`.

### Dry run: `[1, 2, 3, 3]`

| n | Set before | Is n in the set? | What happens |
|---|------------|------------------|--------------|
| 1 | empty | No | add 1 |
| 2 | 1 | No | add 2 |
| 3 | 1, 2 | No | add 3 |
| 3 | 1, 2, 3 | Yes | return `True` |

## Line by line

| Line | What it does |
|------|--------------|
| `hasshet = set()` | Makes an empty set to store the numbers we have seen |
| `for n in nums:` | Goes through the numbers one by one |
| `if n in hasshet:` | Checks if we have already seen this number |
| `return True` | We have, so it is a duplicate and we stop here |
| `hasshet.add(n)` | We have not, so we save it for later |
| `return False` | The loop is over and nothing was repeated |

**Two mistakes to avoid:**

- Check first, add after. If you add first, the number will always be found in the set.
- Keep `return False` outside the loop. If it is inside, the code stops after the first number.

## What I used and why

I used a **set** because checking if a number is in a set is very fast, O(1) on average.
In a list, Python has to look at the numbers one by one, which is O(n).

## Complexity

- **Time: O(n)**, because we go through the list once.
- **Space: O(n)**, because if there is no duplicate, all the numbers get stored in the set.

## Other ways

| Way | Time | Space |
|-----|------|-------|
| Compare every pair using two loops | O(n²) | O(1) |
| Sort, then compare neighbours | O(n log n) | depends on the sort |
| **Set (my solution)** | **O(n)** | **O(n)** |

## Remember

"Have I seen this before?" means use a set.
