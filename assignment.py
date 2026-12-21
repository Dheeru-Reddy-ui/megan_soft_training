# 1. Slicing Daily Sales

sales = [100, 200, 300, 400, 500, 600, 700]

print("First three days:", sales[:3])
print("Last two days:", sales[-2:])
print("Days 2 to 4:", sales[1:4])
print("Alternate days:", sales[::2])
print("Latest first:", sales[::-1])

# 2. List - Shopping Cart
cart = ["Milk", "Bread"]

cart.append("Eggs")
cart.extend(["Rice", "Tea"])
cart.insert(0, "Apples")
cart.remove("Bread")

print("Removed:", cart.pop())

cart.sort()

print("Cart:", cart)

# 4. Set - Candidate Skills

skills = set(["Python", "SQL", "Python"])

skills.add("Excel")
skills.update(["Git", "HTML"])
skills.discard("HTML")

required = {"Python", "SQL", "AWS"}

print("Unique skills:", sorted(skills))
print("Matching skills:", sorted(skills.intersection(required)))
print("Missing skills:", sorted(required.difference(skills)))
print("All skills:", sorted(skills.union(required)))

#conditions and loops 

# 1. Taking Attendance

for student in ["Dheeru", "Anu", "Raj"]:
    print("Present:", student)

# 2. Calculating a Shopping Bill

total = 0

for price in [150, 200, 50]:
    total += price

print("Total bill: Rs.", total)

# 3. Printing Token Numbers

for token in range(1, 6):
    print("Token:", token)

# 4. Counting Down to a Meeting

minutes = 3

while minutes > 0:
    print("Minutes left:", minutes)
    minutes -= 1

print("Meeting started")

# 5. Packing Orders

orders = 6

while orders > 0:
    packed = min(2, orders)
    orders -= packed
    print("Orders remaining:", orders)

# 6. Checking Exam Results

marks = 72

if marks >= 40:
    print("Pass")
else:
    print("Fail")

# 3. Checking Traffic Lights

light = "yellow"

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Prepare to stop")
elif light == "green":
    print("Go")
else:
    print("Unknown signal")

# 7. Checking a Withdrawal

balance = 5000
amount = 1500

if amount > 0 and amount <= balance:
    balance -= amount
    print("Remaining balance: Rs.", balance)
else:
    print("Invalid amount or insufficient balance")

# 8. Checking Job Eligibility

skills = {"Python", "SQL", "Excel", "Git"}
required = {"Python", "SQL", "AWS"}

if required.issubset(skills):
    print("Eligible for interview")
else:
    print("Skills to learn:", sorted(required - skills))