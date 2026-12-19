import numpy as np
import matplotlib.pyplot as plt
from PIL import Image


def DFT( signal ) :
    result = np.zeros( len(signal), dtype=complex )
    
    for k in range ( len(signal) ) :
        for n in range ( len(signal) ) :
            result[k] += signal[n] * np.exp( -2j*np.pi*k*n / len(signal) )
            
    return result


image = Image.open("encrypted_image.tiff")

# Convert the image to a NumPy array
encrypted_image = np.array(image)
print(encrypted_image)

plt.figure(figsize=(8, 6))

# Encrypted image
plt.subplot(1, 2, 1)
plt.imshow(encrypted_image, cmap='gray')
plt.title("Encrypted Image")
plt.axis('off')
print(len(encrypted_image[0]))
print(len(encrypted_image[1]))

min= -1
key=0
for i in range(len(encrypted_image[0].shape)):
    total=0
    for j in range(len(encrypted_image[1].shape)):
        total=total+encrypted_image[i][j]
    if(total<min):
        key=i
        min=total


decrypted_image=np.zeros_like(encrypted_image)
for i in range(len(encrypted_image[0].shape)):
   decrypted_image[i]=np.real(DFT(np.convolve(encrypted_image[i],encrypted_image[key])))

# Decrypted image
plt.subplot(1, 2, 2)
plt.imshow(decrypted_image, cmap='gray')
plt.title("Decrypted Image")
plt.axis('off')

plt.show()