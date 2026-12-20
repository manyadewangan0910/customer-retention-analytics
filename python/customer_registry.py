customers=[
    {
    "customer_id:":"C1001",
    "name":"Rahul",
    "city": "Bengaluru",
    "revenue": 75000,
    "purchase_count": 5,
    "is_active": True
},
{
     "customer_id:":"C1002",
        "name":"Raju",
        "city": "Bengaluru",
        "revenue": 79000,
        "purchase_count": 7,
        "is_active": True
},
{
     "customer_id:":"C1003",
        "name":"chukti",
        "city": "Mumbai",
        "revenue": 85000,
        "purchase_count": 3,
        "is_active": True
}
]
print(customers)
# count of customer names
print(len(customers))
# Create a list containing only customer names. 
customer_names=[]
for customer in customers:
    customer_names.append(customer["name"])
print(customer_names)
# Create a list containing only revenues. 
revenues=[]
for customer in customers:
    revenues.append(customer["revenue"])
print(revenues)
#Find total revenue. 
total_revenue=sum(revenues)
print(total_revenue)
#find unique cities
cities=[]
for customer in customers:
    cities.append(customer["city"])
unique_cities=list(set(cities))
print(unique_cities)
# Check whether a particular customer exists. 
customer_found=False
for customer in customers:
    if customer["customer_id:"]=="C1002":
        customer_found=True
    print(customer["name"])
    print(customer["city"])
    print(customer["revenue"])

    if not customer_found:
        print("dosesnt eexists")




