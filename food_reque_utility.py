
import random

class foodselection:
    def utility(self, w, x, y, z):
        u = 0.9*z + 0.7*x + 0.4*w + 0.5*y
        return u

i = 1
best = foodselection()
maxi = 0
best_food = ""

while(i <= 6):
    food = "Food " + str(i)
    print("\n", food)

    a = random.randint(0, 60)
    print("Preparation time", a)

    b = random.randint(0, 10)
    print("Taste rating", b)

    c = random.randint(500, 1000)
    print("Price", c)

    d = random.randint(0, 100)
    print("Nutrition Score", d)

    u = best.utility(a, b, c, d)
    print("Utility", u)

    if i == 1:
        foods = []
        prices = []
        utilities = []

    foods.append(food)
    prices.append(c)
    utilities.append(u)

    print("----------------------------")
    i += 1

budget = int(input("Enter your budget: "))

i = 0
maxi = -1

while(i < 6):
    if prices[i] <= budget:
        if utilities[i] > maxi:
            maxi = utilities[i]
            best_food = foods[i]
    i += 1

if best_food != "":
    print("Maximum Utility:", maxi)
    print("Best Food:", best_food)
else:
    print("No food available within your budget")
50