import cv2
img = cv2.imread("dadai.jpeg")
if img is not None:
    cv2.imshow('DADAI Logo', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("error: image not found")