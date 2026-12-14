import cv2
import numpy as np

img = np.zeros((500, 500, 3), dtype=np.uint8)
# line
cv2.line(img, (50, 50), (400, 50), (255, 0, 0), 3) # Blue

# Rectangle
cv2.rectangle(img, (50, 100), (250, 250), (0, 255, 0), 3) # Green

# Circle
cv2.circle(img, (350, 200), 70, (0, 0, 255), 3) # RED

# text
cv2.putText(
    img, "OpenCV Learning",
    (50, 400),
    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2
)
cv2.imshow("Drawing", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

