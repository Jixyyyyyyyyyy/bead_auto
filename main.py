import matplotlib.pyplot as plt   #导入前先在shell pip install，然后pip list 查看
import numpy as np
import cv2

#img = plt.imread('picture.jpeg')


#输出图片规格
#print(img.shape)



#这里显示图片
#plt.imshow(img)
#plt.axis('off')  # 可选：关闭坐标轴
#plt.show()  

image_bgr = cv2.imread('juju.jpg')  # Read image in BGR
image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)  # Convert to RGB

#grey_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)   #turn to grey scale
#plt.imshow(grey_image,cmap='grey')
#plt.show()


#image_hsv = cv2.cvtColor(image_rgb, cv2.COLOR_BGR2HSV)
#plt.imshow(image_hsv)
#plt.show()

image=image_rgb
#plt.imshow(image)
#plt.axis('off')
#plt.show() 


pixel_array = np.array(image)  # Shape: (height, width, channels)   这里(2048, 1536, 3)可以理解成一个长宽分别是2048,1536 pixel的照片，每个pixel有三个channels，代表hsv
#print(pixel_array.shape)
height, width = image.shape[:2]


#print(pixel_array[3,10,])   #idk if correct, should be the pixel's hsv
#print(pixel_array)

pixel_size = 32

temp = cv2.resize(image, (width // pixel_size, height // pixel_size), interpolation=cv2.INTER_AREA)
#temp = cv2.resize(image, (width // pixel_size, height // pixel_size), interpolation=cv2.INTER_LINEAR)
#temp = cv2.resize(image, (width // pixel_size, height // pixel_size), interpolation=cv2.INTER_CUBIC)
#temp = cv2.resize(image, (width // pixel_size, height // pixel_size), interpolation=cv2.INTER_NEAREST)


 
pixelated = cv2.resize(temp, (width, height), interpolation=cv2.INTER_NEAREST)

after_image = cv2.cvtColor(pixelated, cv2.COLOR_BGR2RGB)  # Convert to RGB
pixelated_image = cv2.resize(after_image,(600,800))     #到这一步是马赛克过的图片  ‘pixelated_image#
#cv2.imwrite('output_pixelated.jpg', pixelated)
#cv2.imshow('non',temp)
#cv2.imshow('Pixelated', done_image)
#cv2.waitKey(0)   


gray = cv2.cvtColor(pixelated_image, cv2.COLOR_BGR2GRAY)
# 使用Sobel函数检测边缘
#edges = cv2.Sobel(gray, cv2.CV_64F, 1, 1, ksize=100)
edges = cv2.Canny(gray, 200, 100)
# 显示原图和处理后的图像
cv2.imshow('Original Image', pixelated_image)
cv2.imshow('Edge Image', edges)
cv2.waitKey(0)