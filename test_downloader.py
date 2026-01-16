from youtube_downloader import download_audio, download_video
import os

class MockStringVar:
    def __init__(self):
        self._value = ""
    def get(self):
        return self._value
    def set(self, value):
        self._value = value

def run_test():
    # Mock tkinter variables
    url = MockStringVar()
    name = MockStringVar()

    # Mock tkinter widgets
    class MockWidget:
        def __init__(self):
            self.state = "normal"
            self.value = 0
        def __setitem__(self, key, value):
            if key == 'state':
                self.state = value
            elif key == 'value':
                self.value = value
        def update_idletasks(self):
            pass

    progress = MockWidget()
    screen = MockWidget()
    vb = MockWidget()
    ab = MockWidget()

    # Test single video download
    print("Testing single video download...")
    url.set("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    name.set("test_video")
    download_video(url, name, progress, screen, vb, ab)
    print("Single video download test complete.")

    # Test playlist download
    print("Testing playlist download...")
    url.set("https://www.youtube.com/playlist?list=PLw-VjHDlSE_Hl_n720QcwP58n6u-M5-a")
    name.set("") # Let the script fetch the title
    download_audio(url, name, progress, screen, vb, ab)
    print("Playlist download test complete.")

if __name__ == "__main__":
    run_test()
    print("Test script executed without errors.")
