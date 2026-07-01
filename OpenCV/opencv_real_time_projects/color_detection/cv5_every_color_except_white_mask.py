import cv2
import numpy as np

# Create a VideoCapture Object to capture video from the webcam
capture_video = cv2.VideoCapture(0)

while True:
    
    # Read a frame from webcam
    _,frame = capture_video.read()
    
    # Convert the color space from BGR to HSV
    hsv_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    
    # Define the lower and upper bounds
    low  = np.array([  0,  40,   0]) 
    high = np.array([179, 255, 255])
    
    # Create a mask using the lower and upper bounds
    mask_1 = cv2.inRange(hsv_frame,low,high)
    
    # Apply the mask to the original frame 
    result = cv2.bitwise_and(frame,frame,mask = mask_1)
    
    # Display original frame, mask and result
    cv2.imshow('Orginal Video',frame)
    cv2.imshow('Mask',mask_1)
    cv2.imshow('Color Detection',result)
    
    key = cv2.waitKey(1)
    if key == 13:
        break

# Release the video capture object and close all opencv windows
capture_video.release()
cv2.destroyAllWindows()