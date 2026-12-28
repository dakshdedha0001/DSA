# Question 2: Valid Anagram

**Topic:** Arrays & Hashing | **Difficulty:** Easy | **Used:** Hash map (dictionary)

## Question

Given two strings `s` and `t`, return `True` if they are anagrams of each other,
otherwise return `False`.

An anagram has the **same letters, the same number of times**. Only the order can be different.

| Input | Output | Why |
|-------|--------|-----|
| `s = "racecar"`, `t = "carrace"` | `True` | same letters, different order |
| `s = "jar"`, `t = "jam"` | `False` | `r` is not in `jam` |

## Code

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        countS , countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        for c in countS:
            if countS != countT:
                return False
        return True
```

## Explanation

Count how many times each letter comes in both strings, then compare the counts.

1. If the lengths are different, they can never be anagrams, so return `False`.
2. Make one dictionary for each string: letter -> how many times it came.
3. If both dictionaries are the same, return `True`. If not, return `False`.

### Dry run: `s = "aab"`, `t = "abb"`

| i | s[i] | countS | t[i] | countT |
|---|------|--------|------|--------|
| 0 | a | `{a: 1}` | a | `{a: 1}` |
| 1 | a | `{a: 2}` | b | `{a: 1, b: 1}` |
| 2 | b | `{a: 2, b: 1}` | b | `{a: 1, b: 2}` |

`{a: 2, b: 1}` and `{a: 1, b: 2}` are different, so return `False`.

## Line by line

| Line | What it does |
|------|--------------|
| `if len(s) != len(t):` | Different lengths can not be anagrams, so return `False` |
| `countS , countT = {}, {}` | Makes two empty dictionaries, one for each string |
| `for i in range(len(s)):` | Both strings have the same length, so one loop works for both |
| `countS[s[i]] = 1 + countS.get(s[i], 0)` | Adds 1 to the count of this letter of `s` |
| `countT[t[i]] = 1 + countT.get(t[i], 0)` | Does the same for `t` |
| `if countS != countT:` | Checks if the counts are different, and if so returns `False` |
| `return True` | The counts are the same, so it is an anagram |

**What does `.get(s[i], 0)` do?** It gives the old count of the letter. If the letter is not in
the dictionary yet, it gives `0`. Writing `countS[s[i]]` for a new letter would give a `KeyError`.

**The last loop is not really needed.** `countS != countT` already compares the full dictionaries,
so checking it once is enough. The last loop and `return True` can be written in one line:

```python
return countS == countT
```

## What I used and why

I used a **dictionary** because I need to store a count with every letter.
A set only tells if a letter is there, not how many times. With a set, `"aab"` and `"abb"`
would look the same.

## Complexity

- **Time: O(n)**, because we go through the strings once. Comparing the dictionaries is small
  work, as there are at most 26 lowercase letters.
- **Space: O(1)**, because each dictionary can have at most 26 letters, no matter how long the
  strings are.

## Other ways

| Way | Time | Space |
|-----|------|-------|
| Sort both and compare: `sorted(s) == sorted(t)` | O(n log n) | O(n) |
| **Count with dictionaries (my solution)** | **O(n)** | **O(1)** |

## Remember

"Same letters, same number of times" means count with a dictionary.
