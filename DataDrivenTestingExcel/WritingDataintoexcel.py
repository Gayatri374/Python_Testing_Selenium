import openpyxl

# File-->Workbook--->Sheets-->Rows-->Cells

# Same Data
# file='C:\\Users\\Gpotadar\\Downloads\\Data.xlsx'
# workbook=openpyxl.load_workbook(file)
# sheet=workbook.active # if we have only sigle sheet then we use active
# # sheet=workbook['Sheet1'] - This we will use if we have multiple sheet
#
# for r in range(1,6):
#     for c in range(1,3):
#         sheet.cell(r,c).value='welcome'
#
# workbook.save(file)

# --------------------------------------------------------

# Multiple Data

file='C:\\Users\\Gpotadar\\Downloads\\TestData.xlsx'
workbook=openpyxl.load_workbook(file)
sheet=workbook.active # if we have only sigle sheet then we use active
# sheet=workbook['Sheet1'] - This we will use if we have multiple sheet

sheet.cell(1,1).value=123
sheet.cell(1,2).value='smith'
sheet.cell(1,3).value='QA'
sheet.cell(1,4).value='Bglr'


sheet.cell(2,1).value=456
sheet.cell(2,2).value='John'
sheet.cell(2,3).value='Dev'
sheet.cell(2,4).value='Mubai'


sheet.cell(3,1).value=456
sheet.cell(3,2).value='John'
sheet.cell(3,3).value='DA'
sheet.cell(3,4).value='Hyd'


workbook.save(file)
