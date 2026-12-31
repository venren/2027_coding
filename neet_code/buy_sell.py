import math 

class BuySell:

    def __init__(self, input):
        self.input = input


    def execute(self):
        rows = len(self.input)
        sol = [[0] * rows for _ in range(rows)]

        scope = 0
        while scope < len(self.input):
            for i, v in enumerate(self.input):
                if i > scope:
                    sol[scope][i] = max(0, v-self.input[scope])
            scope = scope+1

        
        return max(max(row) for row in sol)

    def execute_v2(self):
        min_price = self.input[0]
        max_profit = math.inf * -1
        for i, v in enumerate(self.input):
            if i == 0:
                continue
            if v - min_price > max_profit:
                max_profit = v - min_price

            if v < min_price:
                min_price = v
        
        return max_profit
        

sol = BuySell([8,3,8,9])            
print("********* first version solution *****************")
result = sol.execute()
print(result)
print("********* second version solution *****************")
result = sol.execute_v2()
print(result)