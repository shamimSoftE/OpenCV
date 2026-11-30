import cv2

img = cv2.imread("dadai.jpeg")

if img is not None:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Grayscal Image", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else: 
    print('Could not load image')