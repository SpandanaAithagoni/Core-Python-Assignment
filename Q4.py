def book(booked, sno):
    if sno not in booked:
        booked.append(sno)

def cancel(booked, sno):
    if sno in booked:
        booked.remove(sno)

def available(total, booked):
    available = []
    for seat in range(1, total + 1):
        if seat not in booked:
            available.append(seat)
    return available

total = 10
booked = [2, 5, 7]
book_sno = 3
cancel_sno = 5

book(booked, book_sno)
cancel(booked, cancel_sno)

available_seats = available(total, booked)
print("Available seats:", available_seats)
