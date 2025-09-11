def add(menu, item):
    menu.append(item)

def remove(menu, item):
    if item in menu:
        menu.remove(item)

def check_availability(menu, item):
    if item in menu:
        print(f"{item} is available")
    else:
        print(f"{item} is not available")

menu = ["Pizza", "Burger", "Pasta", "Salad"]
addI = "Tacos"
removeI = "Salad"
checkI = "Pizza"

add(menu, addI)
remove(menu, removeI)
print("Updated menu:", menu)
check_availability(menu, checkI)
