information = dict()
with open("data/orders.txt", "r") as file:
    for line in file:
        line = line.strip().lower()
        if not line or line.startswith("#"):
            continue

        part = line.split('|')
        if part[0].split()[0] == "order":
             order_id = part[0].split()[1]
             email_id = part[2].strip()
             drinks = part[3].split(',')
             information[order_id] = {
                 'email' : email_id,
                 'drinks': drinks
             }
        elif part[0].split()[0] == 'cancel':
            information.pop(part[0].split()[1],None)


print("Valid order:", len(information))


customer = dict()
for order in information:
    customer[information[order]["email"]] = customer.get(information[order]["email"], 0) + 1
customer_result = sorted(customer, key = lambda x : customer[x], reverse = True)
for top_customer in customer_result[:5]:
    print(top_customer, customer[top_customer])

domain = dict()
for order in information:
    domain[information[order]["email"].split("@")[1]] = domain.get(information[order]["email"].split("@")[1], 0 ) + 1
    
