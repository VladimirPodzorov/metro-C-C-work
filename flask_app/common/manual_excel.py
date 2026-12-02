from openpyxl import load_workbook
import xlwings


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
