import csv
from pathlib import Path


INPUT_FILE = Path(
    r"C:\Users\T360-v3-OPDA-s06\Downloads\files\employees-with-header.csv"
)
OUTPUT_FILE = Path(r"C:\Users\T360-v3-OPDA-s06\Downloads\files\senior_employees.csv")

REQUIRED_COLUMNS = [
    "id",
    "first_name",
    "last_name",
    "years_of_experience",
    "yearly_salary",
]

OUTPUT_COLUMNS = ["id", "first_name", "last_name", "yearly_salary"]


def validate_columns(fieldnames, required_columns):
    """Ellenőrzi, hogy minden kötelező oszlop létezik-e."""

    if fieldnames is None:
        raise ValueError("A CSV-fájl üres, vagy hiányzik a fejléc.")

    missing_columns = [col for col in required_columns if col not in fieldnames]

    if missing_columns:
        raise ValueError(f"Hiányzó oszlopok: {', '.join(missing_columns)}")


def get_senior_employees(input_file):

    senior_employees = []

    with open(input_file, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        validate_columns(reader.fieldnames, REQUIRED_COLUMNS)

        for row_number, row in enumerate(reader, start=2):
            try:
                experience = int(row["years_of_experience"])
                salary = float(row["yearly_salary"])

            except (ValueError, TypeError) as error:
                raise ValueError(
                    f"Hibás numerikus adat a(z) {row_number}. sorban: {error}"
                ) from error

            if experience > 10 and salary > 150000:
                senior_employees.append(
                    {
                        "id": row["id"],
                        "first_name": row["first_name"],
                        "last_name": row["last_name"],
                        "yearly_salary": row["yearly_salary"],
                    }
                )

    # Rendezés fizetés szerint csökkenő sorrendbe
    senior_employees = sorted(
        senior_employees,
        key=lambda employee: float(employee["yearly_salary"]),
        reverse=True,
    )

    return senior_employees


def write_senior_employees(output_file, employees):

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=OUTPUT_COLUMNS)

        writer.writeheader()
        writer.writerows(employees)


def main():

    try:
        employees = get_senior_employees(INPUT_FILE)

        print(f"Talált senior munkatársak: {len(employees)}")

        write_senior_employees(OUTPUT_FILE, employees)

        print(f"CSV létrehozva: {OUTPUT_FILE}")

        # Eredmény ellenőrzése
        with open(OUTPUT_FILE, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            validate_columns(reader.fieldnames, OUTPUT_COLUMNS)

            if reader.fieldnames != OUTPUT_COLUMNS:
                raise ValueError("A kimeneti oszlopok sorrendje vagy száma hibás.")

            record_count = sum(1 for row in reader)

        print(f"Kimeneti adatsorok: {record_count}")
        print(f"Fejléccel együtt: {record_count + 1}")

        if record_count == 230:
            print("ELLENŐRZÉS SIKERES: 230 adatsor + 1 fejléc")
        else:
            print(f"FIGYELEM: 230 helyett {record_count} adatsor található!")

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"HIBA: {error}")


### fő elj. meghívás
if __name__ == "__main__":
    main()
