from datetime import date, timedelta
from openpyxl import load_workbook
import xlwings

from flask_app.common.grafik import schedule


class Order:
    def __init__(
        self, suppl_no, suppl_name, platform, cma, art_no, art_name, qty_box, date_on_rc
    ):
        self.suppl_no = suppl_no
        self.suppl_name = suppl_name
        self.platform = platform
        self.cma = cma
        self.art_no = art_no
        self.art_name = art_name
        self.qty_box = qty_box
        self.date_on_rc = date_on_rc

    def __str__(self):
        return f"{self.art_no}, {self.art_name}, {self.qty_box}"


def retrieve_data(excel_file):
    excel_app = xlwings.App(visible=False)
    excel_book = excel_app.books.open(excel_file)
    excel_book.save()
    excel_book.close()
    excel_app.quit()
    data = []
    wb = load_workbook(filename=excel_file, data_only=True)
    sheet = wb["Data"]
    sup_no_range = sheet["H"]
    sup_name_range = sheet["I"]
    art_range = sheet["P"]
    art_name_range = sheet["AD"]
    box_range = sheet["AI"]
    platform_range = sheet["J"]
    date_range = sheet["M"]

    arts = set(cell.value for cell in art_range if isinstance(cell.value, int))

    for article in arts:
        temp_dict = {
            "suppl_no": None,
            "suppl_name": None,
            "platform": "RU02",
            "cma": "104",
            "art_no": None,
            "art_name": None,
            "qty_box": None,
            "date_on_rc": None,
        }
        for idx, art in enumerate(art_range):
            if (
                isinstance(art.value, int)
                and platform_range[idx].value == 55555
                and art.value == article
            ):
                if temp_dict["art_no"] is None:
                    temp_dict["suppl_no"] = sup_no_range[idx].value
                    temp_dict["suppl_name"] = sup_name_range[idx].value
                    temp_dict["art_no"] = art.value
                    temp_dict["art_name"] = art_name_range[idx].value
                    temp_dict["qty_box"] = box_range[idx].value
                    date_on_rc = date_range[idx].value + timedelta(
                        days=schedule.get(sup_no_range[idx].value)
                    )
                    temp_dict["date_on_rc"] = date_on_rc.date()
                else:
                    temp_dict["qty_box"] += box_range[idx].value
        data.append(temp_dict)

    orders = [
        Order(
            suppl_no=key["suppl_no"],
            suppl_name=key["suppl_name"],
            platform=key["platform"],
            cma=key["cma"],
            art_no=key["art_no"],
            art_name=key["art_name"],
            qty_box=key["qty_box"],
            date_on_rc=key["date_on_rc"],
        )
        for key in data
    ]
    return orders
