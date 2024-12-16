import numpy as np


def filter2D(img, ddepth, kernel):
    """
    kernel: n x n array,
    img: m x m x p array
    """
    max_dim = np.max([3, img.ndim])

    img = img[:, :, :max_dim]
    kernel = np.flip(np.flip(kernel, axis=0), axis=1)

    # padding
    kernel_size = kernel.shape[0]
    img_x = img.shape[0]
    img_y = img.shape[1]
    num_channels = 1 if img.ndim == 2 else img.shape[2]

    padded_img = np.zeros(
        [img_x + 2 * kernel_size - 2, img_y + 2 * kernel_size - 2, num_channels],
        dtype=int,
    )

    padded_img[
        kernel_size - 1 : img_x + kernel_size - 1,
        kernel_size - 1 : img_y + kernel_size - 1,
    ] = (
        np.expand_dims(img, axis=2) if img.ndim == 2 else img
    )

    # output
    output_x = img_x + kernel_size - 1
    output_y = img_y + kernel_size - 1
    output = np.zeros((output_x, output_y, num_channels), dtype=int)

    # iterate through image
    for x in range(output_x):
        for y in range(output_y):
            for i in range(num_channels):
                output[x, y, i] = (
                    kernel
                    * padded_img[x : x + kernel_size, y : y + kernel_size, i].reshape(
                        kernel_size, kernel_size
                    )
                ).sum()

    show_np_img(output)
