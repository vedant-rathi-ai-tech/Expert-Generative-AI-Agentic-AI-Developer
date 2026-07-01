import cv2
from ultralytics import YOLO

model = YOLO('yolo11n.pt')

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print('Error : Could not open video stream')
    exit()
    
while cap.isOpened():
    success,frame = cap.read()
    
    if not success :
        print('Error : Could not read frame')
        break
    
    # Perform inference on the frame
    #results = model(frame)
    results = model.predict(source = [frame],save = True)
    
    # Count the number of detected objects
    num_obj = len(results[0].boxes)
    
    # Annotate the frame with the count
    annotated_frame = results[0].plot()
    cv2.putText(annotated_frame,f'Count: {num_obj}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    # Display the annotated_frame 
    cv2.imshow('YOLOv8 Object Counting', annotated_frame)
    
    # Exit
    if cv2.waitKey(1) == 13:
        break
    
cap.release()
cv2.destroyAllWindows()