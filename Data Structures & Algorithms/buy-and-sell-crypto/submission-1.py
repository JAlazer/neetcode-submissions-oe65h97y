class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
        Understand:
            - maxProfit: [list of ints] -> int
            - given list of prices, return the max profit one can make from a buying and selling window
            - note: we can chose to make no transaction, so 0 is acceptable
            examples:
                - [] -> 0
                - [1] -> 0
                - [1, 2] -> 2-1 = 1
                - [2, 1] -> 1-2 = -1 
                - [1, 2, 3] -> 2-1 = 1, 3-1 = 2
                - [2, 1, 3] -> 1-2 = -1, 3-1 = 2
                - [2, 3, 1] -> 3-2 = 1, 1-2 = -1
        Plan:
            init maxProfit <- 0
            left = 0
            right = 1
            while right < len(prices)
                - compare right - left: maxProfit = max(right-left, maxProfit)
                - if right - left < 0: left = right and right+=1
                - else: right += 1
            
            return maxProfit
        '''

        maxProfit = 0

        left = 0
        right = 1

        if len(prices) < 2:
            return maxProfit
        
        while right < len(prices):
            profit = prices[right] - prices[left]

            maxProfit = max(maxProfit, profit)

            if profit < 0:
                left = right

            right += 1

        return maxProfit
