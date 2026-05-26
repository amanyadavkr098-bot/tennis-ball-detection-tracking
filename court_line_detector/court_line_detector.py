import torch
import torchvision.transforms as transforms
import torchvision.models as models
import cv2

class CourtLineDetector:# in short this class loads a pre-trained model to detect court lines in images and provides a method to predict the lines' coordinates.
    
    def __init__(self,model_path):#model_path is the path to the pre-trained model weights
        self.model=models.resnet50(pretrained=False)
        self.model.fc=torch.nn.Linear(self.model.fc.in_features,14*2)#this is the last layer
          # Assuming 14 lines with (x,y) coordinates   
        self.model.load_state_dict(torch.load(model_path,map_location=torch.device('cpu')))
        # it read as .pth file which contains the weights of the model


        self.transform=transforms.Compose([
            transforms.ToPILImage(),
            transforms.Resize((224,224)),# Resize the image to 224 x 224
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485,0.456,0.406],std=[0.229,0.224,0.225])
        ])
        # transforms is used as a preprocessing pipeline step to prepare the input image for the model.
        #this is just a recipe for preprocessing the image before feeding it to the model.we havent 
        #done any preprocessing yet.

    def predict(self,img):
        img_rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        img_tensor=self.transform(img_rgb).unsqueeze(0) # Add list on top of tensor to make it batch size of 1 example 
        # img -> [img]

        with torch.no_grad():# Disable gradient calculation for inference
            outputs=self.model(img_tensor)
        keypoints = outputs.squeeze().cpu().numpy()
         # Convert tensor to list then move it to cpu and convert to numpy array

        original_h, original_w = img.shape[:2]

       

        # so first img is scaled to 224 224 and then processoed after that the 224 224 img is again reversed back to the normal size using
        keypoints[0::2] *= original_w / 224.0  # Scale x coordinates
        keypoints[1::2] *= original_h / 224.0  # Scale y coordinates
        # as the output is  x,y format in total 28 values of keypoints and so the even index is x and odd index is y
        # so the whole output is scaled back to the original image size.

        return keypoints
    def draw_keypoints(self,img,keypoints):
        for i in range(0,len(keypoints),2):# we use this loop to iterate through the keypoints two at a time (x,y)
            x=int(keypoints[i])# pixel must be integer value
            y=int(keypoints[i+1])
            cv2.putText(img,
                        str(i//2),# pairs of the keypoints are assigned some unique id and only 14 unique ids will be used
                        (x,y -10),
                        cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)# font scale 0.5 color green thickness 2
            cv2.circle(img,(x,y),5,(0,0,255),-1)# radius 5 color red -1 filled circle
        return img
    
    def draw_keypoints_on_video(self,video_frames,keypoints):
        output_videos_frames=[]
        for frame in video_frames:
            frame=self.draw_keypoints(frame,keypoints)
            output_videos_frames.append(frame)
        return output_videos_frames