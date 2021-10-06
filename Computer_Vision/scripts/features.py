from img_display import open_img, to_np_array, show_np_img, draw_blob, show_features_on_img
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

def get_gaussian_kernel(size:int, sigX = None, sigY=None): 
    """
    size needs to be odd
    We're not sure the padding rule of cv2.GaussianBlur - Technically applying the identity image with 
    the same kernel size should yield the Kernel, But it doesn't
    """
    # identity image here
    image = np.zeros((size+2, size+2))
    image[int(size/2) + 1, int(size/2) + 1] = 1
    if sigX is not None: 
        kernel = cv2.GaussianBlur(image, (size, size), 0)[1:1+size, 1:1+size]    
    else: 
        kernel = cv2.GaussianBlur(image, (size, size), sigX, sigY,0)[1:1+size, 1:1+size]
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
    return dst, corner_list

    # Non-Maximum Suppression - i.e., in a small region, find the local maximum


def adaptive_non_maximal_suppression(np_img, corner_list, suppression_r: int):
    corner_list = sorted(corner_list, key=lambda x: x[2], reverse=True)
    for index, corner in enumerate(corner_list):
        if corner[2] != 0:
            for i in range(index + 1, len(corner_list)):
                if corner_list[i][2] != 0:
                    dist = np.linalg.norm(
                        np.array(corner[:2]) - np.array(corner_list[i][:2]))
                    if dist <= suppression_r:
                        corner_list[i][2] = 0
    nms_corner_list = filter(lambda corner: corner[2] != 0, corner_list)
    return list(nms_corner_list)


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
    """
    Return: [last_octave_gaussian, octave_n, octave_n-1 ...]
    """
    pyramid, actual_num_octave = get_gaussian_pyramid(img, 3)
    return_pyramid = [pyramid[-1]]
    # subtract gaussian images
    for i in range(len(pyramid)-1, 0, -1):
        # need to pass in size, else pyrUp will always generate even number of rows&columns
        size = (pyramid[i-1].shape[1], pyramid[i-1].shape[0])
        upsampled_img = cv2.pyrUp(pyramid[i], dstsize=size)

        dog_img = cv2.subtract(upsampled_img, pyramid[i-1])
        return_pyramid.insert(0, dog_img)
    return return_pyramid, actual_num_octave


def neighboring_point_compare(larger_lap, smaller_lap, nms_corner_list): 

    def compare_in_lap(lap, corner_list): 
        valid_corners = []
        x_max = lap.shape[0]
        y_max = lap.shape[1]
        for (x,y) in corner_list: 
            neighbors = lap[max(x-1, 0):min(x+2, x_max), max(y-1, 0):min(y+2, y_max)][:,:,:3]
            neighbors_norm = np.linalg.norm(neighbors, axis=-1)
            if np.max(neighbors_norm.flatten()) <= np.linalg.norm(lap[x,y]): 
                valid_corners.append((x,y))
        return valid_corners

    # DEVELOPMENT NOTES: the comparing the neighboring is very unstable, because of the pixel transformations
    # SO we are adding all corners in, as long as it's the largest in EITHER laplacian.
    larger_corner_list = [(x*2,y*2) for (x,y,r) in nms_corner_list] # might go out of bounds
    smaller_corner_list = [(round(x/2), round(y/2)) for (x,y,r) in nms_corner_list] # might go out of bounds

    valid_corners_large = compare_in_lap(larger_lap, larger_corner_list)
    valid_corners_small = compare_in_lap(smaller_lap, smaller_corner_list)
    valid_corners = []
    valid_corners += [(round(x/2), round(y/2)) for (x,y) in valid_corners_large]
    valid_corners += [(x*2,y*2) for (x,y) in valid_corners_small]
    return valid_corners
    
def cornerHarrisLaplace(img, dst, blocksize: int, ksize: int, k: float):
    # Laplacian is a blob detector, because in 2D, it's a blob with a halo around it. Similar blobs will generate high score during cross-correlation
    # We apply Harris Corner detector on images of different scales. So that will enhance the image's scale invariance
    # in total, we need s + 2 gaussian pyramid, where s is a the number of "usable images"
    gaussian_pyr, _ = get_gaussian_pyramid(img, 3)
    laplacian_pyr, _ = get_laplacian_pyramid(img, 3)
    valid_corners = []
    for i in range(2, len(gaussian_pyr) - 1):
        output_img = None
        output_img, corner_list = cornerHarris(
            gaussian_pyr[i], output_img, blocksize, ksize, k)
        nms_radius = int(np.min(gaussian_pyr[i].shape[:2])/20)
        corner_list= adaptive_non_maximal_suppression(img, corner_list, nms_radius)

        octave_valid_corners =  neighboring_point_compare(laplacian_pyr[i-1], laplacian_pyr[i], corner_list)
        valid_corners += [(x * (2**i), y * (2**i)) for (x,y) in octave_valid_corners]

    return valid_corners


if __name__ == "__main__":
    PIC_FILE_PATH = "imgs/checker.jpg"
    # PIC_FILE_PATH = "imgs/whyhard.png"
    img = to_np_array(open_img(PIC_FILE_PATH))
    output_img = None

    # output_img, corner_list = cornerHarris(img, output_img, 3, 3, 0.04)
    # corner_list = adaptive_non_maximal_suppression(img, corner_list, 35)

    # Not really usable
    corner_list = cornerHarrisLaplace(img, output_img, 3, 3, 0.04)

    show_features_on_img(img, corner_list)
