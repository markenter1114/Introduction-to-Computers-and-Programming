student = 0
total_score = 0

try:
    with open("feedback.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line.startswith("#"):
                continue  # Skip comment lines
            if line.find("nycu.edu.tw") == -1:
                continue
            parts = line.split()
            student += 1
            total_score += int(parts[-1])

    with open("output.txt", "w") as output_file:
        output_file.write("student:")
        output_file.write(str(student))
        output_file.write(" average_score:")
        output_file.write(str(total_score / student))

except FileNotFoundError:
    print("feedback.txt file not found.")
