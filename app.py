from flask import Flask, render_template, request
import os

from models.mood_detector import detect_mood
from models.waveform import generate_waveform

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        if "song" not in request.files:
            return "No file selected"

        song = request.files["song"]

        if song.filename == "":
            return "Please select a file"

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            song.filename
        )

        song.save(filepath)

        mood = detect_mood(filepath)

        generate_waveform(filepath)

        return render_template(
            "result.html",
            mood=mood,
            filename=song.filename
        )

    return render_template("upload.html")


if __name__ == "__main__":
    app.run(debug=True)