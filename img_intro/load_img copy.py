import cv2
img = cv2.imread("dadai.jpeg")
if img is None:
    print("Error: Image not loaded")
else:
    print('Image readed successfully')