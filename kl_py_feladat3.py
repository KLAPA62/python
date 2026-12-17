import csv
from pathlib import Path
from decimal import Decimal, InvalidOperation
from collections import defaultdict


INPUT_FILE = Path(r"C:\Users\T360-v3-OPDA-s06\Downloads\files\webshop_orders.csv")


def validate_columns(fieldnames, required_columns):
    """Kötelező oszlopok ellenőrzése."""

    if fieldnames is None:
        raise ValueError("A CSV-fájl üres vagy hiányzik a fejléc.")

    missing = [column for column in required_columns if column not in fieldnames]

    if missing:
        raise ValueError(f"Hiányzó oszlopok: {', '.join(missing)}")


def csv_generator(file_path, required_columns):
    """
    CSV-fájl soronkénti olvasása generátorral.
    Egyszerre csak egy rekordot ad vissza.
    """

    with open(file_path, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        validate_columns(reader.fieldnames, required_columns)

        for row_number, row in enumerate(reader, start=2):
            yield row_number, row


def aggregate_csv(file_path, group_column, sum_column, id_column="order_id"):
    """
    CSV-adatok csoportosítása és összegzése.
    """

    required_columns = [group_column, sum_column, id_column]

    statistics = defaultdict(lambda: {"count": 0, "total": Decimal("0")})

    max_item = None
    max_value = None
    record_count = 0

    for row_number, row in csv_generator(file_path, required_columns):
        group = row[group_column]

        try:
            value = Decimal(row[sum_column])

            if not value.is_finite():
                raise InvalidOperation

        except (InvalidOperation, TypeError):
            raise ValueError(
                f"Hibás számérték a(z) {row_number}. sorban: "
                f"{sum_column}={row[sum_column]!r}"
            )

        # Csoportosított statisztika
        statistics[group]["count"] += 1
        statistics[group]["total"] += value

        # Legnagyobb értékű tétel
        if max_value is None or value > max_value:
            max_value = value

            max_item = {"id": row[id_column], "value": value}

        record_count += 1

    return statistics, max_item, record_count


def main():

    try:
        statistics, max_item, record_count = aggregate_csv(
            file_path=INPUT_FILE,
            group_column="order_status",
            sum_column="item_total",
            id_column="order_id",
        )

        print("\nRENDELÉSEK ÖSSZESÍTÉSE")
        print("=" * 60)

        for status, data in sorted(statistics.items()):
            total = data["total"].quantize(Decimal("0.01"))

            print(f"{status:<15} {data['count']:>8} db {total:>15.2f}")

        print("=" * 60)

        print(f"Összes feldolgozott tétel: {record_count}")

        if max_item is not None:
            print(f"Legnagyobb tétel: {max_item['id']} ({max_item['value']:.2f})")

        # Rekordszám ellenőrzése
        if record_count == 43525:
            print("ELLENŐRZÉS SIKERES: 43 525 rekord")
        else:
            print(f"FIGYELEM: 43 525 helyett {record_count} rekord található!")

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"HIBA: {error}")


### fő elj. meghívás
if __name__ == "__main__":
    main()
