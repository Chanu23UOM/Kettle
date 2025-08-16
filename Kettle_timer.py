import tkinter as tk
from tkinter import messagebox
import time
import threading
from PIL import Image, ImageTk  # For animated GIF support

class KettleTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kettle Timer")
        self.root.geometry("300x350")

        # Title label
        self.title_label = tk.Label(root, text="Kettle Timer", font=("Helvetica", 16))
        self.title_label.pack(pady=10)

        # Normal Kettle Timer Button
        self.normal_button = tk.Button(root, text="Normal Kettle (2 mins)", bg="#ADD8E6", font=("Helvetica", 12), command=lambda: self.start_timer(2))
        self.normal_button.pack(pady=10)

        # High Kettle Timer Button
        self.high_button = tk.Button(root, text="High Kettle (4 mins)", bg="#4682B4", font=("Helvetica", 12), fg="white", command=lambda: self.start_timer(4))
        self.high_button.pack(pady=10)

        # Timer Status Label
        self.status_label = tk.Label(root, text="Timer not started", font=("Helvetica", 12))
        self.status_label.pack(pady=10)

        # Kettle Animation Label (GIF)
        self.kettle_animation_label = tk.Label(root)
        self.kettle_animation_label.pack(pady=10)

        # Load the GIF
        self.load_animation()

        self.animation_running = False  # Flag to control animation

    def load_animation(self):
        """Load animated GIF and prepare frames."""
        try:
            self.kettle_gif = Image.open("boiling_kettle.gif")  # Load GIF
            self.frames = []
            for i in range(self.kettle_gif.n_frames):
                self.kettle_gif.seek(i)
                frame = self.kettle_gif.copy()
                self.frames.append(ImageTk.PhotoImage(frame))
        except Exception as e:
            print("Error loading GIF:", e)
            self.frames = []

    def start_timer(self, minutes):
        """Start the countdown timer."""
        self.status_label.config(text="Timer running...")
        
        # Start the animation if GIF is loaded
        if self.frames:
            self.animation_running = True
            self.animate_gif(0)

        # Start a separate thread for the timer
        threading.Thread(target=self.countdown, args=(minutes,)).start()

    def animate_gif(self, frame_index):
        """Loop through GIF frames for animation."""
        if self.animation_running and self.frames:
            frame = self.frames[frame_index]
            self.kettle_animation_label.config(image=frame)
            frame_index = (frame_index + 1) % len(self.frames)
            self.root.after(100, self.animate_gif, frame_index)  # Adjust animation speed if needed

    def countdown(self, minutes):
        """Countdown timer logic."""
        seconds = minutes * 60
        while seconds > 0:
            mins, secs = divmod(seconds, 60)
            self.status_label.config(text=f"Time left: {mins:02}:{secs:02}")
            time.sleep(1)
            seconds -= 1

        # Timer finished
        self.status_label.config(text="Kettle is boiled!")
        self.animation_running = False  # Stop animation
        self.kettle_animation_label.config(image="")  # Hide the animation
        messagebox.showinfo("Kettle Timer", "Your kettle is boiled!")

if __name__ == "__main__":
    root = tk.Tk()
    app = KettleTimerApp(root)
    root.mainloop()
