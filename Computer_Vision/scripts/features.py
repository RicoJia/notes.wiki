from img_display import open_img, to_np_array, show_np_img, draw_blob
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


def get_gaussian_kernel(size: int):
    """
    size needs to be odd
    We're not sure the padding rule of cv2.GaussianBlur - Technically applying the identity image with 
    the same kernel size should yield the Kernel, But it doesn't
    """
    # identity image here
    image = np.zeros((size+2, size+2))
    image[int(size/2) + 1, int(size/2) + 1] = 1
    kernel = cv2.GaussianBlur(image, (size, size), 0)[1:1+size, 1:1+size]
    return kernel


def cornerHarris(img, dst, blocksize: int, ksize: int, k: float):
    """
    dst(x,y)=detM(x,y)−k⋅(trM(x,y))2
    blocksize - must be odd
    ksize - we enforce ksize to 3.
    """
    # Edge detection
    corner_list = []
    dst = img.copy()
    img = to_np_array(cv2.cvtColor(img[:, :, ::-1], cv2.COLOR_BGR2GRAY))
    x_img_gradient, y_img_gradient = sobel(img)

    Ixx = x_img_gradient ** 2
    Ixy = x_img_gradient * y_img_gradient
    Iyy = y_img_gradient ** 2

#     gaussian_window =
    # The SSD (Summed Squared Difference) can be approximated by [u, v]M[u,v]^T, which is an ellpsoid in the u-v space! Therefore, to find corners, we want to find pixels with large SSD, which means its M that has long axes - equivalently M has large eigen values. This can be done thru evaluating R.
    half_block = int(blocksize/2)
    start_x, end_x = half_block, img.shape[0] - half_block
    start_y, end_y = half_block, img.shape[1] - half_block
    gaussian_window = get_gaussian_kernel(blocksize)

    for x in range(start_x, end_x):
        for y in range(start_y, end_y):
            # Structure tensor setup -
            window_Ixx = gaussian_window * \
                Ixx[x - half_block: x + half_block + 1,
                    y - half_block: y + half_block + 1]
            window_Ixy = gaussian_window * \
                Ixy[x - half_block: x + half_block+1,
                    y - half_block: y + half_block + 1]
            window_Iyy = gaussian_window * \
                Iyy[x - half_block: x + half_block+1,
                    y - half_block: y + half_block + 1]
            sxx = window_Ixx.sum()
            sxy = window_Ixy.sum()
            syy = window_Iyy.sum()
#             M = np.array([[sxx, sxy],
#                           [sxy, syy]])
            det = sxx * syy - sxy ** 2
            tr = sxx + syy
            r = det - k * (tr**2)

            if r > 20:
                corner_list.append([x, y, r])
                dst[x, y] = (255, 0, 0)
    return dst, corner_list

    # Non-Maximum Suppression - i.e., in a small region, find the local maximum


def adaptive_non_maximal_suppression(np_img, corner_list, suppression_r: int):
    corner_list = sorted(corner_list, key=lambda x: x[2], reverse=True)
    dst = np_img.copy()
    for index, corner in enumerate(corner_list):
        if corner[2] != 0:
            for i in range(index + 1, len(corner_list)):
                if corner_list[i][2] != 0:
                    dist = np.linalg.norm(
                        np.array(corner[:2]) - np.array(corner_list[i][:2]))
                    if dist <= suppression_r:
                        corner_list[i][2] = 0
    nms_corner_list = filter(lambda corner: corner[2] != 0, corner_list)
    return list(nms_corner_list), dst


def get_gaussian_pyramid(img, num_octaves):
    """
    In the original design, the base image of each octave is half of that of the previous octave. Within each octave, an intermediate level is
    2^(1/s) * size of the previous intermediate level.
    In this implementation, each octave contains the base image only. Each octave is half the size of the previous one.
    param: num_octaves: number of octaves intended.
    return: (image pyramid, actual number of octaves) - image pyramid always has the original image as he first element. First element is the original image
    """
    pyramid = [img.copy()]
    actual_num_octaves = 0
    for i in range(num_octaves):
        if pyramid[-1].shape[0]/2 == 0 or pyramid[-1].shape[1]/2 == 0:
            break
        base = cv2.pyrDown(pyramid[-1])
        pyramid.append(base)
        actual_num_octaves += 1
    return pyramid, actual_num_octaves


def get_laplacian_pyramid(img, num_octaves):
    # the first image will be the image of the lowest scale
    pyramid, actual_num_octave = get_gaussian_pyramid(img, 3)
    return_pyramid = [pyramid[-1]]
    # subtract gaussian images
    for i in range(len(pyramid)-1, 0, -1):
        # need to pass in size, else pyrUp will always generate even number of rows&columns
        size = (pyramid[i-1].shape[1], pyramid[i-1].shape[0])
        upsampled_img = cv2.pyrUp(pyramid[i], dstsize=size)

        dog_img = cv2.subtract(upsampled_img, pyramid[i-1])
        return_pyramid.append(dog_img)

    return return_pyramid, actual_num_octave


def cornerHarrisLaplace(img, dst, blocksize: int, ksize: int, k: float):
    # Laplacian is a blob detector, because in 2D, it's a blob with a halo around it. Similar blobs will generate high score during cross-correlation
    # We apply Harris Corner detector on images of different scales. So that will enhance the image's scale invariance
    # in total, we need s + 2 gaussian pyramid, where s is a the number of "usable images"
    gaussian_pyr, _ = get_gaussian_pyramid(img, 3)
    laplacian_pyr, _ = get_laplacian_pyramid(img, 3)
    for i in range(2, len(gaussian_pyr) - 1):
        output_img = None
        output_img, corner_list = cornerHarris(
            gaussian_pyr[i], output_img, blocksize, ksize, k)
        nms_corner_list, nms_img= adaptive_non_maximal_suppression(np_img, corner_list, 35)



if __name__ == "__main__":
    # PIC_FILE_PATH = "imgs/checker.jpg"
    # # PIC_FILE_PATH = "imgs/whyhard.png"
    # np_img = to_np_array(open_img(PIC_FILE_PATH))
    # output_img = None
    # output_img, corner_list = cornerHarris(np_img, output_img, 3, 3, 0.04)
    # for corner in corner_list:
    #     draw_blob(10, (255, 0, 0), output_img, corner)
    # show_np_img(output_img)
    #
    # # apply non-maximal suppression
    # nms_corner_list, nms_img= adaptive_non_maximal_suppression(np_img, corner_list, 35)
    # for corner in nms_corner_list:
    #     draw_blob(10, (255, 0, 0), nms_img, corner)
    # show_np_img(nms_img)

    # Harris - Laplace
    PIC_FILE_PATH = "imgs/whyhard.png"
    np_img = to_np_array(open_img(PIC_FILE_PATH))
    pyramid, actual_num_octave = get_laplacian_pyramid(np_img, 3)

    for output_img in pyramid[::-1]:
        show_np_img(output_img)
