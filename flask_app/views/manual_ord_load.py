import os

from flask import Blueprint, request, render_template, current_app
from werkzeug.utils import secure_filename

from flask_app.common.manual_req import reading_manual_csv, write_file

manual_upload = Blueprint("import-manual", __name__)

app = manual_upload


@app.route("/imp-man", methods=["GET", "POST"])
def upload_file_view():
    if request.method == "POST":
        if "file" not in request.files:
            render_template("imp-man.html")
        file = request.files["file"]
        filename = secure_filename(file.filename)
        if filename.endswith(".csv"):
            path_tofile = os.path.join(
                current_app.config["UPLOAD_FOLDER"] + "/manual_orders", filename
            )
            file.save(path_tofile)
            data, message = reading_manual_csv(path_tofile)
            context = write_file(data, message)
            return render_template("manual-orders.html", context=context)

    return render_template("imp-man.html")
