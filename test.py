import cv2
import numpy as np
from PIL import Image
from pytesseract import pytesseract
import matplotlib.pyplot as plt

Camera_Web_Server = cv2.VideoCapture(0)


while True:
    _,image = Camera_Web_Server.read()
    cv2.imshow('Text Detection', image)
    key = cv2.waitKey(5)
    if key == ord('c'):
        cv2.imwrite('Text_Cat_Image_1.png', image)
        break

Camera_Web_Server.release()
cv2.destroyAllWindows()

def Processing_Image():
    # Read image from which text needs to be extracted
    img = cv2.imread("Text_Cat_Image_1.png")

    # Preprocessing the image starts
    # Convert the image to gray scale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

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
    imagecopy = np.copy(img)

    cv2.imshow('Copy of Text_Cat', imagecopy)


Processing_Image()


def tesseract():
    pytesseract.tesseract_cmd = r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
    Image_path = 'Text_Cat_Image_1.png'
    text = pytesseract.image_to_string(Image.open(Image_path))
    print(text)
tesseract()


