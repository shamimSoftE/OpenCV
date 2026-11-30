import cv2

img = cv2.imread("img_alaaadin.webp") 

if img is not None:
    cv2.imshow("alaaadin", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Error: Image not found")
