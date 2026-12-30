import numpy as np
from activations import *

def test_derivatives():
    x=np.array([-3,-1.5,-0.5,0.5,1,2,3])
    h=1e-5
    for f,d in [(sigmoid,sigmoid_derivative),(tanh_fn,tanh_derivative),(relu,relu_derivative)]:
        numerical=(f(x+h)-f(x-h))/(2*h)
        error=np.max(np.abs(numerical-d(x)))
        assert error <= 1e-6, (f.__name__,error)
        print(f'{f.__name__}: PASS, maximum error = {error:.3e}')

if __name__=='__main__':
    test_derivatives()
