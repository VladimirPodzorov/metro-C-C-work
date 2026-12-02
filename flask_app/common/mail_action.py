import csv
import re
import logging
import queue
import threading
from typing import Dict, List

from e_mail.mail_list import mail_dict

q = queue.Queue()

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
loger = logging.getLogger(__name__)

CMA104 = 500000
CMA_NF = 50000
CMA116 = 1000000
CMA161 = 1000000
CMA150 = 50000
CMA117 = 500000


class StockRequest:
    def __init__(
        self, request, store, supp, subsys, descr, qty, nnbp, order_reason, comments
    ):
        self.request = request
        self.store = store
        self.supp = supp
        self.subsys = subsys
        self.descr = descr
        self.qty = qty
        self.nnbp = nnbp
        self.order_reason = order_reason
        self.comments = comments


def deputy_store(ordering_mail: str):
    store_num = re.findall(r"\d*\.\d+|\d+", ordering_mail)
    store = [digit for digit in store_num]
    deputy_mail = f"deputysm.store{store[0]}@metro-cc.ru"
    return deputy_mail


def str_to_float(num: str) -> float:
    result = num.replace(" ", "").replace(",", ".")
    return float(result)


def get_dict_mail_lst(file):
    stock_requests = {}
    with open(f"{file}", "r") as csvfile:
        reader = csv.DictReader(csvfile, delimiter=";")
        cma_nf = [
            "213",
            "214",
            "215",
            "223",
            "216",
            "228",
            "238",
            "222",
            "230",
            "224",
            "218",
            "221",
            "231",
            "232",
        ]
        for row in reader:
            if (row["CMA"] in cma_nf or row["CMA"] == "150") and str_to_float(row["DELIV_NNBP"]) > CMA_NF:
                stock_request = StockRequest(
                    request=row["*LFD_NR"],
                    store=row["*DEST"],
                    supp=row["U_ORIG_SUPP"][2:7],
                    subsys=int(row["SUBSYS"]),
                    descr=row["Descr"],
                    qty=row["DELIV_QTY"].split(",")[0],
                    nnbp=row["DELIV_NNBP"],
                    order_reason=row["ORDER_REASON_DESC"],
                    comments=row["COMMENTS"],
                )
                if row["*DEST"] not in stock_requests:
                    stock_requests.setdefault(row["*DEST"], [stock_request])
                else:
                    stock_requests[row["*DEST"]].append(stock_request)
    loger.info(msg=f"Кол-во тц, которым отправить письма = {len(stock_requests)}")
    return stock_requests


def st_num(st) -> str:
    store_num = int(st[3:7])
    return str(store_num)


def worker():
    while True:
        func, args = q.get()
        try:
            func(*args)
        finally:
            q.task_done()


def sending_email(mail_dct: Dict) -> List[str]:
    from e_mail.mail import sent_email

    store = ["Получатели:"]
    threading.Thread(target=worker, daemon=True).start()
    for key, value in mail_dct.items():
        store.append(key)
        store_n = st_num(key)
        recipients = mail_dict[key]
        try:
            deputy = deputy_store(recipients[1])
            if deputy not in recipients:
                recipients.append(deputy)
        except BaseException as exc:
            loger.info(msg=exc)
        loger.info(msg=f"Получатели: {recipients}")
        q.put((sent_email, (value, recipients, store_n)))
    q.join()
    return store
