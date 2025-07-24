import openpyxl

# File-->Workbook--->Sheets-->Rows-->Cells


file='C:\\Users\\Gpotadar\\Downloads\\data for selenium.xlsx'
workbook=openpyxl.load_workbook(file)
sheet=workbook['Sheet1']

# count number of rows in excel sheet
rows=sheet.max_row
# count number of columns in excel sheet
cols=sheet.max_column

for r in range(1,rows+1):
    for c in range(1,cols+1):
        print(sheet.cell(r,c).value,end='                      ')
    print()