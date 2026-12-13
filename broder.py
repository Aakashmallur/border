import cv2
image=cv2.imread("escweel.png")
#border=cv2.copyMakeBorder(image,50,50,50,50,cv2.BORDER_CONSTANT,value=(255,144,30))

border=cv2.copyMakeBorder(image,150,150,150,150,cv2.BORDER_REFLECT_101)
cv2.imshow("border",border)
cv2.waitKey(0)