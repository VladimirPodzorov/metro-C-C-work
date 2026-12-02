from flask import Blueprint, request, render_template

from flask_app.common.quota_create import req_to_db

quota = Blueprint("quota", __name__)

app = quota


@app.route("/quota", methods=["GET", "POST"])
def upload_file_view():
    if request.method == "POST":
        art_sub = request.form.get("art_sub")
        quota_qty = request.form.get("quota_qty")
        if art_sub and quota_qty:
            arts = art_sub.split(" ")
            q_qty = quota_qty.split(" ")
            result = req_to_db(arts, q_qty)
            context = "А в базе то ничегошеньки и нет"
            if result:
                context = str(result)
            return render_template("quota.html", context=context)
    return render_template("quota.html")
