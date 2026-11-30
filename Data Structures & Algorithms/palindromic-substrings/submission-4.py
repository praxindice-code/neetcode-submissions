class Solution:
    def countSubstrings(self, s: str) -> int:
        # Transform "abc" -> "^#a#b#c#$"
        t = "^#" + "#".join(s) + "#$"
        n = len(t)
        P = [0] * n
        C = R = 0

        for i in range(1, n - 1):
            mirror = 2 * C - i
            if i < R:
                P[i] = min(R - i, P[mirror])

            # Expand only beyond the known boundary R
            while t[i + 1 + P[i]] == t[i - 1 - P[i]]:
                P[i] += 1

            # Update rightmost palindrome boundary
            if i + P[i] > R:
                C, R = i, i + P[i]

        return sum((r + 1) // 2 for r in P)
