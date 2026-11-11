while True:
    age = input('your age:')
    try:
        age = int(age) + 1
        print(age)
        break
    except ValueError:
        print('Please enter a valid number.')

