import numpy as np
from advanced_activations import softmax, leaky_relu

def test_softmax():
    p = softmax([1000,1001,1002])
    assert not np.isnan(p).any()
    assert np.isclose(p.sum(),1)

def test_leaky_relu():
    assert np.isclose(leaky_relu(-10),-0.1)

if __name__ == '__main__':
    test_softmax()
    test_leaky_relu()
    print('All advanced activation tests passed.')
