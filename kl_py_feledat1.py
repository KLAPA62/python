import csv


def csv_to_dict(filepath):
    """Generátor, amely soronként szótárként adja vissza a CSV tartalmát."""
    with open(filepath, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield row


### fő elj. meghívás
if __name__ == "__main__":
    # Nemenkénti összeg és darabszám tárolása: {gender: {"sum": 0.0, "count": 0}}
    stats = {}

    for row in csv_to_dict(
        r"C:\Users\T360-v3-OPDA-s06\Downloads\files\employees-with-header.csv"
    ):
        gender = row["gender"]
        salary = float(row["yearly_salary"])

        if gender not in stats:
            stats[gender] = {"sum": 0.0, "count": 0}

        stats[gender]["sum"] += salary
        stats[gender]["count"] += 1

    # Kiírás nem szerint ABC-sorrendben, egész számra kerekítve
    for gender in sorted(stats.keys()):
        avg_salary = round(stats[gender]["sum"] / stats[gender]["count"])
        print(f"{gender}: {avg_salary}")
