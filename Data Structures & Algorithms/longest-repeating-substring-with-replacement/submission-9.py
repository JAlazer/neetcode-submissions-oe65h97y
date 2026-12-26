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
                    - left and right = 0, map {A:1}, (right-left+1) -  max(map.values) <= k; right ++
                    - left=0, right=1, map {A:1, B:1}, (right-left+1) - max(map.values) > k; left++
        '''

        left, right = 0, 0

        windowFreq = {}

        maxCharLength = 0

        windowFreq[s[right]] = 1

        while right < len(s):
            windowSize = right - left + 1

            replacementsNeeded = windowSize - max(windowFreq.values())
            
            if replacementsNeeded <= k:
                maxCharLength = max(maxCharLength, windowSize)
                right += 1

                if right < len(s):
                    if s[right] not in windowFreq:
                        windowFreq[s[right]] = 1
                    else:
                        windowFreq[s[right]] += 1
            else:
                windowFreq[s[left]] -= 1
                left += 1
                
        
        return maxCharLength


            



