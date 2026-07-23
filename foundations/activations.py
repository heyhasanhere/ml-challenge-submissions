# import numpy since we are going to work with numpy array
# import NDArray for type hint
# input: an array
# output: an array
# Problem: Return the output value of a function for each given input

# 1 class: Solution and 
# 2 functions: sigmoid(z) and relu(z)


import numpy as np
from numpy.typing import NDArray

class Solution:
    def sigmoid(self, z:NDArray[np.float64]) -> NDArray[np.float64]:
        # sigmoid function has e^-z
        # potential numerical overflow
        # therefore limit the input for the function
        z_sanitiesd = np.clip(z, -500, 500)
        return np.round( 1 / (1+np.exp(-z_sanitiesd)) , 5)
    
    def relu(self, z:NDArray[np.float64]) -> NDArray[np.float64]:
        return np.maximum(0, z)