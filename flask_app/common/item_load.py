import csv

from flask_app.database.crud import add_items


class Item:
    def __init__(self, item, mgb, subsys, descr, bundle_qty, orig_supp, supp_name):
        self.item = item
        self.mgb = mgb
        self.subsys = subsys
        self.descr = descr
        self.bundle_qty = bundle_qty
        self.orig_supp = orig_supp
        self.supp_name = supp_name

    def to_dict(self):
        return {
            "item": self.item,
            "mgb": self.mgb,
            "subsys": self.subsys,
            "descr": self.descr,
            "bundle_qty": self.bundle_qty,
            "orig_supp": self.orig_supp,
            "supp_name": self.supp_name,
        }


def read_and_wr_items(file):
    items = []
    fieldnames = None
    with open(f"{file}", "r") as csvfile:
        reader = csv.DictReader(csvfile, delimiter=";")
        fieldnames = reader.fieldnames
        for r in reader:
            bundle = r["U_BUNDLE_QTY"].split(",")[0]
            items.append(
                Item(
                    item=r["*Item"],
                    mgb=r["U_MGB"],
                    subsys=r["U_ITEM_SUBSYS"],
                    descr=r["Descr"],
                    bundle_qty=int(bundle),
                    orig_supp=r["U_ORIG_SUPP"],
                    supp_name=r["U_ORIG_SUPP_DESC"],
                )
            )
    lst_items = [item.to_dict() for item in items]
    result = add_items(lst_items)
    if result:
        return str(result)
