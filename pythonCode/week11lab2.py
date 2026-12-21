student_id = set()
students = dict()
not_on_roster = set()
building_count = dict()

with open ("data/roster.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line or line.startswith("#"):
            continue
        student_id.add(line)


with open ("data/wifi_log.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line or line.startswith("#") or line.startswith("DISCONNECT"):
            continue

        information = line.split()
        if information[1].split('@')[0] not in student_id:
            not_on_roster.add(information[1].split('@')[0])
        else:
            students.setdefault(information[1].split('@')[0], set()).add(information[2])

        building_count[information[7].split('=')[1].split('-')[0]] = building_count.get(information[7].split('=')[1].split('-')[0], 0) + 1

building_result = sorted(building_count, key = building_count.get, reverse=True)
student_result = sorted(students, key = lambda x : len(students[x]), reverse=True)
for student in students.keys():
    student_id.discard(student)

with open ("data/report.txt", "w") as file:

    for student in student_result[:5]:
        print(student, len(students[student]), file = file)

    file.write("Absent")
    for student in student_id:
        file.write(str(student)+" ")

    file.write("\nNot on roster")
    for user in not_on_roster:
        file.write(user + " ")
    print("\n")

    for building in building_result[:5]:
        print(building, building_count[building], file=file)        

