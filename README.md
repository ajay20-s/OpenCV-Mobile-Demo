# VisionLab – OpenCV Mobile Demo

A mobile-friendly Flask app demonstrating OpenCV image processing.

## Features
- Face detection using a pre-trained Haar Cascade classifier
- Grayscale conversion
- Canny edge detection (with Gaussian blur)
- Gaussian blur
- Upload and process an image from a phone or computer

## Run locally (Windows)
```powershell
python -m venv venv
venv\\Scripts\\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Deploy on Render
1. Upload the project files to a GitHub repository (do not upload `venv`).
2. In Render, choose New + → Web Service and connect the repository.
3. Runtime: Python.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Deploy and open the public HTTPS URL on your phone.

## Interview demo
1. Open the deployed URL on your phone.
2. Upload a clear photo with front-facing faces.
3. Select Face detection. Explain that Haar Cascade locates face regions and draws bounding boxes; it does not identify people.
4. Try Grayscale and Edge detection.
5. Explain the flow: browser upload → Flask backend → OpenCV processing → result image returned to browser.

## Limitations
- This is a demonstration, not a production biometric system.
- Haar Cascade can miss faces that are small, turned sideways, poorly lit or partly covered.
- Render's filesystem is ephemeral on free web services. Result images are temporary and may disappear after a restart or redeploy. Do not upload sensitive/private photos.
