import numpy as np
def mse(y,p): return np.mean((np.asarray(y)-p)**2)
def mae(y,p): return np.mean(np.abs(np.asarray(y)-p))
def binary_cross_entropy(y,p):
    p=np.clip(p,1e-12,1-1e-12); y=np.asarray(y); return -np.mean(y*np.log(p)+(1-y)*np.log(1-p))
def categorical_cross_entropy(y,p):
    p=np.clip(p,1e-12,1-1e-12); return -np.mean(np.sum(y*np.log(p),axis=1))
