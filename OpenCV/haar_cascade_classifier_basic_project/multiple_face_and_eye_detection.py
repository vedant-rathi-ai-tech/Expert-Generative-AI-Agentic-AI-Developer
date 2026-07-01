import numpy as np
import cv2

# Load the haar cascade files for face & eye detection
face_cascade = cv2.CascadeClassifier(r'C:\Users\vedur\Gen AI & Agentic AI\OpenCV\haar_cascade_classifier_basic_project\haar_cascade_xml_files\haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(r'C:\Users\vedur\Gen AI & Agentic AI\OpenCV\haar_cascade_classifier_basic_project\haar_cascade_xml_files\haarcascade_eye.xml')

# Check if the cascade files were loaded properly
if face_cascade.empty():
    print("Error loading face cascade")
    exit()

if eye_cascade.empty():
    print("Error loading eye cascade")
    exit()

# Function to detect faces and eyes in an frame
def detect_faces_and_eyes(gray,frame):
    
    # Detect faces in grayscale frame
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5, minSize=(20,20), flags=cv2.CASCADE_SCALE_IMAGE)
    
    # Add rectangles in the frame
    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)
        
        # Region of Interest (ROI) in face region to detect eyes
        roi_gray = gray[y:y+h,x:x+w]
        roi_color = frame[y:y+h,x:x+w]
        
        # Detect eyes in face region
        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.05, minNeighbors=6, minSize=(15,15), maxSize=(100,100))

        for (ex,ey,ew,eh) in eyes:
            cv2.rectangle(roi_color,(ex,ey),(ex+ew,ey+eh),(255,0,0),2)
            
    return frame

# Initialize webcam capture
video_capture = cv2.VideoCapture(0)

# Check if webcam is opened successfully
if not video_capture.isOpened():
    print("Error opening webcam")
    exit()
    
print("Webcam Opened Successfully. Starting Face and Eye Detection...")

while True:
    # Capture frame-by-frame
    ret,frame = video_capture.read()
    
    if not ret:
        print("Error reading frame from webcam")
        break
    # Convert frame to grayscale
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    
    # Detect faces and eyes in frame
    output_frame = detect_faces_and_eyes(gray,frame)
    
    # Display the resulting frame
    cv2.imshow('Face and Eye Detection using webcam', output_frame)
    
    # Exit on 'Enter' key press
    if cv2.waitKey(1) == 13:
        print("Exiting...")
        break

# Release the webcam and close all opencv windows
video_capture.release()
cv2.destroyAllWindows()
        
        
    
    