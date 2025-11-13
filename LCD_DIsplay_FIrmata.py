import serial
import time
import sys

Arduino_Board = serial.Serial('COM7', 9600) #port is 11 (for COM12, and baud rate is 9600
time.sleep(2)    #wait for the Serial to initialize

stringa = 'Position Camera'
Arduino_Board.write(bytes(stringa,'utf-8'))
Arduino_Board.close()