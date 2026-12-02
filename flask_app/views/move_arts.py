import os

from flask import Blueprint, request, render_template, current_app
from werkzeug.utils import secure_filename

from flask_app.common.move_art import read_and_wr_csv

move_arts = Blueprint("move-arts", __name__)

app = move_arts


@app.route("/move-arts", methods=["GET", "POST"])
def upload_file_view():
    if request.method == "POST":
        if "file" not in request.files:
            render_template("move-arts.html")
        file = request.files["file"]
        filename = secure_filename(file.filename)
        sd = request.form.get("sd")
        if filename.endswith(".csv"):
            path_tofile = os.path.join(
                current_app.config["UPLOAD_FOLDER"] + "/manual_orders", filename
            )
            file.save(path_tofile)
            text = read_and_wr_csv(path_tofile, sd)
            return render_template("answ-move.html", text=text)

    return render_template("move-arts.html")
