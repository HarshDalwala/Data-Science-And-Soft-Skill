import tensorflow as tf
def prepare(images,size=32,to_rgb=True):
 x=tf.cast(images,tf.float32)/255
 if x.shape.rank==3:x=x[...,None]
 x=tf.image.resize(x,(size,size))
 return tf.image.grayscale_to_rgb(x) if to_rgb else x
def reverse(images):return tf.image.rgb_to_grayscale(images)
