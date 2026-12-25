class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        Understand:
            - characterReplacement: [string] [int] -> [int]
            - given string of uppercase chars, and an int k replacments of each english character, return the length of the longest substring which has only one distinct character
            - exs:
                - s="", k = n -> 0
                - s="A", k = n -> 1
                - s="AA", k = n -> 2:
                    - map: {A: 2}; if max(map.values) == len(s) -> 2
                - s="AB", k = 0 -> 1:
                    - left = 0, right = 0; left == right: right++, map:{A: 1}
                    - left = 0, right = 1; left != right:  
        '''
        res = 0
        charSet = set(s)

        for c in charSet:
            count = l = 0
            for r in range(len(s)):
                if s[r] == c:
                    count += 1

                while (r - l + 1) - count > k:
                    if s[l] == c:
                        count -= 1
                    l += 1

                res = max(res, r - l + 1)
        return res

