from ultralytics import YOLO

#gettign the version 8 YOLO model 
model=YOLO("yolov8x")

result=model.track("Q:\Tennis Detection\input_videos\input_video.mp4",conf=0.2,save=True,tracker="bytetrack.yaml")

#conf is the confidence threshold (keep detections with confidence above this value)
#Show detections only if model is at least 20% sure

#print(result)


