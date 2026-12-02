import os

from flask import Blueprint, request, render_template, current_app
from werkzeug.utils import secure_filename

from flask_app.common.item_load import read_and_wr_items

items_upload = Blueprint("items-upload", __name__)

app = items_upload


@app.route("/items-upload", methods=["GET", "POST"])
def upload_items_view():
    if request.method == "POST":
        if "file" not in request.files:
            render_template("items-upload.html")
        file = request.files["file"]
        filename = secure_filename(file.filename)
        if filename.endswith(".csv"):
            path_tofile = os.path.join(
                current_app.config["UPLOAD_FOLDER"] + "/item_fe", filename
            )
            file.save(path_tofile)
            context = read_and_wr_items(path_tofile)
            return render_template("items-was-added.html", context=context)

    return render_template("items-upload.html")
