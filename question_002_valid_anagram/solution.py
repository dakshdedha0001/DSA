# Question 2: Valid Anagram
# Return True if both strings have the same letters the same number of times,
# otherwise return False.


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


# Test cases
s = Solution()

print(s.isAnagram("racecar", "carrace"))  # True
print(s.isAnagram("jar", "jam"))          # False
print(s.isAnagram("listen", "silent"))    # True
print(s.isAnagram("aab", "abb"))          # False
print(s.isAnagram("ab", "abc"))           # False
