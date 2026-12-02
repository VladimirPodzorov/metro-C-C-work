# import csv
# import logging
# from typing import List
#
# from e_mail.mail import send_email
# from e_mail.mail_list import mail_dict
#
#
# logging.basicConfig(
#     level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
# )
# loger = logging.getLogger(__name__)
#
#
# CMA104 = 300000
# CMA110 = 300000
# CMA116 = 1000000
# CMA161 = 1000000
#
#
def str_to_float(num: str) -> float:
    result = num.replace(" ", "").replace(",", ".")
    #loger.info(f"return {result}")
    return float(result)
#
#
# def action_with_file(file) -> List:
#     with open(f"{file}", "r") as csvfile:
#         reader = csv.DictReader(csvfile, delimiter=";")
#         log_list = []
#         loger.info(*reader)
#         for row in reader:
#             a = row
#             loger.info(a)
#             if row["CMA"] == "104" and str_to_float(row["DELIV_NNBP"]) > CMA104:
#                 info = f'{row["CMA"]} - {row["*DEST"]} - {row["DELIV_NNBP"]}'
#                 log_list.append(info)
#                 recipients = mail_dict[f"{row['*DEST']}"]
#                 send_email(
#                     receiver=recipients,
#                     rub=CMA104,
#                     cma=row["CMA"],
#                     request=row["*LFD_NR"],
#                     store=row["*DEST"],
#                     descr=row["Descr"],
#                     qty=row["DELIV_QTY"],
#                     nnbp=row["DELIV_NNBP"],
#                     order_reason=row["ORDER_REASON_DESC"],
#                 )
#
#             if row["CMA"] == "116" and str_to_float(row["DELIV_NNBP"]) > CMA116:
#                 info = f'{row["CMA"]} - {row["*DEST"]} - {row["DELIV_NNBP"]}'
#                 log_list.append(info)
#                 recipients = mail_dict[f"{row['*DEST']}"]
#                 send_email(
#                     receiver=recipients,
#                     rub=CMA116,
#                     cma=row["CMA"],
#                     request=row["*LFD_NR"],
#                     store=row["*DEST"],
#                     descr=row["Descr"],
#                     qty=row["DELIV_QTY"],
#                     nnbp=row["DELIV_NNBP"],
#                     order_reason=row["ORDER_REASON_DESC"],
#                 )
#
#                 if row["CMA"] == "161" and str_to_float(row["DELIV_NNBP"]) > CMA161:
#                     info = f'{row["CMA"]} - {row["*DEST"]} - {row["DELIV_NNBP"]}'
#                     log_list.append(info)
#                     recipients = mail_dict[f"{row['*DEST']}"]
#                     send_email(
#                         receiver=recipients,
#                         rub=CMA161,
#                         cma=row["CMA"],
#                         request=row["*LFD_NR"],
#                         store=row["*DEST"],
#                         descr=row["Descr"],
#                         qty=row["DELIV_QTY"],
#                         nnbp=row["DELIV_NNBP"],
#                         order_reason=row["ORDER_REASON_DESC"],
#                     )
#
#                 if (row["CMA"] == "110" or row["CMA"] == 110) and str_to_float(
#                     row["DELIV_NNBP"]
#                 ) > CMA110:
#                     info = f'{row["CMA"]} - {row["*DEST"]} - {row["DELIV_NNBP"]}'
#                     log_list.append(info)
#                     loger.info(f"{row["CMA"]}")
#
#                     recipients = mail_dict[f"{row['*DEST']}"]
#                     send_email(
#                         receiver=recipients,
#                         rub=CMA110,
#                         cma=row["CMA"],
#                         request=row["*LFD_NR"],
#                         store=row["*DEST"],
#                         descr=row["Descr"],
#                         qty=row["DELIV_QTY"],
#                         nnbp=row["DELIV_NNBP"],
#                         order_reason=row["ORDER_REASON_DESC"],
#                     )
#
#         return log_list
