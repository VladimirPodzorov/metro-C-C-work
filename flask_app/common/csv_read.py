import csv
import re

from e_mail.mail import text_check
from e_mail.mail_list import mail_dict

CMA104 = 500000
CMA_NF = 50000
CMA116 = 1000000
CMA161 = 1000000
CMA150 = 50000
CMA117 = 500000


def deputy_store(ordering_mail: str):
    store_num = re.findall(r"\d*\.\d+|\d+", ordering_mail)
    store = [digit for digit in store_num]
    deputy_mail = f"deputysm.store{store[0]}@metro-cc.ru"
    return deputy_mail


def get_text(*args, **kwargs):
    text = (
        f'Request: {kwargs["request"]}\n'
        f'Store: {kwargs["store"]}\n'
        f'Supplier: {kwargs["supp"]}\n'
        f'Subsys: {kwargs["subsys"]}\n'
        f'Descr: {kwargs["descr"]}\n'
        f'Box qty: {kwargs["qty"]}\n'
        f'Deliv NNBP: {kwargs["nnbp"]}\n'
        f'Order_reason: {kwargs["order_reason"]}\n'
        f'Comments: {kwargs["comments"]}\n'
        f"\n"
        f'Получатели: {kwargs["recipients"]}'
    )
    answer = text.split("\n")
    return answer


def str_to_float(num: str) -> float:
    result = num.replace(" ", "").replace(",", ".")
    return float(result)


