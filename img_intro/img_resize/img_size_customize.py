import cv2
img = cv2.imread("output.png")
if img is None:
    print('Image not found')
else:
    print("image loaded")
    resizeImg = cv2.resize(img, (250, 250))
    cv2.imshow("Original image", img)
    cv2.imshow("Resize image", resizeImg)

    cv2.imwrite("resize_output.png", resizeImg)
    cv2.waitKey(0)
    cv2.destroyAllWindows()