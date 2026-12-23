class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        Understand:
            - trap: [list of ints] -> int
            - given a list of heights, return the total number of cells that can be occupied by cells
            - ex 1:
                i = 0: 
                    - leftMaxHeight = max(height[0:i]) = 0
                    - rightMaxHeight = max(height[i:]) = 3
                    - min(leftMaxHeight, rightMaxHeight) = 0
                    - waterAccrued = 0 - height[i]
                    - if waterAccrued > 0:
                        - totalWater += waterAccrued
        '''
        
        totalWater = 0
        premax = []
        postmax = []
        
        premax.append(height[0])
        for i in range(1, len(height)):
            premax.append(max(premax[-1], height[i-1]))
            '''
            i = 1:
                - premax = [0]
                - height[0] = 0
                - max(premax[-1]. height[0]) = 0
                - premax = [0, 0]
            i = 2:
                - premax = [0, 0]
                - height[2-1=1] = 2
                - max = 2
                - premax = [0, 0, 2]
            .
            .
            .
            i = len(height)-1:
                - premax = [0, 0, 2, 2, 3, 3, 3, 3, 3, 3]
            '''
        
        postmax.append(height[-1])
        for i in range(len(height)-2, -1, -1):
            postmax.append(max(postmax[-1], height[i+1]))
            '''
            i = 8:
                - postmax = [1]
                - max(1, 1) = 1
                - postmax = [1, 1]
            i = 7:
                - postmax = [1, 1]
                - max(1, 2) = 2
                - postmax = [1, 1, 2]
            .
            .
            .
            i = 0:
                - postmax = [1, 1, 2, 3, 3, 3, 3, 3, 3, 3]
            '''
        
        postmax.reverse()

        for i in range(len(height)):
            rightMaxHeight = postmax[i]
            leftMaxHeight = premax[i]

            waterAccrued = min(leftMaxHeight, rightMaxHeight) - height[i]
            if waterAccrued > 0:
                totalWater += waterAccrued
        
        
        return totalWater
        