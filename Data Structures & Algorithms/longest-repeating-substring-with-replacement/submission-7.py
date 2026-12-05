class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqs = collections.defaultdict(int)

        l, r = 0, 0

        longest = 0
        while r < len(s):
            freqs[s[r]] += 1
            length = r - l + 1
            while l < r and length > (max(freqs.values()) + k):
                freqs[s[l]] -= 1
                l += 1
                length = r - l + 1
            longest = max(length, longest)
            r += 1

        return longest

        # B - 1