while True:
    password = input('password:')
    if password == "quit":
        print('Bye!')
        break
    if len(password) < 8:
        print('- too short (need at least 8 characters)\n')
        continue
    if not any(char.isdigit() for char in password):
        print('- need at least one digit\n')
        continue
    if not any(char.isalpha() for char in password):
        print('- need at least one letter\n')
        continue
    if password.lower().find('password') != -1:
        print('- must not contain "password"\n')
        continue

    enypted = ''
    for i in range(len(password)-2):
        enypted += '*'
    enypted += password[-2]
    enypted += password[-1]
    print('OK! Saved as:', enypted)



    
