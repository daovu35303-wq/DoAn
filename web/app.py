from flask import Flask, render_template, request
import os
from src.convert import binary_to_image
from src.predict import predict_image
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
app = Flask(__name__)
UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        file = request.files["file"]

        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        img_path = path + ".png"
        binary_to_image(path, img_path)

        result = predict_image(img_path)

    return render_template("index.html", result=result)
print(app.template_folder)
app.run(debug=True)