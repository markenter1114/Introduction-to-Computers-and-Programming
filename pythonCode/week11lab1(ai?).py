information = dict()
customer_count = dict()
domain_count = dict()


with open ("data/orders.txt", "r") as file:
    for line in file:

        line = line.strip().lower()
        if not line or line.startswith("#"):
            continue

        item = line.split('|')
        choice = item[0].split()
        if choice[0] == 'cancel':
            information.pop(choice[1], None)
        elif choice[0] == 'order':
            information[choice[1]] = (item[2].strip(), item[3]) # customer跟drinks

    print("Valid orders:", len(information))

    for order in information.values():
        customer = order[0]
        customer_count[customer] = customer_count.get(customer, 0) + 1
    result = sorted(customer_count, key=lambda x: (-customer_count[x], x))
    for customer in result[:5]:
        print(customer, customer_count[customer])


    for customer, drinks in information.values():
        domain = customer.split('@')[1]
        drink_count = len(drinks.split(","))

        if domain not in domain_count:
            domain_count[domain] = {}

        domain_count[domain][customer] = (
            domain_count[domain].get(customer, 0) + drink_count
        )

    for domain, customers in domain_count.items():
        max_drinks = -1
        top_customer = ""

        for customer, count in customers.items():
            if count > max_drinks:
                max_drinks = count
                top_customer = customer

            elif count == max_drinks and customer < top_customer:
                top_customer = customer

        print(domain, top_customer, max_drinks)
    
    drink_count = {}
    for index in information.values():
        drinks = index[1].split(',')

        for drink in drinks:
            drink = drink.strip()
            drink_count[drink] = drink_count.get(drink, 0) + 1

    result = sorted(drink_count, key = drink_count.get, reverse=True)
    for drink in result[:3]:
        print(drink, drink_count[drink])