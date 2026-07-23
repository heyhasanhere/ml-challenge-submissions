import numpy as np
from numpy.typing import NDArray

class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        
        # Softmax Intuition
        # So we know that softmax function turns a set of number into probability
        # in order to have probabilities, we need to:
            # convert the numbers to positive
            # and the sum of the converted numbers will be up to 
                
                # e^x turns any numbers into postive
                # as well as maintain and boosts the difference between the given numbers
            
                # Now if we divide those converted numbers by their sum 
                # we will get value from 0-1
                # because we are basically asking what is the portion of this number among the total of all.
        
        # Now Numerical Stabilisation Concert
            # since e^x is exponential and for large enough x, it can get overflow toinfinity
            # Therefore, we divide e^x by an exponential constant (e^c). Therefore all the values stays same, just scaled down
            # Therefore, final Stabilised equation of softmax becomes:
                # softmax = e^(x-c) / Sum(e^(x-c))

            # The next question is, what should we take as a constant?
                # we will take the maximum of all the values in x
                # and substract that from all the values

        scaled_down_z = z - np.max(z)
        exponentials = np.exp(scaled_down_z)
        sum_of_all_exponentials = np.sum(exponentials)

        return np.round(exponentials / sum_of_all_exponentials, 4)
