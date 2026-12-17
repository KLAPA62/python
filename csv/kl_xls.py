from openpyxl import load_workbook
from pathlib import Path


def read_excel(file_path, sheet_name=None):

    file = Path(file_path)

    # Fájl ellenőrzése
    if not file.exists():
        print(f"HIBA: A fájl nem található: {file}")
        return

    # Excel megnyitása
    wb = load_workbook(filename=file, read_only=True, data_only=True)

    try:
        # Munkalapok listázása
        print("\nMunkalapok:")
        for sheet in wb.sheetnames:
            print(f" - {sheet}")

        # Munkalap kiválasztása
        if sheet_name:
            ws = wb[sheet_name]
        else:
            ws = wb.active

        print(f"\nAktuális munkalap: {ws.title}")

        # Méretek
        print(f"Sorok száma: {ws.max_row}")
        print(f"Oszlopok száma: {ws.max_column}")

        # Sorok beolvasása
        rows = ws.iter_rows(values_only=True)

        # Fejléc
        headers = next(rows, None)

        if headers is None:
            print("A munkalap üres.")
            return

        print("\nOszlopnevek:")
        for index, header in enumerate(headers, start=1):
            print(f"{index}. {header}")

        # Adatok feldolgozása
        print("\nAdatok:")

        record_count = 0

        for row in rows:
            record = dict(zip(headers, row))

            print(record)

            record_count += 1

        print(f"\nFeldolgozott adatsorok: {record_count}")

    finally:
        wb.close()


if __name__ == "__main__":
    file_path = (
        r"C:\Users\T360-v3-OPDA-s06"
        r"\Downloads\files\employees-with-header.xlsx"
    )

    read_excel(file_path)
