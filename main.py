"""
Given a string s, return true if it is a palindrome, otherwise return false.

A palindrome is a string that reads the same forward and backward. It is also case-insensitive and ignores all non-alphanumeric characters.

Note: Alphanumeric characters consist of letters (A-Z, a-z) and numbers (0-9).

Example 1:

Input: s = "Was it a car or a cat I saw?"

Output: true
Explanation: After considering only alphanumerical characters we have "wasitacaroracatisaw", which is a palindrome.

Example 2:

Input: s = "tab a cat"

Output: false
Explanation: "tabacat" is not a palindrome.

Constraints:

1 <= s.length <= 1000
s is made up of only printable ASCII characters.

"""

# Another solution to LeetCode 125: Valid Palindrome
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Initialize two pointers using tuple unpacking.
        # 'l' (left) starts at index 0, the beginning of the string.
        # 'r' (right) starts at the last valid index (len(s) - 1).
        l, r = 0, len(s) - 1

        # Main loop: continue as long as the two pointers haven't crossed or met.
        # Once l >= r, we've checked all valid character pairs, confirming a palindrome.
        while l < r:

            # Inner loop: advance the left pointer past any non-alphanumeric characters.
            # self.alphaNum(s[l]) returns True if s[l] is a letter or digit.
            # 'not' negates it, so this loop runs while s[l] is invalid (space, punctuation, etc.).
            # The condition 'l < r' prevents the pointer from crossing the right pointer.
            while l < r and not self.alphaNum(s[l]):
                l += 1

            # Inner loop: retreat the right pointer past any non-alphanumeric characters.
            # Same logic as above, but moving from right to left.
            
            while l < r and not self.alphaNum(s[r]):
                r -= 1

            # Both s[l] and s[r] are now alphanumeric (or pointers have crossed).
            # Compare them case-insensitively by converting both to lowercase.
            if s[l].lower() != s[r].lower():
                # If the characters don't match, the string is NOT a palindrome.
                # Return False immediately — no need to check further.
                return False

            # The characters matched. Move both pointers toward the center
            # using tuple unpacking for concise simultaneous assignment.
            # l moves right, r moves left, preparing to check the next pair.
            l, r = l + 1, r - 1

        # The loop completed without finding any mismatch.
        # All valid character pairs matched symmetrically — the string is a palindrome.
        return True

    # ------------------------------------------------------------------
    # HELPER METHOD: Custom alphanumeric check using ASCII/Unicode values.
    # This avoids Python's built-in .isalnum() to demonstrate manual character checking.
    # ------------------------------------------------------------------
    def alphaNum(self, c):
        # ord(c) returns the integer Unicode code point of character c.
        # We check if c falls within the ASCII ranges for:
        #   - Uppercase letters: 'A' (65) to 'Z' (90)
        #   - Lowercase letters: 'a' (97) to 'z' (122)
        #   - Digits: '0' (48) to '9' (57)
        # The 'or' operator ensures any one of these conditions being True returns True.
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))
