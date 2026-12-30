import numpy as np
from losses import *
from sklearn.metrics import mean_squared_error,mean_absolute_error,log_loss
rng=np.random.RandomState(42); y=rng.rand(50); p=rng.rand(50)
assert abs(mse(y,p)-mean_squared_error(y,p))<1e-6
assert abs(mae(y,p)-mean_absolute_error(y,p))<1e-6
y=rng.randint(0,2,50); assert abs(binary_cross_entropy(y,p)-log_loss(y,p))<1e-6
y=rng.randint(0,3,50); p=rng.rand(50,3); p/=p.sum(1,keepdims=True)
assert abs(categorical_cross_entropy(np.eye(3)[y],p)-log_loss(y,p,labels=[0,1,2]))<1e-6
print('All four loss tests passed')
