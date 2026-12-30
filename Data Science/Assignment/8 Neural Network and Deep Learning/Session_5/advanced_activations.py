import numpy as np
from math import erf

def leaky_relu(x, alpha=0.01):
    x = np.asarray(x)
    return np.where(x >= 0, x, alpha*x)

def prelu(x, a):
    return leaky_relu(x, a)

def softmax(z):
    z = np.asarray(z, dtype=float)
    e = np.exp(z - np.max(z, axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)

def hard_sigmoid(x):
    return np.clip(0.2*np.asarray(x)+0.5, 0, 1)

def gelu(x):
    x = np.asarray(x, dtype=float)
    return 0.5*x*(1+np.vectorize(erf, otypes=[float])(x/np.sqrt(2)))
