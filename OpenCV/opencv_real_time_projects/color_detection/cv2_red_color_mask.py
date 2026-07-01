# Only Red Color Detection

import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    _,frame = cap.read()
    
    # Converting frame from BGR to HSV
    hsv_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    
    # Red Color
    low_red = np.array([161,155,84])
    high_red = np.array([179,255,255])
    
    #Creating a mask to select only red color
    red_mask = cv2.inRange(hsv_frame,low_red,high_red)
    
    # Applying the mask to original frame
    red = cv2.bitwise_and(frame,frame,mask = red_mask)
    
    cv2.imshow("Frame",frame)
    cv2.imshow('Mask',red_mask)
    cv2.imshow('Red',red)
    
    key = cv2.waitKey(1)
    if key == 13:
        break
    
cap.release()
cv2.destroyAllWindows()