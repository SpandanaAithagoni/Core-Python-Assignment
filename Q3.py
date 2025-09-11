def calculate(marks):
    return round(sum(marks) / len(marks), 2)

def all_averages(s):
    averages = {}
    for name in s:
        averages[name] = calculate(s[name])
    return averages

def top_performer(averages):
    top= max(averages, key=averages.get)
    return top

students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}

averages = all_averages(students)
print("Average Marks:", averages)

top_performer = top_performer(averages)
print("Top Performer:", top_performer)
