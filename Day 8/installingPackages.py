from openpyxl import Workbook
from colorama import Fore, Back, Style

color = Fore.RED + Back.WHITE
print(color + "Hello world")
print(Style.RESET_ALL + "Back to normal")

wb = Workbook()
print(wb.active.title)

