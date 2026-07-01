import cv2
import numpy as np

# Create a VideoCapture Object to capture video from the webcam
capture_video = cv2.VideoCapture(0)

while True:
    
    # Read a frame from webcam
    _,frame = capture_video.read()
    
    # Convert the color space from BGR to HSV
    hsv_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    
    # Define the lower and upper bounds for blue color in HSV
    lower_blue = np.array([94,80,2])
    upper_blue = np.array([126,255,255])
    
    # Create a blue mask using the lower and upper bounds
    blue_mask = cv2.inRange(hsv_frame,lower_blue,upper_blue)
    
    # Apply the blue mask to the original frame to get the blue color in the video
    blue_result = cv2.bitwise_and(frame,frame,mask = blue_mask)
    
    # Display original frame, blue mask and blue result
    cv2.imshow('Orginal Video',frame)
    cv2.imshow('Blue Mask',blue_mask)
    cv2.imshow('Blue Color Detection',blue_result)
    
    key = cv2.waitKey(1)
    if key == 13:
        break

# Release the video capture object and close all opencv windows
capture_video.release()
cv2.destroyAllWindows()