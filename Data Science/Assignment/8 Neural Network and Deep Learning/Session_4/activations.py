import numpy as np

def sigmoid(x):
    return np.exp(-np.logaddexp(0, -np.asarray(x, dtype=float)))

def sigmoid_derivative(x):
    s = sigmoid(x)
    return s * (1-s)

def tanh_fn(x):
    return np.tanh(x)

def tanh_derivative(x):
    return 1-np.tanh(x)**2

def relu(x):
    return np.maximum(0,x)

def relu_derivative(x):
    return (np.asarray(x)>0).astype(float)
