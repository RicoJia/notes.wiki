from img_display import open_img, to_np_array, show_np_img
import numpy as np
import cv2

def sobel(img): 
    """
    Input: img - RGB image
    Return: (image gradient along x, image gradient along y)
    """
    x_filter = np.array([[-1, 0, 1],
                         [-2, 0, 2],
                         [-1, 0, 1]])

    y_filter = x_filter.transpose()

    x_img_gradient = cv2.filter2D(img, -1, x_filter.transpose())
    y_img_gradient = cv2.filter2D(img, -1, y_filter.transpose())
    return x_img_gradient, y_img_gradient

    # apply padding
if __name__ == "__main__": 
    PIC_FILE_PATH = "imgs/checker.jpg"
    PIC_FILE_PATH = "imgs/whyhard.png"
    np_img = to_np_array(open_img(PIC_FILE_PATH))[:,:,:3] 
    sobel(np_img)
