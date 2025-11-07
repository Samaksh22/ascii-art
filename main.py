from PIL import Image, ImageOps
import numpy as np
from bisect import bisect_left
import shutil

# constants
# GSCALE = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
GSCALE = '@%#*+=-:. '
N_CHARS = len(GSCALE)
TERMINAL_SIZE = shutil.get_terminal_size()
COLS = TERMINAL_SIZE.columns

# opening image via PILLOW
image = Image.open("test.jpg").convert("L")

# image dimensions
W, H = image.size

factor = COLS / W

w = int(W * factor)
h = int(H * factor // 2)

# resize image
image = image.resize((w, h))

# convert image to ascii array
im = np.array(image)

# normalize all the values from 0 to N_CHARS - 1
min_val = im.min()
max_val = im.max()

data_range = max_val - min_val

# apply min_max scaling
if data_range == 0:
    im_normalized = np.zeros(im.shape, dtype=np.int32)

else:
    im_scaled_01 = (im - min_val) / data_range
    im_scaled_N = im_scaled_01 * (N_CHARS - 1)
    
    im_normalized = np.round(im_scaled_N).astype(np.int32)


# print(im_normalized)
char_array = np.array(list(GSCALE[::-1]))
ascii_image = char_array[im_normalized]

# print(ascii_image)
for row in ascii_image:
    print(''.join(row))



