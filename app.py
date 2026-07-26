import os

from flask import Flask, render_template, request, flash
from werkzeug.utils import secure_filename

from config import Config
from utils.pdf_reader import extract_pdf
from utils.prompts import (
    SUMMARY_PROMPT,
    KEYPOINTS_PROMPT,
    KEYWORDS_PROMPT,
    FAQ_PROMPT
)
from utils.summarizer import generate_response
from utils.pdf_reader import extract_pdf 
from flask import send_file

app = Flask(__name__)
app.config.from_object(Config)

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs(app.config["OUTPUT_FOLDER"], exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():

    pdf = request.files["pdf"]

    operation = request.form["operation"]

    filename = secure_filename(pdf.filename)

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    pdf.save(filepath)

    pdf_data = extract_pdf(filepath)

    text = pdf_data["text"]

    if operation == "summary":
        prompt = SUMMARY_PROMPT.format(text=text)

    elif operation == "keypoints":
        prompt = KEYPOINTS_PROMPT.format(text=text)

    elif operation == "keywords":
        prompt = KEYWORDS_PROMPT.format(text=text)

    else:
        prompt = FAQ_PROMPT.format(text=text)

    result = generate_response(prompt)

    return render_template(
        "result.html",
        filename=filename,
        result=result,
        operation=operation,
        pages=pdf_data["pages"],
        words=pdf_data["words"],
        characters=pdf_data["characters"],
        reading_time=pdf_data["reading_time"]
    )




if __name__ == "__main__":
    app.run(debug=True)