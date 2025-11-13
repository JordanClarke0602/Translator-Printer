import cv2
import numpy as np
import pytesseract

# Read image from which text needs to be extracted
image_detection = cv2.imread("Text_Cat_Image.png")

# Preprocessing the image starts
# Convert the image to gray scale
gray = cv2.cvtColor(image_detection, cv2.COLOR_BGR2GRAY)

# Performing OTSU threshold
ret, thresh1 = cv2.threshold(gray, 0, 255, cv2.THRESH_OTSU | cv2.THRESH_BINARY_INV)

# Specify structure shape and kernel size.
# Kernel size increases or decreases the area
# of the rectangle to be detected.
# A smaller value like (10, 10) will detect
# each word instead of a sentence.
rect_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (18, 18))

 # Applying dilation on the threshold image
dilation = cv2.dilate(thresh1, rect_kernel, iterations=1)

# Finding contours
contours, hierarchy = cv2.findContours(dilation, cv2.RETR_EXTERNAL,
                                          cv2.CHAIN_APPROX_NONE)
# Creating a copy of image
imagecopy = np.copy(image_detection)

cv2.imshow('Copy of Text_Cat', imagecopy)



pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
image = cv2.imread("Text_Cat_Image.png")
text = pytesseract.image_to_string((image))
print(text)

cv2.imshow("Image", image)
cv2.waitKey(0)
