def calculate(ratings):
    if not ratings:
        return 0
    pos = 0
    for rate in ratings:
        if rate >= 4:
            pos += 1
    percent = (pos / len(ratings)) * 100
    return round(percent, 2)

ratings = [5, 4, 3, 5, 2, 4, 1, 5]
positive_percent = calculate(ratings)
print("Positive Feedback:", str(positive_percent) + "%")
