class Solution:
    def get_minimizer(self, iterations:int, learning_rate:float, init:int) -> float:
        # In a certain function,
        # we take an initial value and calculate what is the final value
        # after certain iterations and with certain learning, we will have a different value of x
        
        x = init
        for i in range(iterations):
            # function: f(x) = x^2
            # derivate: f'(x) = 2x^2
            derivative = 2 * x
            x = x - learning_rate * derivative
        return round(x, 5)