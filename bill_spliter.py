

total_Person = int(input("How many person in group -> "))

names = []

for i in range(total_Person):
    name = input(f"What is your name {i+1} : ").strip()
    names.append(name)

total_bill_amt = int(input("Total bill amount: -> "))

each_share = round(total_bill_amt/total_Person,2)

print(f"Total bill : {total_bill_amt}")
print("People : ",",".join(names))

print(f"Each person owes: {each_share}")