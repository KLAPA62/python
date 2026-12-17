import csv


def readaa_csv(file_path):

    with open(file_path, "r") as f:
        reader = csv.reader(f)

        print([row for row in reader])


if __name__ == "__main__":
    readaa_csv(r"C:/Users/T360-v3-OPDA-s06/Downloads/files/employees_from_dict.csv")
