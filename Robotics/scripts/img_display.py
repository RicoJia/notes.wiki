## Read img

#!/usr/bin/env python
'''
This code reads black/white image for path generation
Supported image formats are .JPEG2000, .JPEG, .png, .tiff, .bmp
'''
    
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

PIC_FILE_PATH = "whyhard.png"
def to_np_array(p): #p is Image object
   return np.array(p) 

def resize_img(p, percent : float = 1): 
    """
    p is an Image object
    """
    return p.resize((int(percent * p.size[0]),int(percent * p.size[1])),Image.ANTIALIAS)

def show_img_pil_main(): 
    # you will see 4 channels, the 4th channel is "trasparency" from png.
    p = Image.open(PIC_FILE_PATH)   
    p = resize_img(p, 0.7)
    #select channel
    p = (to_np_array(p))[:, :, 2]
    plt.imshow(p, cmap='gray', vmin=0, vmax=255)
    plt.show()

def find_template_pos(template, img): 
    """
    template, img are from cv2.imread
    return: (W-w+1) x (H-h+1) map, where you can find maximum value
    """
    template_map = cv.matchTemplate(img,template,cv.TM_CCOEFF_NORMED)
    a = np.array(template_map)
    return np.unravel_index(a.argmax(), a.shape)

# filters
## make sure you have done pip install opencv-python
import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt
img = cv.imread(PIC_FILE_PATH)
kernel = np.ones((5,5),np.float32)/25
dst = cv.filter2D(img,-1,kernel)
#or Gaussian (img, kernel_size, x_sigma, y_sigma)
blur = cv.GaussianBlur(img,(15,15),10,20)
# plt.subplot(121),plt.imshow(img),plt.title('Original')
# plt.xticks([]), plt.yticks([])
# plt.subplot(122),plt.imshow(blur),plt.title('Averaging')
# plt.xticks([]), plt.yticks([])
# plt.show()

print(find_template_pos(img, blur))

