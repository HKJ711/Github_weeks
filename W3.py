import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9])
b = np.array([[1,2,3],[4,5,6],[7,8,9]])
#数组的属性
print(a.ndim)
print(b.ndim)
print(a.shape)
print(b.shape)
print(a.dtype)
a = a.astype(float)
print(a)

#常用特殊数组的创建
c = np.zeros((2,3))
'''
[[0. 0. 0.]
 [0. 0. 0.]]
'''
d = np.ones((4,2))
'''
[[1. 1.]
 [1. 1.]
 [1. 1.]
 [1. 1.]]
'''
e = np.arange(0,10,2)
#[0 2 4 6 8]
f = np.random.randint(0,100,10)#随机
print(f)
g = np.random.randint(0,100,(4,8))
print(g)

#索引与切片
print(f[0:3])
print(f[f>5])
print(g[0,:])
print(g[0,1])
print(g[0:2,0:4])

#向量化运算与统计
a = np.array([1,2,3,4,5,6,7,8,9])
b = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a + 2)
print(b * 3)
print(np.sum(a)) #总和
print(np.sum(b,axis=0)) #每列的总和
print(np.sum(b,axis=1)) #每行的总和
print(np.mean(a)) #平均
