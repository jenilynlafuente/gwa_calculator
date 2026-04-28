# open file
input_file = open("students.txt", "r")

lines = input_file.readlines()
input_file.close()

highest_name = ""
highest_gwa = float("inf")

for line in lines:
    line = line.strip()

    if line == "":  # skip empty lines
        continue

    parts = line.split()

    if len(parts) < 2:  # skip invalid format
        continue

    name = parts[0]
    gwa = float(parts[1])

    if gwa < highest_gwa:
        highest_gwa = gwa
        highest_name = name

# check if data was found
if highest_name == "":
    print("The file was empty or formatted incorrectly.")
else:
    print("Student with highest GWA:")
    print(highest_name, "-", highest_gwa)