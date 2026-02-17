Setup Instructions (Step-by-Step)
1️⃣ Install OBS Studio

Download and install OBS:

https://obsproject.com/

2️⃣ Install DroidCam (Android → Mac)

Install DroidCam app on your Android phone

Install DroidCam Client for macOS

Connect phone via Wi-Fi or USB

Confirm camera feed appears in OBS

3️⃣ Start OBS Virtual Camera

Open OBS

Add DroidCam as a video source

Click Start Virtual Camera

Keep OBS running

macOS will now see OBS Virtual Camera as a webcam

4️⃣ Create Python Virtual Environment

From project folder:

python3 -m venv .venv
source .venv/bin/activate


You should see:

(.venv)

5️⃣ Install Dependencies
pip install mediapipe==0.10.9 opencv-python numpy

6️⃣ Verify MediaPipe Installation
python

import mediapipe as mp
print(mp.__version__)
print(mp.solutions.hands)


Exit:

exit()

7️⃣ Run the Application

⚠️ Important: Use python, NOT python3

python air_writing.py

🎮 Controls & Gestures
Action	Gesture / Key
✍️ Draw	Index finger up
🧽 Erase	Index + Middle fingers up
🧹 Clear canvas	Press C
❌ Quit	Press Q
❗ Common Issues & Fixes
❌ Camera not detected

✔ Make sure:

OBS is running

Virtual Camera is ON

DroidCam feed is visible in OBS

❌ mediapipe has no attribute solutions

✔ Fix:

pip install mediapipe==0.10.9


✔ Always run using:

python air_writing.py

❌ Black screen or crash

✔ Ensure:

Canvas is created using np.zeros_like(frame)

OBS Virtual Camera is index 0 (default on macOS)

🚀 Future Improvements (Optional)

🎨 Color switching gestures

✊ Fist gesture = clear canvas

💾 Save drawing as PNG

✨ Stroke smoothing

⚡ FPS counter

🙌 Credits

Built using:

Google MediaPipe

OpenCV

OBS Studio

📜 License

Free to use for learning and personal projects.