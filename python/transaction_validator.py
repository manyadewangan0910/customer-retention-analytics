'''Quantity=int(input("Enter a quantity"))
Unit_price=int(input("Enter unit price"))
discount=int(input("Enter discount"))
revenue=Quantity*Unit_price
print("Qunatity valid", Quantity>0)
print("Valid unit price", Unit_price>=0)
print("Discount valid", 0<=discount<=100)
print("Revenue valid", revenue>=0)

customer = {
    "name": "Rahul",
    "age": 29,
    "revenue": 75000
}
print(customer.keys())
print(customer.items())
revenues = [25000, 50000, 75000, 120000]
total_revenue = sum(revenues)
print(total_revenue)
transaction_count = len(revenues)
print(transaction_count)
average_revenue = total_revenue / transaction_count
print(average_revenue)


##exercise 1- customer_list
customer_names = ["Rahul", "Priya", "Amit",]
my_list=["Rahul", "Priya", "Amit"]
print(my_list[-1])
print(len(my_list))
my_list.append("vikas")
print(my_list)
my_list.remove("Amit")
print("Priya" in my_list)
print(my_list[:3])

##exercise - revenue analysis
revenues = [25000, 50000, 75000, 120000, 45000]
print(len(revenues))
print(sum(revenues))
print(max(revenues))

print(min(revenues))
print(sorted(revenues))
print(sorted(revenues, reverse=True))
# exercise unique categories
categories = ["Electronics","Furniture","Electronics","Clothing","Furniture","Electronics"]
unique=list(set(categories))
print(unique)
print(len(unique))
print("Electronics" in categories)
print("Automotive" in categories)

#Exercise = 4customer dictionary
customer = { "customer_id": "C1001","name": "Rahul","age": 29,"city": "Bengaluru","revenue": 75000,"is_active": True}
print(customer["name"])
print(customer["revenue"])
customer["city"]="Mumbai"
print(customer["city"])
customer["purchase_count"] = 4
print(customer)
print("email" in customer)
print(customer.get("email"))
#exercise- 
customers = [
    {
        "customer_id": "C1001",
        "name": "Rahul",
        "revenue": 75000
    },
    {
    },
    {
        "customer_id": "C1002",
        "name": "Priya",
        "revenue": 120000,
        "customer_id": "C1003",
        "name": "Amit",
        "revenue": 45000
    }
]
print(customers)
print(customers[0]["name"])
print(customers[1]["revenue"])
print(customers[1]["customer_id"])'''
