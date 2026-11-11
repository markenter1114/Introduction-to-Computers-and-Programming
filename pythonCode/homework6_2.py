try:
    file_name = input("Enter the chat file name: ")
    while True:
        keyword = input("Enter a keyword to search: ")
        if keyword == "":
            print("Keyword cannot be empty!")
        else:
            break

    first_message_time = None
    last_message_time = None
    total_messages = 0
    system_notices = 0
    members = []
    late_night_messages = 0
    longest_message_person = ""
    longest_message_length = 0

    keyword_sentence_count = 0
    keyword_total_occurrences = 0
    keyword_sentences = []

    with open(file_name, 'r') as file:
        for line in file:
            line = line.strip()

            if line == "" or line.startswith("#"):
                continue
            if line.find(": ") == -1:
                system_notices += 1
                continue
            # unnecessary message
            if(first_message_time is None):
                first_message_time = line.split(" ")[0]
            else:
                last_message_time = line.split(" ")[0]
            #chat period
            total_messages += 1
            pos = line.find(": ")
            header = line[:pos]
            message = line[pos + 2:]
            if header.split(" ")[2] not in members:
                members.append(header.split(" ")[2])
            if len(message) > longest_message_length:
                longest_message_length = len(message)
                longest_message_person = header.split(" ")[2]

            hour, minute = header.split(" ")[1].split(":")
            if int(hour) >= 0 and int(hour) < 6:
                late_night_messages += 1

            # search for keyword and its manipulation
            if keyword in message:
                keyword_sentence_count += 1
                keyword_total_occurrences += message.count(keyword)
                keyword_messages = str(keyword_sentence_count) + ". " + "[" + header.split(" ")[0].split("/")[1] + "/" + header.split(" ")[0].split("/")[2] + " " + header.split(" ")[1] + "] " + header.split(" ")[2] + ": " + message
                keyword_sentences.append(keyword_messages)

    print("\n===== Chat Summary =====")
    print("Chat period:", first_message_time, "~", last_message_time)
    print("Total messages:", total_messages)
    print("System notices skipped:", system_notices)
    print("Members:", ", ".join(members))
    print("Late night messages (00:00-05:59):", late_night_messages)
    print("Longest message:", longest_message_person, "(", longest_message_length, "characters )")
    
    print("===== Search: " + keyword + " =====")

    for sentence in keyword_sentences:
        print(sentence)

    print("Messages found:", keyword_sentence_count)
    print("Total occurrences:", keyword_total_occurrences)

except FileNotFoundError:
    print("File not found:", file_name)
    exit()

