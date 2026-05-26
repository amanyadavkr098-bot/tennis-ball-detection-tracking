from ultralytics import YOLO
import cv2
import pickle
import pandas as pd
#frame=image
class BallTracker:
    def __init__(self, model_path):
        self.model=YOLO(model_path)


    def interpolate_ball_positions(self,ball_positions):
        #Interpolation = filling missing values by estimating between known values
        ball_positions=[x.get(1,[]) for x in ball_positions]
        # this a list of bouding boxes for ball with track id 1 and it will be empty list for no detection frames

        #converts to dataframe for easy handling of missing values
        df_ball_positions=pd.DataFrame(ball_positions,columns=['x1','y1','x2','y2'])

        #interpolate the missing values()
        df_ball_positions=df_ball_positions.interpolate()   
        df_ball_positions=df_ball_positions.bfill()#backward fill for starting missing values

        #converting back to list of dicts
        ball_positions=[{1:x} for x in df_ball_positions.to_numpy().tolist()]
    
        return ball_positions







    def detect_frames(self,frames,read_from_stub=False,stub_path=None):
        Ball_detections=[]
        if read_from_stub and stub_path is not None:
            with open(stub_path,'rb') as f:
                Ball_detections=pickle.load(f)
            return Ball_detections
        
        for frame in frames:
            player_dict=self.detect_frame(frame)
            Ball_detections.append(player_dict)
        
        if stub_path is not None:
            with open(stub_path,'wb') as f:
                pickle.dump(Ball_detections,f)
        return Ball_detections
    # onlyl change happened here rest we just changed from player to ball
    def detect_frame(self,frame):
       
        results=self.model.predict(frame,conf=0.15)[0]
        #here we are assuming only one ball is present in the frame so no need to track just predict it

        Ball_dict={}
        for box in results.boxes:
           # if box.id is None:
             #   continue
             # here we are assuming only one ball is present in the frame so no need to track just predict it as this line is always giving None 
             #therefoe it skips all the detection

            result = box.xyxy.tolist()[0]


            Ball_dict[1]=result
        return Ball_dict



    def draw_bboxes(self,video_frames,Ball_detections):
        output_video_frames=[]
        for frame,Ball_dict in zip(video_frames,Ball_detections):

            for track_id,bbox in Ball_dict.items():
                x1,y1,x2,y2=bbox
                cv2.putText(frame,f"Ball ID :{track_id}",(int(x1),int(y1-10)),cv2.FONT_HERSHEY_SIMPLEX,0.9,(0,255,255),2)
                frame=cv2.rectangle(frame,(int(x1),int(y1)),(int(x2),int(y2)),(0,255,255),2)
            output_video_frames.append(frame)

        return output_video_frames
