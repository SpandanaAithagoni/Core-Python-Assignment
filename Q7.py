def calculate(dis):
    base = 50
    dis= 10 * dis
    return base+ dis

trips = [5, 10, 3]
total = 0

for i in range(len(trips)):
    fare = calculate(trips[i])
    print("Trip", i + 1, ":", "$" + str(fare))
    total += fare

print("Total Fare:", "$" + str(total))
