def get_csv_data(file_path):
    import csv

    data = []

    with open(file_path, newline="") as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            data.append(row)

    return data
