import csv
import math
from collections import defaultdict


def floor_to_base(number, base):
    return math.floor(number / base) * base


def check_to(place):
    result = []
    return result


def funk_w(a, fieldnames, st_d):
    sd = st_d
    d = defaultdict(int)
    counter = 0
    data = []
    dct_check = defaultdict(int)
    for r in a:
        if r["тц к перемещ"] == "1":
            st = r["store_no"]
            article = r["mikg_art_no"]
            stock = int(r["stock_pc"])
            fc = r["avg_sls_pc"].replace(",", ".")
            move_stock = 0
            move_to = []
            if r["куда"]:
                move_to = r["куда"].split(",")
            for art in a:
                if stock == 0 or stock < 0 or stock / float(fc) < st_d:
                    break
                elif (
                    art["mikg_art_no"] == article
                    and art["store_no"] != r["store_no"]
                    and art["store_no"] in move_to
                    and art["сц"] not in dct_check
                ):
                    sls = art["avg_sls_pc"].replace(",", ".")
                    tranzit = float(art["транзит"])
                    if sls == "":
                        sls = 0
                    if art["транзит"] == "":
                        tranzit = 0
                    tmp_qty = (
                        float(sls) * int(sd) - float(art["stock_pc"]) - int(tranzit)
                    )
                    qty = floor_to_base(tmp_qty, int(r["cbb"]))
                    if qty / int(r["cbb"]) < 2:
                        break
                    # qty = round(tmp_qty, 0)
                    # qty = int(r["stock_pc"])
                    # if int(r["stock_pc"]) % 2 == 0:
                    # qty = round(int(r["stock_pc"])/2, 0)
                    if art["сц"] in d:
                        qty -= d.get(art["сц"])
                    if qty > 0:
                        if qty > stock:
                            qty = floor_to_base(stock, int(r["cbb"]))
                        dct_check[art["сц"]] += 1
                        art["перемещение"] = qty
                        art["SD after push"] = (
                            float(art["stock_pc"]) + tranzit + qty
                        ) / float(sls)
                        art["from_to"] = f'{st} -> {art["store_no"]}'
                        art["ТЦ отправитель"] = st
                        data.append(art)
                        move_stock -= qty
                        stock -= qty
                        d[art["сц"]] += qty
                        art["flag"] = counter
            r["перемещение"] = move_stock
            r["flag"] = counter
            counter += 1
            r["SD after push"] = (stock + int(r["транзит"])) / float(fc)
            data.append(r)
    with open("moving.csv", "w", newline="") as new_csv:
        writer = csv.DictWriter(new_csv, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(data)
    return True


def non_food(a, fieldnames, st_d):
    sd = st_d
    counter = 0
    data = []
    dct_check = defaultdict(str)
    for r in a:
        d = defaultdict(int)
        colli = int(r["stock_pc"])
        st_pc = int(r["stock_pc"])
        if (
            r["тц к перемещ"] == "1"
            and r["global_active_status_cd"] == "3"
            and r["reason"] != "сезон"
            and colli > 3
        ):
            st = r["store_no"]
            article = r["mikg_art_no"]
            stock = int(r["stock_pc"])
            fc = r["avg_sls_pc"].replace(",", ".")
            move_stock = 0
            move_to = []
            ch = r["ch"]
            if r["куда"]:
                move_to = r["куда"].split(",")
                delitel = len(move_to)
            for art in a:
                scepka = None
                colli_store = len(move_to)
                if stock == 0 or stock < 0:
                    break
                elif (
                    art["mikg_art_no"] == article
                    and art["store_no"] != r["store_no"]
                    and art["store_no"] in move_to
                    and art["сц"] not in dct_check
                ):
                    sls = art["avg_sls_pc"].replace(",", ".")
                    if art["сц"] in dct_check:
                        scepka = dct_check.get(art["сц"])
                    if sls == "" or sls == "0":
                        sls = 0.0001
                    qty = stock
                    if colli_store == 1 or ch == "1":
                        qty = stock
                    else:
                        if int(r["stock_pc"]) % 2 == 0:
                            qty = round(int(r["stock_pc"]) / 2, 0)
                        else:
                            qty = round(int(r["stock_pc"]) / delitel, 0)
                    if art["сц"] in d:
                        qty -= d.get(art["сц"])
                    if qty > stock:
                        qty = stock
                    if qty > 0 and f'{st} -> {art["store_no"]}' != scepka:
                        dct_check[art["сц"]] = f'{st} -> {art["store_no"]}'
                        art["перемещение"] = qty
                        art["nnbp перемещ"] = qty * float(
                            art["unit_nnbp"].replace(",", ".")
                        )
                        art["SD after push"] = (float(art["stock_pc"]) + qty) / float(
                            sls
                        )
                        art["from_to"] = f'{st} -> {art["store_no"]}'
                        art["ТЦ отправитель"] = st
                        data.append(art)
                        move_stock -= qty
                        stock -= qty
                        d[art["сц"]] += qty
                        art["flag"] = counter
                        delitel -= 1
            r["перемещение"] = move_stock
            r["flag"] = counter
            counter += 1
            if abs(move_stock) != st_pc:
                r["flag2"] = "не переместился"
            data.append(r)
    with open("moving.csv", "w", newline="") as new_csv:
        writer = csv.DictWriter(new_csv, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(data)
    return True


def read_and_wr_csv(file, stock_days):
    sd = int(stock_days)
    dat = []
    fieldnames = None
    with open(f"{file}", "r") as csvfile:
        reader = csv.DictReader(csvfile, delimiter=";")
        fieldnames = reader.fieldnames
        for r in reader:
            dat.append(r)
    if non_food(dat, fieldnames, sd):
        answ = "Ну вот, как будто готово. Ты знаешь, где проверить."
        return answ
