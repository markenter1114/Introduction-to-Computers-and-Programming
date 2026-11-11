print("===== NYCU 7-Day Step Challenge =====")
goal = int(input("Enter your daily step goal: "))
week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
day_index = 0
weekly_steps = []
while True:
    try:
        steps = int(input(f"Enter your steps for {week[day_index]}: "))
        if steps < 0:
            print("Steps cannot be negative!")
            continue
        weekly_steps.append(int(steps))
        day_index += 1
        if day_index == 7:
            break

    except ValueError:
        print("Please enter a valid number!")
        continue  

print("\n===== Weekly Step Chart =====")

for index, steps in enumerate(weekly_steps):
    print(week[index], '|', '*'*(steps // 1000), steps, "(Goal!)" if steps >= goal else "")

print("\n===== Weekly Summary =====")

sum = 0
reach = 0
mx = 0
mx_index = 0

for i in range(7):
    sum += weekly_steps[i]
    if weekly_steps[i] >= goal:
        reach += 1
    if weekly_steps[i] > mx:
        mx = weekly_steps[i]
        mx_index = i
print("Total steps:", sum)
print("Average steps:", sum / 7)

reach = str(reach) +'/7'
print("Days reaching goal:", reach)

longest_streak = 0
current_streak = 0
for i in range(7):
    if weekly_steps[i] >= goal:
        current_streak += 1
        if current_streak > longest_streak:
            longest_streak = current_streak
    else:
        current_streak = 0

if(longest_streak > 1):
    print("Longest streak:", longest_streak, "days")
else:
    print("Longest streak:", longest_streak, "day")

print("Best day:", week[mx_index], " (", mx, "steps )")

check = 0

while check < 7:
    if weekly_steps[check] >= goal:
        print("First goal reached on:", week[check])
        break
    else:
        check += 1
else:
    print("Goal was never reached this week.")
