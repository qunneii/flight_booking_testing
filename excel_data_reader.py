import openpyxl
from typing import List, Dict

class ExcelDataReader:
    @staticmethod
    def read_excel_data(file_path: str, sheet_name: str) -> List[Dict[str, str]]:
        test_data = []
        
        try:
            workbook = openpyxl.load_workbook(file_path)
            if sheet_name not in workbook.sheetnames:
                raise ValueError(f"Sheet '{sheet_name}' not found in workbook")
            
            sheet = workbook[sheet_name]
            headers = []
            print("=== Reading Excel Headers ===")
            for cell in sheet[1]:
                if cell.value:
                    header = str(cell.value)
                    headers.append(header)
                    print(f"Header: {header}")
            print("\n=== Reading Test Data ===")
            for row_num, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=1):
                if any(row):
                    row_data = {}
                    for i, header in enumerate(headers):
                        cell_value = row[i] if i < len(row) else ""
                        row_data[header] = str(cell_value) if cell_value is not None else ""
                    test_data.append(row_data)
                    print(f"Test Case {row_num}: {row_data}")
            
            print(f"\n✓ Successfully read {len(test_data)} test cases from Excel")
            print(f"✓ Headers: {headers}")
            
            workbook.close()
            
        except Exception as e:
            print(f"✗ Error reading Excel file: {str(e)}")
            raise
        
        return test_data