from .video_utils import(read_video, 
                         save_video)
# this __init__.py file makes it easier to import functions from the utils package
# by allowing imports like "from utils import read_video" instead of "from utils.video_utils import read_video"
#it means this is an package folder by using __init__.py file