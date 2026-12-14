import cv2
img = cv2.imread("output.png")
if img is None:
    print('Image not found')
else:
    print("image loaded")
    cropeImg = img[100:400, 200:600]
    cv2.imshow("Original image", img)
    cv2.imshow("Crope image", cropeImg)

    #cv2.imwrite("resize_output.png", cropeImg) # jodi save korte chai.
    cv2.waitKey(0)
    cv2.destroyAllWindows()