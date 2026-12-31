import os, uuid
from pathlib import Path
import cv2
import numpy as np
from flask import Flask, render_template, request, url_for

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "static" / "results"
RESULTS.mkdir(parents=True, exist_ok=True)
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024
ALLOWED = {"png", "jpg", "jpeg", "webp"}

def process(image, operation):
    if operation == "grayscale":
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), "Grayscale", "Converted the colour image into shades of grey."
    if operation == "edges":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        return cv2.Canny(blur, 100, 200), "Edge detection", "Applied Gaussian blur followed by Canny edge detection."
    if operation == "blur":
        return cv2.GaussianBlur(image, (9, 9), 0), "Gaussian blur", "Softened image details using a Gaussian filter."
    if operation == "faces":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(path)
        if detector.empty():
            raise RuntimeError("Could not load the Haar Cascade classifier.")
        faces = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        output = image.copy()
        for x, y, w, h in faces:
            cv2.rectangle(output, (x, y), (x+w, y+h), (40, 210, 90), 3)
            cv2.putText(output, "Face", (x, max(24, y-8)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (40, 210, 90), 2)
        return output, "Face detection", f"Detected {len(faces)} face(s) using Haar Cascade."
    raise ValueError("Choose a valid operation.")

@app.route("/", methods=["GET", "POST"])
def index():
    result = error = details = None
    if request.method == "POST":
        file = request.files.get("image")
        operation = request.form.get("operation", "faces")
        if not file or not file.filename:
            error = "Please choose an image."
        elif "." not in file.filename or file.filename.rsplit(".", 1)[1].lower() not in ALLOWED:
            error = "Upload a PNG, JPG, JPEG or WEBP image."
        else:
            try:
                data = np.frombuffer(file.read(), np.uint8)
                image = cv2.imdecode(data, cv2.IMREAD_COLOR)
                if image is None:
                    raise ValueError("The uploaded file is not a readable image.")
                h, w = image.shape[:2]
                if w * h > 20_000_000:
                    raise ValueError("Image is too large. Please use an image under 20 megapixels.")
                output, title, explanation = process(image, operation)
                name = uuid.uuid4().hex + ".jpg"
                if not cv2.imwrite(str(RESULTS / name), output):
                    raise ValueError("Could not save the processed image.")
                result = url_for("static", filename="results/" + name)
                details = {"title": title, "explanation": explanation, "width": w, "height": h}
            except Exception as exc:
                error = str(exc)
    return render_template("index.html", result=result, error=error, details=details)

@app.errorhandler(413)
def too_large(_):
    return render_template("index.html", result=None, error="File is too large. Maximum upload size is 8 MB.", details=None), 413

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
