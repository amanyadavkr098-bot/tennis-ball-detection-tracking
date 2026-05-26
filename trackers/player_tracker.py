from ultralytics import YOLO
import cv2
import pickle# pickle is used to save and load python objects to/from files even after the program ends
#frame=image
class PlayerTracker:
    def __init__(self, model_path):# it runs once , when you create the object of the class
        self.model=YOLO(model_path)
        #this loads YOLO model into memory self.model and now it can be used for every frame 
        #without reloading the model again and again for each frame


    def choose_and_filter_player():
        return 0;

    def detect_frames(self,frames,read_from_stub=False,stub_path=None):
        player_detections=[]
        if read_from_stub and stub_path is not None:
            with open(stub_path,'rb') as f:
                player_detections=pickle.load(f)
            return player_detections
        
        for frame in frames:
            player_dict=self.detect_frame(frame)
            player_detections.append(player_dict)
        
        if stub_path is not None:
            with open(stub_path,'wb') as f:
                pickle.dump(player_detections,f)
        return player_detections
    
    def detect_frame(self,frame):
        # this method runs for every frame
        results=self.model.track(frame,persist=True,conf=0.5)[0]# this is true to keep the object IDs consistent across frames
        id_name_dict=results.names#by using id only we can get the name of the object
        
        player_dict={}# will hold the tracking results for this frame
        for box in results.boxes:
            if box.id is None:
                continue# if no id assigned to the detected object we skip it
            track_id=int(box.id.tolist()[0])#we use 0 to get the real data out of the list
            result = box.xyxy.tolist()[0]
            object_cls_id=box.cls.tolist()[0]# this is the class number of the detected object
            object_cls_name=id_name_dict[object_cls_id]
            if object_cls_name=="person":# we only care about players
                player_dict[track_id]=result
        return player_dict
        """We use YOLO to detect and track all objects in a frame (with IDs and bounding boxes),
        and then we loop through those detections to keep only the players’ IDs and bounding boxes."""


    def draw_bboxes(self,video_frames,player_detections):
        output_video_frames=[]# to hold the frames with drawn bounding boxes and not overwrite the original frames
        for frame,player_dict in zip(video_frames,player_detections):#using zip we dont need to use index
            #drawing bounding boxes on the frame
            for track_id,bbox in player_dict.items():#all the detected players in the frame and their bbox with tracking id
                x1,y1,x2,y2=bbox
                cv2.putText(frame,f"Player ID :{track_id}",(int(x1),int(y1-10)),cv2.FONT_HERSHEY_SIMPLEX,0.9,(0,255,0),2)# here 0 255 0 is color green in BGR format and 2 is the thickness of the text 0.9 size of the text
                frame=cv2.rectangle(frame,(int(x1),int(y1)),(int(x2),int(y2)),(0,0,255),2)# here 0 0 255 is color red in BGR format and 2 is the thickness of the rectangle
                #and yeah 2 means its not gonna be filled just going to be the borders of it 
                # rectangle takes only two inputs
            output_video_frames.append(frame)

        return output_video_frames
