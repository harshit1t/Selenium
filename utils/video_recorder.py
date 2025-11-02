"""
Video Recorder Utility for Selenium Tests
Records screen during test execution using mss library
Saves as MP4 using imageio
"""
import mss
import threading
import time
from datetime import datetime
import os
from PIL import Image
import imageio
import numpy as np


class VideoRecorder:
    """Records screen activity during test execution"""
    
    def __init__(self, filename=None, fps=10.0, output_dir="videos"):
        """
        Initialize video recorder
        
        Args:
            filename: Output video filename (auto-generated if None)
            fps: Frames per second for recording
            output_dir: Directory to save videos
        """
        self.fps = fps
        self.output_dir = output_dir
        self.is_recording = False
        self.recording_thread = None
        self.frames = []
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Generate filename if not provided
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"test_recording_{timestamp}.mp4"
        
        # Ensure MP4 extension
        if not filename.endswith('.mp4'):
            filename = filename.replace('.gif', '.mp4')
        
        self.output_path = os.path.join(output_dir, filename)
        
    def start(self):
        """Start recording"""
        if self.is_recording:
            print("Recording already in progress")
            return
        
        print(f"📹 Starting video recording: {self.output_path}")
        print(f"   (Recording as MP4 at {self.fps} FPS)")
        self.is_recording = True
        self.frames = []
        
        # Start recording in separate thread
        self.recording_thread = threading.Thread(target=self._record)
        self.recording_thread.start()
        
    def _record(self):
        """Internal method to record frames"""
        frame_delay = 1.0 / self.fps
        
        # Create a new mss instance for this thread
        with mss.mss() as sct:
            monitor = sct.monitors[1]  # Primary monitor
            
            while self.is_recording:
                try:
                    # Capture screen
                    screenshot = sct.grab(monitor)
                    
                    # Convert to numpy array
                    frame = np.array(screenshot)
                    
                    # Convert BGRA to RGB
                    frame = frame[:, :, :3]
                    
                    # Resize to 1280x720 for better quality
                    img = Image.fromarray(frame)
                    img = img.resize((1280, 720), Image.Resampling.LANCZOS)
                    
                    # Store frame as numpy array
                    self.frames.append(np.array(img))
                    
                    # Wait for next frame
                    time.sleep(frame_delay)
                except Exception as e:
                    print(f"Error recording frame: {e}")
                    break
    
    def stop(self):
        """Stop recording"""
        if not self.is_recording:
            print("No recording in progress")
            return
        
        print("⏹️  Stopping video recording...")
        self.is_recording = False
        
        # Wait for recording thread to finish
        if self.recording_thread:
            self.recording_thread.join(timeout=5)
        
        # Save frames as MP4
        if self.frames:
            try:
                print(f"   Saving {len(self.frames)} frames as MP4...")
                # Save as MP4 using imageio with ffmpeg
                imageio.mimsave(
                    self.output_path,
                    self.frames,
                    fps=self.fps,
                    codec='libx264',
                    quality=8,
                    pixelformat='yuv420p'
                )
                print(f"✅ Video saved: {self.output_path}")
            except Exception as e:
                print(f"Error saving video: {e}")
        else:
            print("No frames recorded")
        
        return self.output_path
    
    def __enter__(self):
        """Context manager entry"""
        self.start()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.stop()
