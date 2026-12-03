import csv
import logging
import datetime
import os
from collections import defaultdict

from csv_reader import str_to_float

log = logging.getLogger(__name__)
check_dict = defaultdict(int)
NF_TARGET = 90


def cheack_cma(cma: str) -> int:
    non_food = [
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
        "231",
        "232",
    ]
    if cma == "117" or cma == "105":
        return 500000
    if cma in non_food:
        return 50000
    if cma == "150":
        return 50000


def cheack_sd(cma: str) -> int:
    non_food = [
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
        "232",
    ]
    nf = 95
    cosmetics = 70
    if cma == "117" or cma == "105" or cma == "150":
        return cosmetics
    if cma in non_food:
        return nf


def msg(sd, cma_target) -> str:
    return f"Указанное в реквесте количество по прогнозу продаж составляет {sd} дней покрытия, что выше текущего таргета {cma_target} дней продаж. Просьба разместить с меньшим кол-вом."


def reading_manual_csv(file_path: str):
    with open(f"{file_path}", "r") as file_csv:
        reason_code = ["4", "6", "8", "7", "98"]
        data = [
            [
                "APPROVAL_RESPONSE",
                "DELIV_DATE",
                "DELIV_QTY",
                "*DEST",
                "*ITEM",
                "*LFD_NR",
                "ORDER_REASON_CODE",
                "ORDER_REASON_DESC",
                "RELEASE_DATE",
                "REQUEST_TYPE",
                "RESPONSE_MESSAGE",
                "*SOURCE",
                "SUPPORD_GRPTYP",
                "SUPPORD_TYPE",
                "U_PHONE_FLAG",
            ]
        ]
        reader = csv.DictReader(file_csv, delimiter=";")
        check_dict = defaultdict(int)
        for row in reader:
            if row["ORDER_REASON_CODE"] not in reason_code:
                continue
            if (str_to_float(row["DELIV_NNBP"]) > cheack_cma(row["CMA"])) and (
                row["ORDER_REASON_CODE"] == "6" or row["ORDER_REASON_CODE"] == "8"
            ):
                continue
            elif row["U_ART_CLASS"] == "P2" and str_to_float(
                row["DELIV_NNBP"]
            ) < cheack_cma(row["CMA"]):
                log.info(row)
                data.append(
                    [
                        "APPROVE",
                        row["DELIV_DATE"],
                        row["DELIV_QTY"],
                        row["*DEST"],
                        row["*ITEM"],
                        row["*LFD_NR"],
                        row["ORDER_REASON_CODE"],
                        row["ORDER_REASON_DESC"],
                        row["RELEASE_DATE"],
                        row["REQUEST_TYPE"],
                        row["RESPONSE_MESSAGE"],
                        row["*SOURCE"],
                        row["SUPPORD_GRPTYP"],
                        row["SUPPORD_TYPE"],
                        row["U_PHONE_FLAG"],
                    ]
                )
                check_dict[row["*LFD_NR"]] += 1
            elif (str_to_float(row["DELIV_NNBP"]) < cheack_cma(row["CMA"])) and (
                row["ORDER_REASON_CODE"] == "6" or row["ORDER_REASON_CODE"] == "8"
            ):
                data.append(
                    [
                        "APPROVE",
                        row["DELIV_DATE"],
                        row["DELIV_QTY"],
                        row["*DEST"],
                        row["*ITEM"],
                        row["*LFD_NR"],
                        row["ORDER_REASON_CODE"],
                        row["ORDER_REASON_DESC"],
                        row["RELEASE_DATE"],
                        row["REQUEST_TYPE"],
                        row["RESPONSE_MESSAGE"],
                        row["*SOURCE"],
                        row["SUPPORD_GRPTYP"],
                        row["SUPPORD_TYPE"],
                        row["U_PHONE_FLAG"],
                    ]
                )
                check_dict[row["*LFD_NR"]] += 1
            elif row["DELIV_CovDur"]:
                if (
                    (
                        row["ORDER_REASON_CODE"] == "4"
                        or row["ORDER_REASON_CODE"] == "7"
                        or row["ORDER_REASON_CODE"] == "98"
                    )
                    and (str_to_float(row["DELIV_NNBP"]) < cheack_cma(row["CMA"]))
                    and (str_to_float(row["DELIV_CovDur"]) < cheack_sd(row["CMA"]))
                ):
                    data.append(
                        [
                            "APPROVE",
                            row["DELIV_DATE"],
                            row["DELIV_QTY"],
                            row["*DEST"],
                            row["*ITEM"],
                            row["*LFD_NR"],
                            row["ORDER_REASON_CODE"],
                            row["ORDER_REASON_DESC"],
                            row["RELEASE_DATE"],
                            row["REQUEST_TYPE"],
                            row["RESPONSE_MESSAGE"],
                            row["*SOURCE"],
                            row["SUPPORD_GRPTYP"],
                            row["SUPPORD_TYPE"],
                            row["U_PHONE_FLAG"],
                        ]
                    )
                    check_dict[row["*LFD_NR"]] += 1
                if (
                    row["ORDER_REASON_CODE"] == "4"
                    or row["ORDER_REASON_CODE"] == "7"
                    or row["ORDER_REASON_CODE"] == "98"
                ) and (str_to_float(row["DELIV_CovDur"]) > cheack_sd(row["CMA"])):
                    target = NF_TARGET
                    if row["CMA"] == "150":
                        target = "60"
                    data.append(
                        [
                            "REJECT",
                            row["DELIV_DATE"],
                            row["DELIV_QTY"],
                            row["*DEST"],
                            row["*ITEM"],
                            row["*LFD_NR"],
                            row["ORDER_REASON_CODE"],
                            row["ORDER_REASON_DESC"],
                            row["RELEASE_DATE"],
                            row["REQUEST_TYPE"],
                            msg(row["DELIV_CovDur"], target),
                            row["*SOURCE"],
                            row["SUPPORD_GRPTYP"],
                            row["SUPPORD_TYPE"],
                            row["U_PHONE_FLAG"],
                        ]
                    )
                    check_dict[row["*LFD_NR"]] += 1
        duble = [(key, value) for key, value in check_dict.items() if value > 1]
        log.warning(msg=f"Дубликаты: {duble}")
        approve = [elem[0] for elem in data].count("APPROVE")
        reject = [elem[0] for elem in data].count("REJECT")
        message = f"Дубликаты: {len(duble)} | APPROVE - {approve} | REJECT - {reject}"
        return data, message


def write_file(data, message):
    date = datetime.date.today()
    path_0 = os.path.abspath("C:/Users/vladimir.podzorov/Desktop/load_manual")
    path_1 = f"load_file_{date}.csv"
    path_2 = path_0 + "/" + path_1
    with open(path_2, "w", newline="") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerows(data)
    path = f"{path_2}"
    return {path: path, message: message}
