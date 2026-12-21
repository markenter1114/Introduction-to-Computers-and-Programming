
information = dict()

with open("week11homework/exchange_posts.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        part = [field.strip() for field in line.split("|")]

        if part[2] not in information:
            information[part[2]] = {
                'offer': set(),
                'request': set()
            }

        if part[0] == 'OFFER':
            information[part[2]]['offer'].add(part[1])
        elif part[0] == 'WANT':
            information[part[2]]['request'].add(part[1])

want_only = []
offer_only = []

for book in information:
    if len(information[book]['offer']) == 0 and len(information[book]['request']) != 0:
        want_only.append(book)
    elif len(information[book]['offer']) != 0 and len(information[book]['request']) == 0:
        offer_only.append(book)

for book in sorted(information):
    print(book, len(information[book]['offer']), len(information[book]['request']))

print('Want_only', end = " ")
for book in sorted(want_only):
    print(book, end = " ")
print('\nOffer_only', end = " ")
for book in sorted(offer_only):
    print(book, end = " ")



