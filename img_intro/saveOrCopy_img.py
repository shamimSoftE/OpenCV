import cv2
img = cv2.imread('dadai.jpeg')
if img is not None:
    sms = cv2.imwrite('output.png', img)
    if sms:
        print('Image saved successfully')
    else:
        print('Failed to saved image')
else:
    print('Error: fail to load image')