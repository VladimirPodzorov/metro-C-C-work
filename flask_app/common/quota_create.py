import csv
import math
from typing import List
import datetime
import os

from flask_app.database.crud import get_items, get_supp
from flask_app.database.sql import get_sql_query


class QuotaArt:
    def __init__(self, disc, eff, item, loc, quota_qty, quota_qty_left, new_line_sw):
        self.disc = disc
        self.eff = eff
        self.item = item
        self.loc = loc
        self.quota_qty = quota_qty
        self.quota_qty_left = quota_qty_left
        self.new_line_sw = new_line_sw
        self.u_comment = None

    def to_dict(self):
        return {
            "*DISC": self.disc,
            "EFF": self.eff,
            "*ITEM": self.item,
            "*LOC": self.loc,
            "QUOTA_QTY": self.quota_qty,
            "QUOTA_QTY_LEFT": self.quota_qty_left,
            "NEW_LINE_SW": self.new_line_sw,
            "U_COMMENT": self.u_comment,
        }


def write_file(obj_lst: List):
    fieldnames = [
        "*DISC",
        "EFF",
        "*ITEM",
        "*LOC",
        "QUOTA_QTY",
        "QUOTA_QTY_LEFT",
        "NEW_LINE_SW",
        "U_COMMENT",
    ]
    data = [obj.to_dict() for obj in obj_lst]
    name_supp = data[0]["*LOC"]
    date = datetime.date.today()
    path_0 = os.path.abspath("C:/Users/vladimir.podzorov/Desktop/QUOTA")
    path_1 = f"quota_{name_supp}_{date}.csv"
    path_2 = path_0 + "/" + path_1
    with open(path_2, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(data)
    return path_2


def req_to_db(arts, q_qty):
    quota_arts = []
    sup = get_supp(arts[0])
    if sup:
        eff, disc = get_sql_query(sup)
        for art, qty in zip(arts, q_qty):
            resp_db = get_items(art)
            for indx in resp_db:
                qty_q = math.floor(int(qty) / indx[1])
                quot_art = QuotaArt(
                    disc=disc,
                    eff=eff,
                    item=indx[0],
                    loc=indx[2],
                    quota_qty=qty_q,
                    quota_qty_left=qty_q,
                    new_line_sw="1",
                )
                quota_arts.append(quot_art)
        result = write_file(quota_arts)
        return result
