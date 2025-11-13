import cv2
import numpy as np
from PIL import Image
from pytesseract import pytesseract
import serial
import time
import sys

Camera_Web_Server = cv2.VideoCapture(0)  # Intialized the PC's Camera
Arduino_Board = serial.Serial('COM7', 9600)  # Intialized the Arduino board through port COM7 and the bandrate should be the same as Arduino IDE's
time.sleep(2)  # wait for the Serial to initialize

while True:
    _, image = Camera_Web_Server.read()
    cv2.imshow('Text Detection', image)  # A webcam named Text Detection will popped up on the screen
    key = cv2.waitKey(5)
    # When the user press the key 'C' , it will capture a image flash on the screen and create a new image file
    # named 'Text_Cat_Image_1.png'
    if key == ord('c'):
        cv2.imwrite('Text_Cat_Image_1.png', image)
        break

    # Then the webcam will stop recording
Camera_Web_Server.release()
cv2.destroyAllWindows()


def Processing_Image():
    # Read image from which text needs to be extracted
    image_detection = cv2.imread("Text_Cat_Image_1.png")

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

Processing_Image()


def tesseract():
    # Pytesseract will grab the tesseract engine from the path directionary
    pytesseract.tesseract_cmd = r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
    Image_path = 'Text_Cat_Image_1.png'
    # Pytesseract will converted the image taken to a string value
    text = pytesseract.image_to_string(Image.open(Image_path))
    # OCR signal will be transmitted to the Arduino board, and it will produce a text on LCD display
    Arduino_Board.write(bytes(text, 'utf-8'))
    Arduino_Board.close()
    print(text)

tesseract()
