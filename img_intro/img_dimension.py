import cv2

img = cv2.imread("img_alaaadin.webp") 
if img is not None:
    h, w, c = img.shape
    print(f"Image loaded: \n Height: {h} \n Width: {w} \n Channels: {c}")
else:
    print("Image load failed")
