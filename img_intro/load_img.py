import cv2

img = cv2.imread("img_alaaadin.webp") 
if img is None:
    print("Error: Image not found")
else:
    print("Image loaded successfully")
