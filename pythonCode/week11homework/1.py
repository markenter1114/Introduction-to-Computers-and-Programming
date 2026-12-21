
question = dict()
team = dict()

with open("week11homework/challenge_catalog.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        part = line.split("|")
        question[part[0].strip()] = int(part[1].strip())

with open("week11homework/submissions.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        part = line.split("|")
        if part[1].strip() not in question:
            continue

        inner = team.setdefault(part[0].strip(), dict())
        if part[1].strip() in inner:
            inner[part[1].strip()] = max(inner[part[1].strip()], int(part[2].strip()))
        else:
            inner[part[1].strip()] = int(part[2].strip())
        
            
challenge_count = dict()
team_result = sorted(team)
for team_name in team_result:
    challenge_result = sorted(team[team_name])
    for challenge_name in challenge_result:
        print(team_name, challenge_name, team[team_name][challenge_name])
        challenge_count[team_name] = challenge_count.get(team_name, 0)
        if team[team_name][challenge_name] >= question[challenge_name]:
            challenge_count[team_name] += 1

ranking_result = sorted(challenge_count, key = lambda x : (-challenge_count[x],x))
for rank in ranking_result:
    print(rank, challenge_count[rank])

