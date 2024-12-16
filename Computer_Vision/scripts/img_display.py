#!/usr/bin/env python3
## Read img
"""
This code reads black/white image for path generation
Supported image formats are .JPEG2000, .JPEG, .png, .tiff, .bmp
"""

import cv2
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


# open image
def open_img(PIC_FILE_PATH):
    # you will see 4 channels, the 4th channel is "trasparency" from png.
    # return an Image object
    return Image.open(PIC_FILE_PATH)


def to_np_array(p):  # p is Image object
    return np.array(p)  # .shape will return height, width


def resize_img(p, percent: float = 1):
    # p is an Image object
    return p.resize(
        (int(percent * p.size[0]), int(percent * p.size[1])), Image.ANTIALIAS
    )


def rgb_to_gray(img):
    # img is np.array
    # Y' = 0.2989 R + 0.5870 G + 0.1140 B
    return np.dot(img[..., :3], [0.2989, 0.5870, 0.1140])


# Display
def show_np_img(img):
    # select channel
    # plt.imshow(img, interpolation='nearest')
    # plt.show()
    # cv2 stores images as BGR, not RGB, so imshow is BGR too
    cv2.imshow("rico_img", img)
    cv2.waitKey(0)


def show_rgb_img(img):
    cv2.imshow("rico_rgb_img", cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    cv2.waitKey(10000)


def show_two_plots(img1, img2):
    plt.subplot(121), plt.imshow(img1), plt.title("Original")
    plt.xticks([]), plt.yticks([])
    plt.subplot(122), plt.imshow(img2), plt.title("Averaging")
    plt.xticks([]), plt.yticks([])
    plt.show()


# template
def find_template_pos(template, img):
    """
    template, img are from cv2.imread
    return: (W-w+1) x (H-h+1) map, where you can find maximum value
    """
    template_map = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
    a = np.array(template_map)
    return np.unravel_index(a.argmax(), a.shape)


# filters
def box_filter(img):
    # img is from cv.imread
    kernel = np.ones((5, 5), np.float32) / 25
    dst = cv2.filter2D(
        img, -1, kernel
    )  # filter2D actually correlates. If convolve, flip the kernel. -1 means same depth as the input image
    return dst


def gaussian_blur(img):
    # img is from cv.imread
    # or Gaussian (img, kernel_size, x_sigma, y_sigma)
    blur = cv2.GaussianBlur(img, (15, 15), 10, 20)
    return blur


def edge_detection_sobel(img):
    # image is from cv.imread
    # calculate image gradient using Sobel
    filter = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]) * 1.0 / 8.0
    image = rgb_to_gray(img)
    # the other filter is the transpose of this filter... So doesn't matter which one
    new_image_x = cv2.filter2D(image, -1, filter)
    new_image_y = cv2.filter2D(image, -1, filter.T)
    new_image = np.sqrt(np.square(new_image_x) + np.square(new_image_y))
    return new_image


def edge_detection_canny(img):
    new_image = cv2.Canny(img, threshold1=200, threshold2=100)
    return new_image


def hough_transform_inifite_line(edges):
    # edges should be after edge_detection
    theta_step_size = np.pi / 360  # bin width of theta
    rho_step_size = 1  # bin width of rhi
    minLineLength = 10  # segments shorter than this is not consider a line
    maxLineGap = (
        10  # gap between line segments so two lines are considered separate lines
    )
    min_votes = 5
    lines = cv2.HoughLines(edges, rho_step_size, theta_step_size, min_votes)
    print(lines)
    # display on img, not on edges(not working)
    for rho, theta in lines[0]:
        a = np.cos(theta)
        b = np.sin(theta)
        x0 = a * rho
        y0 = b * rho
        x1 = int(x0 + 100 * (-b))
        y1 = int(y0 + 100 * (a))
        x2 = int(x0 - 100 * (-b))
        y2 = int(y0 - 100 * (a))

        cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 5)
    show_np_img(img)
    return lines


def draw_blob(r: int, color, img, coord):
    max_x = img.shape[0]
    max_y = img.shape[1]
    img[
        np.max([coord[0] - r, 0]) : np.min([coord[0] + r, max_x]),
        np.max([coord[1] - r, 0]) : np.min([coord[1] + r, max_y]),
        :,
    ] = color


def show_features_on_img(img, coords):
    new_img = img.copy()
    color = np.zeros_like(new_img[0, 0])
    color[0] = 255
    color[-1] = 1
    for coord in coords:
        draw_blob(3, color, new_img, coord)
    show_np_img(new_img)


def normalize_and_show_circle(img):
    result_img = np.zeros(img.shape)
    result_img = cv2.normalize(img, img, 0, 50, cv2.NORM_MINMAX)
    print("shape: ", result_img.shape)
    result_img = cv2.resize(result_img, np.array(result_img.shape[0:2][::-1]))
    print("new shape: ", result_img.shape)
    # test if (u,v) is (width, height)
    cv2.circle(
        result_img, tuple(np.uint8([200, 100])), 1, color=(0, 0, 255), thickness=2
    )
    cv2.imshow("1", result_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    ## make sure you have done pip install opencv-python
    import cv2
    import numpy as np

    # WARNING: DO NOT PUT MATPLOTLIB WITH CV2!
    # from matplotlib import pyplot as plt
    pic_file_path = "imgs/whyhard.png"
    img = cv2.imread(pic_file_path, cv2.IMREAD_COLOR)
    # edges = edge_detection_canny(img)

    # show_rgb_img(img)
    # normalize_and_show_circle(img)
