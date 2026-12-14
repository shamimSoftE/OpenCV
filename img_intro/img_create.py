import cv2
import numpy as np

img = np.zeros((1024, 1035, 3), dtype=np.uint8)
img[:] = (0, 0, 155)
cv2.imshow("Read Img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()