# https://leetcode.com/problems/two-sum/

from collections import Counter

class TwoSum:
    def __init__(self, arr: list[int], target: int):
        self.input_arr = arr
        self.target = target


    def execute(self):
        ind_map = {}
        for i in range(len(self.input_arr)):
            if self.input_arr[i] in ind_map:
                ind_map[self.input_arr[i]].append(i)
            else:
                ind_map[self.input_arr[i]] = [i]

        for k, v in ind_map.items():
            temp = self.target - k
            index = ind_map[k].pop(0)
            if temp in ind_map:
                return(index, ind_map[temp].pop(0))
            ind_map[k].append(index)

        return (-1,-1)


sol = TwoSum([1,2,3,4],7)            
result = sol.execute()
print(result)
