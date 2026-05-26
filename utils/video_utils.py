import cv2

def read_video(video_path):
    """Reads a video file and returns its frames as a list."""
    cap = cv2.VideoCapture(video_path)# this thing opens the video file, it creates and video reader object
    frames = []# to store each frame of the video , representing one image
    while True:
        ret, frame = cap.read()#ret is a boolean indicating if the frame was read successfully
        """
        ret - True if frame is read correctly (i.e., not end of video)
        """
        if not ret:
            break
        frames.append(frame)
    cap.release()
    return frames
"""The function reads a video file using OpenCV and stores all frames 
as NumPy arrays in a list for further processing such as detection and tracking.
it is good for small to medium-sized videos that can fit into memory."""

def save_video(output_video_frames,output_video_path):
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')
    out =cv2.VideoWriter(output_video_path, fourcc, 24, (output_video_frames[0].shape[1], output_video_frames[0].shape[0]))
    for frame in output_video_frames:
        out.write(frame)
    out.release()
"""This function saves a list of video frames (NumPy arrays) to a video file
at the specified path using OpenCV's VideoWriter. It assumes all frames have the same dimensions and
saves the video at 24 frames per second."""