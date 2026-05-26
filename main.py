from utils import (read_video, 
                   save_video)
import cv2
from trackers import PlayerTracker,BallTracker
from court_line_detector import CourtLineDetector

def main():
    #reading the video
    input_video_path="Q:\\Tennis Detection\\input_videos\\input_video.mp4"
    video_frames=read_video(input_video_path)

    #detecting players and balls in the video frames


    player_tracker=PlayerTracker(model_path="yolov8x")# path to the YOLO model file
    ball_tracker=BallTracker(model_path="./models/last.pt")# path to ball detection model
    player_detections=player_tracker.detect_frames(video_frames,
                                                   read_from_stub=True,
                                                   stub_path="trackers_stub/player_detections.pkl")
    ball_detections=ball_tracker.detect_frames(video_frames,
                                                   read_from_stub=True,
                                                   stub_path="trackers_stub/ball_detections.pkl")
    
    # here read_from_stub is set to false to generate new detections for ball after first run is done u can set it to true to read from stub
    # so that we dont need to run detection again and again

    ball_detections=ball_tracker.interpolate_ball_positions(ball_detections)

    # courtline detector model
    court_model_path="./models/keypoints_model.pth"
    court_line_detector=CourtLineDetector(court_model_path)
    court_keypoints=court_line_detector.predict(video_frames[50])# predicting on the first frame only

    # Draw Ouput 

    ## Draw player boounding boxes
    output_video_frames = output_video_frames=player_tracker.draw_bboxes(video_frames,player_detections)
    output_video_frames = output_video_frames=ball_tracker.draw_bboxes(output_video_frames,ball_detections)
    # Draw ball bounding boxes ON TOP of player frames otherwiese it will overwrite the player bounding boxes and u wont see anything

    ## Draw court keypoints
    output_video_frames=court_line_detector.draw_keypoints_on_video(output_video_frames,court_keypoints) 

    #draw number fo frames in the left top corner
    for i,frame in enumerate(output_video_frames):
        cv2.putText(frame,
                    f"Frame: {i+1}/{len(output_video_frames)}",
                    (10,30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2)   

    save_video(output_video_frames,"Q:\\Tennis Detection\\output_videos\\output_video.avi")

if  __name__ =="__main__":
    main()