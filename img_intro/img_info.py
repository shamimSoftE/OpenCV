import cv2
img = cv2.imread("dadai.jpeg")
if img is not None:
    print("Image readed successfully")
    print('Image shape: ', img. shape)
    print('Image size: ', img. size)
    print(img. dtype)
else:
    print('Error: Image not loaded')