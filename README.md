# PawPilot
Control a simulated Unitree Go1 robot dog (MuJoCo) with hand gestures.

## Desktop app (webcam)
Windows: double-click `START.bat`. Other systems (Python 3.9 to 3.12):

    pip install -r requirements.txt
    python setup_check.py
    python main.py          # add --keyboard if you have no webcam

Gestures: 1 finger back, 2 sit, 3 jump, 4 or 5 forward, fist stop.

## Web app (buttons only)
    pip install streamlit==1.41.1
    streamlit run web.py

## GitHub and deploy
    git init -b main && git add . && git commit -m "PawPilot"
    git remote add origin https://github.com/YOUR_NAME/pawpilot.git
    git push -u origin main

Render: New > Blueprint > pick the repo. Docker: `docker build -t pawpilot . && docker run -p 8501:8501 pawpilot`
