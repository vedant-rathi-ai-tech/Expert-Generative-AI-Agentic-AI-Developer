import numpy as np
import cv2

# Load the face & eye haar cascade detectors/classifiers
face_classifier = cv2.CascadeClassifier(r'C:\Users\vedur\Gen AI & Agentic AI\OpenCV\haar_cascade_classifier_basic_project\haar_cascade_xml_files\haarcascade_frontalface_default.xml')
eye_classifier = cv2.CascadeClassifier(r'C:\Users\vedur\Gen AI & Agentic AI\OpenCV\haar_cascade_classifier_basic_project\haar_cascade_xml_files\haarcascade_eye.xml')

# Load the image
image = cv2.imread(r'D:\Gen AI & Agentic AI - Part 2\24th - Open CV\Face.jpg')

if image is None:
    print('Error : Image not found')
    exit()
    
# Convert the image to grayscale for face detection
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

# Detect face in image
faces = face_classifier.detectMultiScale(gray,1.3,5)

if len(faces) == 0:
    print("No Face Found")
else :
    for (x,y,w,h) in faces:
        cv2.rectangle(image,(x,y),(x+w,y+h),(0,0,255),2)
        
        #Region of interest (ROI) for face
        roi_gray = gray[y:y+h,x:x+w]
        roi_color = image[y:y+h,x:x+w]
        
        # Detect eyes within the face region
        eyes = eye_classifier.detectMultiScale(roi_gray)
        
        for (ex,ey,ew,eh) in eyes:
            # Draw rectangle around each detected eye
            cv2.rectangle(roi_color,(ex,ey),(ex+ew,ey+eh),(255,255,0),2)
        
# Display the output image
cv2.imshow('Face & Eye Detection',image)
cv2.waitKey(0)
cv2.destroyAllWindows() 
        
            