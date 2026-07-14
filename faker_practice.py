from faker import Faker
from openpyxl import Workbook
fake_data = Faker()
print(fake_data.name())

wb = Workbook()
ws = wb.active
fake_data = Faker()
