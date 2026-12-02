import logging
import os

from flask import Blueprint, request, render_template, current_app
from werkzeug.utils import secure_filename

from flask_app.common.csv_read import action_with_file
from flask_app.common.excel_read import retrieve_data
from flask_app.common.mail_action import get_dict_mail_lst, sending_email

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
loger = logging.getLogger(__name__)

upload_file = Blueprint("upload_file", __name__)

app = upload_file


@app.route("/", methods=["GET", "POST"])
def upload_file_view():
    if request.method == "POST":
        if "file" not in request.files:
            render_template("import_file.html")
        file = request.files["file"]
        filename = secure_filename(file.filename)
        loger.info(f"{filename}")
        if filename.endswith(".csv"):
            path_tofile = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
            file.save(path_tofile)
            #send_to = get_dict_mail_lst(path_tofile)
            #sending_email(send_to)
            context = action_with_file(path_tofile)
            return render_template("import-200.html", context=context)
        if filename.endswith(".xlsm"):
            path_tofile = os.path.join(
                current_app.config["UPLOAD_FOLDER"] + "/excel", filename
            )
            file.save(path_tofile)
            context = retrieve_data(path_tofile)
            return render_template("order-table.html", context=context)

    return render_template("import_file.html")