def action_with_file(file):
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
        context = []
        for row in reader:
            if row["CMA"] in cma_nf and str_to_float(row["DELIV_NNBP"]) > CMA_NF:
                recipients = mail_dict[f"{row['*DEST']}"]
                eml = mail_dict[row["*DEST"]]
                deputy = deputy_store(eml[1])
                if deputy not in recipients:
                    recipients.append(deputy)
                context.append(
                    get_text(
                        receiver=recipients,
                        rub=CMA_NF,
                        cma=row["CMA"],
                        request=row["*LFD_NR"],
                        store=row["*DEST"],
                        supp=row["U_ORIG_SUPP"][2:7],
                        subsys=int(row["SUBSYS"]),
                        descr=row["Descr"],
                        qty=row["DELIV_QTY"].split(",")[0],
                        nnbp=row["DELIV_NNBP"],
                        order_reason=row["ORDER_REASON_DESC"],
                        comments=row["COMMENTS"],
                        recipients=recipients,
                    )
                )
            if row["CMA"] == "104" and str_to_float(row["DELIV_NNBP"]) > CMA104:
                recipients = mail_dict[f"{row['*DEST']}"]
                eml = mail_dict[row["*DEST"]]
                deputy = deputy_store(eml[1])
                if deputy not in recipients:
                    recipients.append(deputy)
                context.append(
                    get_text(
                        receiver=recipients,
                        rub=CMA104,
                        cma=row["CMA"],
                        request=row["*LFD_NR"],
                        store=row["*DEST"],
                        supp=row["U_ORIG_SUPP"][2:7],
                        subsys=int(row["SUBSYS"]),
                        descr=row["Descr"],
                        qty=row["DELIV_QTY"].split(",")[0],
                        nnbp=row["DELIV_NNBP"],
                        order_reason=row["ORDER_REASON_DESC"],
                        commrnts=row["COMMENTS"],
                        recipients=recipients,
                    )
                )

            if row["CMA"] == "116" and str_to_float(row["DELIV_NNBP"]) > CMA116:
                recipients = mail_dict[f"{row['*DEST']}"]
                eml = mail_dict[row["*DEST"]]
                deputy = deputy_store(eml[1])
                if deputy not in recipients:
                    recipients.append(deputy)
                context.append(
                    get_text(
                        receiver=recipients,
                        rub=CMA116,
                        cma=row["CMA"],
                        request=row["*LFD_NR"],
                        store=row["*DEST"],
                        supp=row["U_ORIG_SUPP"][2:7],
                        subsys=int(row["SUBSYS"]),
                        descr=row["Descr"],
                        qty=row["DELIV_QTY"].split(",")[0],
                        nnbp=row["DELIV_NNBP"],
                        order_reason=row["ORDER_REASON_DESC"],
                        comments=row["COMMENTS"],
                        recipients=recipients,
                    )
                )

            if row["CMA"] == "161" and str_to_float(row["DELIV_NNBP"]) > CMA161:
                recipients = mail_dict[f"{row['*DEST']}"]
                eml = mail_dict[row["*DEST"]]
                deputy = deputy_store(eml[1])
                if deputy not in recipients:
                    recipients.append(deputy)
                context.append(
                    get_text(
                        receiver=recipients,
                        rub=CMA161,
                        cma=row["CMA"],
                        request=row["*LFD_NR"],
                        store=row["*DEST"],
                        supp=row["U_ORIG_SUPP"][2:7],
                        subsys=int(row["SUBSYS"]),
                        descr=row["Descr"],
                        qty=row["DELIV_QTY"].split(",")[0],
                        nnbp=row["DELIV_NNBP"],
                        order_reason=row["ORDER_REASON_DESC"],
                        comments=row["COMMENTS"],
                        recipients=recipients,
                    )
                )
            if row["CMA"] == "150" and str_to_float(row["DELIV_NNBP"]) > CMA150:
                recipients = mail_dict[f"{row['*DEST']}"]
                eml = mail_dict[row["*DEST"]]
                deputy = deputy_store(eml[1])
                if deputy not in recipients:
                    recipients.append(deputy)
                context.append(
                    get_text(
                        receiver=recipients,
                        rub=CMA150,
                        cma=row["CMA"],
                        request=row["*LFD_NR"],
                        store=row["*DEST"],
                        supp=row["U_ORIG_SUPP"][2:7],
                        subsys=int(row["SUBSYS"]),
                        descr=row["Descr"],
                        qty=row["DELIV_QTY"].split(",")[0],
                        nnbp=row["DELIV_NNBP"],
                        order_reason=row["ORDER_REASON_DESC"],
                        comments=row["COMMENTS"],
                        recipients=recipients,
                    )
                )
            if row["CMA"] == "117" and str_to_float(row["DELIV_NNBP"]) > CMA117:
                recipients = mail_dict[f"{row['*DEST']}"]
                eml = mail_dict[row["*DEST"]]
                deputy = deputy_store(eml[1])
                if deputy not in recipients:
                    recipients.append(deputy)
                context.append(
                    get_text(
                        receiver=recipients,
                        rub=CMA117,
                        cma=row["CMA"],
                        request=row["*LFD_NR"],
                        store=row["*DEST"],
                        supp=row["U_ORIG_SUPP"][2:7],
                        subsys=int(row["SUBSYS"]),
                        descr=row["Descr"],
                        qty=row["DELIV_QTY"].split(",")[0],
                        nnbp=row["DELIV_NNBP"],
                        order_reason=row["ORDER_REASON_DESC"],
                        comments=row["COMMENTS"],
                        recipients=recipients,
                    )
                )
            if row["CMA"] == "110" and str_to_float(row["DELIV_NNBP"]) > 300:
                recipients = mail_dict[f"{row['*DEST']}"]
                eml = mail_dict[row["*DEST"]]
                deputy = deputy_store(eml[1])
                if deputy not in recipients:
                    recipients.append(deputy)
                context.append(
                    get_text(
                        receiver=recipients,
                        rub=300,
                        cma=row["CMA"],
                        request=row["*LFD_NR"],
                        store=row["*DEST"],
                        supp=row["U_ORIG_SUPP"][2:7],
                        subsys=int(row["SUBSYS"]),
                        descr=row["Descr"],
                        qty=row["DELIV_QTY"].split(",")[0],
                        nnbp=row["DELIV_NNBP"],
                        order_reason=row["ORDER_REASON_DESC"],
                        comments=row["COMMENTS"],
                        recipients=recipients,
                    )
                )
        return context
