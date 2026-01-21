import sys
print("Python version:", sys.version)
print("Python path:", sys.path)

try:
    import moviepy
    print("Moviepy version:", moviepy.__version__)
    print("Moviepy location:", moviepy.__file__)
    
    # Import the editor module correctly
    from moviepy.editor import VideoFileClip
    print("Successfully imported VideoFileClip")
    
    def process_video(video_path):
        try:
            # Load the video file
            video = VideoFileClip(video_path)
            print("Video loaded successfully!")
            
            # You can add your video processing code here
            
            # Don't forget to close the video when done
            video.close()
        except Exception as e:
            print(f"An error occurred: {str(e)}")

    if __name__ == "__main__":
        # Replace 'your_video.mp4' with your actual video file path
        video_path = "your_video.mp4"
        process_video(video_path)
except ImportError as e:
    print("Error importing moviepy:", e)
except Exception as e:
    print("Unexpected error:", e) 