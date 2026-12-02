S =80
T = 60

def sprinkler(smoke,temp):
    if smoke >= S and temp >= T:
        return "Sprinkler on"
    elif smoke >= S or temp >= T:
        return "Monitor"
    else:
        return "Sprinkler off"

zones = [
    ["A",20,25],
    ["A",85,40],
    ["A",90,75],
    ["B",15,25],
    ["C",90,80]
]

for zone in zones:
    name = zone[0]
    smoke = zone[1]
    temp = zone[2]

    action = sprinkler(smoke,temp)

    print("Zone:",name)
    print("Smoke:",smoke)
    print("Temperature:",temp)
    print("Action:",action)
    print("----------------------------")