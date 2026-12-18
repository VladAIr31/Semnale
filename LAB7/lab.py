from scipy import misc, ndimage, datasets
import numpy as np
import matplotlib.pyplot as plt
# X = datasets.face(gray=True)
# print(X.shape)
# plt.imshow(X, cmap=plt.cm.gray)
# plt.show()
# Y = np.fft.fft2(X)
# freq_db = 20*np.log10(abs(Y))

# plt.imshow(freq_db)
# plt.colorbar()
# plt.show()
n1=np.linspace(0,1,768)
n2=np.linspace(0,1,1024)
N1, N2 = np.meshgrid(n1, n2)

# xn1,n2=sin(2πn1+3πn2)
X1= np.sin(2*np.pi*N1 + 3*np.pi*N2)
plt.imshow(X1, cmap=plt.cm.gray)
plt.show()
Y1 = np.fft.fft2(X1)
freq_db = 20*np.log10(abs(Y1))
plt.imshow(freq_db)
plt.colorbar()
plt.show()


X1= np.sin(4*np.pi*N1)+np.cos(6*np.pi*N2)
plt.imshow(X1, cmap=plt.cm.gray)
plt.show()
Y1 = np.fft.fft2(X1)

freq_db = 20*np.log10(abs(Y1))
plt.imshow(freq_db)
plt.colorbar()
plt.show()



m1,m2=Y1.shape
Y1=np.zeros((m1,m2))
Y1[0][5]=Y1[0][m2-5]=1
freq_db = 20*np.log10(abs(Y1))
plt.imshow(freq_db)
plt.colorbar()
plt.show()
X1=np.fft.ifft2(Y1)
X1=np.real(X1)
plt.imshow(X1, cmap=plt.cm.gray)
plt.show()

m1,m2=Y1.shape
Y1=np.zeros((m1,m2))
Y1[0][5]=Y1[m1-5][0]=1
freq_db = 20*np.log10(abs(Y1))
plt.imshow(freq_db)
plt.colorbar()
plt.show()
X1=np.fft.ifft2(Y1)
X1=np.real(X1)
plt.imshow(X1, cmap=plt.cm.gray)
plt.show()


m1,m2=Y1.shape
Y1=np.zeros((m1,m2))
Y1[5][5]=Y1[m1-5][m2-5]=1
freq_db = 20*np.log10(abs(Y1))
plt.imshow(freq_db)
plt.colorbar()
plt.show()
X1=np.fft.ifft2(Y1)
X1=np.real(X1)
plt.imshow(X1, cmap=plt.cm.gray)
plt.show()
