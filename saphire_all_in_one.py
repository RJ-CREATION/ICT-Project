"""SAPPHIRE HOTEL - complete program (run with: python saphire.py)"""

# ==================== ZAIMA - room data and menus ====================
# Extra percentage charged on top of any damage cost
DAMAGE_EXTRA_PERCENT = 20

# ---------------------------------------------------------------- room classes
# Price, extra charges, facilities and services of each room class
ROOM_TYPES = {
    "Economy": {
        "price": 4000,
        "extra_percent": 0,        # extra % of room charges
        "extra_per_night": 0,      # extra Rs. per night
        "extra_note": "No extra charges",
        "facilities": ["Single bed", "Fan", "Wi-Fi", "Bathroom"],
        "services": ["Room cleaning", "Towels"],
    },
    "Deluxe": {
        "price": 8000,
        "extra_percent": 10,
        "extra_per_night": 0,
        "extra_note": "+10% of room charges",
        "facilities": ["Queen bed", "AC", "TV", "Wi-Fi", "Bathroom"],
        "services": ["Room cleaning", "Breakfast", "Towels"],
    },
    "Suite": {
        "price": 15000,
        "extra_percent": 0,
        "extra_per_night": 2000,
        "extra_note": "+Rs. 2000 per night",
        "facilities": ["King bed", "AC", "Smart TV", "Fridge", "Wi-Fi", "Premium bathroom"],
        "services": ["Breakfast", "Room service", "Cleaning", "Laundry"],
    },
}

# ------------------------------------------------------------ discount deals
# A guest gets the discount when staying at least "min_nights" nights.
# Minimum nights needed and discount percentage for each class
DISCOUNT_DEALS = {
    "Economy": {"min_nights": 6, "percent": 12},
    "Deluxe": {"min_nights": 4, "percent": 18},
    "Suite": {"min_nights": 2, "percent": 23},
}

# ------------------------------------------------------------------ room data
# Room number -> room class (101-104 Economy, 201-204 Deluxe, 301-304 Suite)
# Create 12 rooms: 101-104 Economy, 201-204 Deluxe, 301-304 Suite
ROOMS = {}
# OUTER FOR LOOP: runs 3 times, once per floor and room class
for _floor, _room_type in ((100, "Economy"), (200, "Deluxe"), (300, "Suite")):
    # NESTED FOR LOOP: runs 4 times (1 to 4) to number the rooms
    for _n in range(1, 5):
        ROOMS[_floor + _n] = _room_type

# ------------------------------------------------------------------ food menu
# Meal name -> serving time and list of (dish, price in Rs.)
# Breakfast is included with Deluxe and Suite rooms (see their services above).
# Serving time, dishes and prices for each meal
MEAL_MENU = {
    "Breakfast": {
        "time": "7:00 AM - 11:00 AM",
        "items": [
            ("Halwa Puri with Chana", 600),
            ("Paratha with Omelette", 450),
            ("Aloo Paratha with Yogurt", 400),
            ("Continental Breakfast", 900),
            ("Tea / Coffee", 150),
        ],
    },
    "Lunch": {
        "time": "12:00 PM - 4:00 PM",
        "items": [
            ("Chicken Biryani", 700),
            ("Chicken Karahi with Naan", 1500),
            ("Daal Chawal", 450),
            ("Grilled Chicken Sandwich", 800),
            ("Fresh Salad Bowl", 350),
        ],
    },
    "Dinner": {
        "time": "7:00 PM - 11:00 PM",
        "items": [
            ("Mutton Karahi with Naan", 2200),
            ("Beef Steak with Fries", 1800),
            ("Chicken Handi", 1600),
            ("Vegetable Pulao", 600),
            ("Kheer / Gulab Jamun", 350),
        ],
    },
}


# ------------------------------------------------------------------- display
# Prints the details of all room classes
def show_room_classes():
    """Print every room class with its price, facilities and services."""
    print()
    print("========== ROOM CLASSES & FACILITIES ==========")
    # FOR LOOP: prints each of the 3 room classes
    for name, info in ROOM_TYPES.items():
        print()
        print(f"{name.upper()} - Rs. {info['price']} per night ({info['extra_note']})")
        print("  Facilities :", ", ".join(info["facilities"]))
        print("  Services   :", ", ".join(info["services"]))


# Prints all discount offers
def show_discount_deals():
    """Print the discount deals for long stays."""
    print()
    print("============== DISCOUNT DEALS ==============")
    # FOR LOOP: prints the deal of each room class
    for name, deal in DISCOUNT_DEALS.items():
        print(f"{name:<8}: {deal['percent']}% off when you stay {deal['min_nights']}+ nights")
    print(f"Damage charges are billed with {DAMAGE_EXTRA_PERCENT}% extra.")


# Prints the dishes of one meal
def show_meal(meal):
    """Print one meal (Breakfast, Lunch or Dinner) with its dishes and prices."""
    data = MEAL_MENU[meal]
    print()
    print(f"--- {meal.upper()} ({data['time']}) ---")
    # FOR LOOP: prints every dish with its price
    for dish, price in data["items"]:
        print(f"  {dish:<28} Rs. {price}")
    # IF: this note is printed only for breakfast
    if meal == "Breakfast":
        print("  (Breakfast is included with Deluxe and Suite rooms.)")


# Lets the user view one meal or the full food menu
def food_menu():
    """Menu to choose breakfast, lunch or dinner."""
    meals = list(MEAL_MENU)
    # WHILE LOOP: repeats forever until "return" or "break" stops it
    while True:
        print()
        print("--- FOOD MENU ---")
        # FOR LOOP: enumerate gives each meal a number starting from 1
        for number, meal in enumerate(meals, 1):
            print(f"{number}. {meal}")
        print(f"{len(meals) + 1}. Full menu")
        print(f"{len(meals) + 2}. Back")
        choice = input("Enter choice: ").strip()
        # IF-ELIF-ELSE: meal number, full menu, back, or invalid choice
        if choice.isdigit() and 1 <= int(choice) <= len(meals):
            show_meal(meals[int(choice) - 1])
        elif choice == str(len(meals) + 1):
            # FOR LOOP: shows all meals one after another
            for meal in meals:
                show_meal(meal)
        elif choice == str(len(meals) + 2):
            return
        else:
            print("Invalid choice.")


# Menu for room facilities, discounts and food
def info_menu():
    """Small menu for room facilities, discount deals and the food menu."""
    # WHILE LOOP: repeats forever until "return" or "break" stops it
    while True:
        print()
        print("--- ROOM INFORMATION ---")
        print("1. Room classes & facilities")
        print("2. Discount deals")
        print("3. Food menu (breakfast, lunch, dinner)")
        print("4. Back")
        choice = input("Enter choice: ").strip()
        # IF-ELIF-ELSE: runs the action that matches the user's choice
        if choice == "1":
            show_room_classes()
        elif choice == "2":
            show_discount_deals()
        elif choice == "3":
            food_menu()
        elif choice == "4":
            return
        else:
            print("Invalid choice.")

# ==================== JAWAD - room selection ====================
# Asks for a number and repeats until it is between low and high
def ask_number(message, low, high):
    """Keep asking until a whole number in range is typed."""
    # WHILE LOOP: repeats forever until "return" or "break" stops it
    while True:
        # TRY-EXCEPT: handles an error so the program does not crash
        try:
            value = int(input(message))
            # IF RULE: number is accepted only when it is from low to high
            if low <= value <= high:
                return value
        # Runs when the user types something that is not a whole number
        except ValueError:
            pass
        print("Invalid number, try again.")


# Asks for text and does not accept an empty answer
def ask_text(message):
    """Keep asking until some text is typed."""
    # WHILE LOOP: repeats forever until "return" or "break" stops it
    while True:
        value = input(message).strip()
        # IF: an empty string is False, so only typed text is accepted
        if value:
            return value
        print("This cannot be empty.")


# Prints every room with its price and whether it is free or booked
def show_rooms(bookings):
    """List all rooms with price and Available / BOOKED status."""
    print()
    # FOR LOOP: runs once for every room in ROOMS
    for number, room_type in ROOMS.items():
        # IF-ELSE: room found in bookings means BOOKED, otherwise Available
        if number in bookings:
            status = "BOOKED - " + bookings[number]["name"]
        else:
            status = "Available"
        print(number, room_type, "Rs.", ROOM_TYPES[room_type]["price"], "-", status)


# Lets the user choose a room and checks that the choice is allowed
def select_room(bookings, booked=False):
    """Ask for a room number and return it, or None if it cannot be used.

    booked=False -> the room must be free (for a new booking)
    booked=True  -> the room must already be booked (for check out)
    """
    # IF: show the room list only when making a new booking
    if not booked:
        show_rooms(bookings)
    room = ask_number("Room number: ", 101, 304)

    # RULE 1: the room number must exist
    if room not in ROOMS:
        print("That room does not exist.")
        return None
    # RULE 2: check out is allowed only for a booked room (AND = both true)
    if booked and room not in bookings:
        print("That room is not booked.")
        return None
    # RULE 3: a room that is already booked cannot be booked again
    if not booked and room in bookings:
        print("That room is not available.")
        return None
    return room

# ==================== WAHAB - booking, receipt and main menu ====================
# Booked rooms are kept here: room number -> booking details
# Stores all current bookings (room number -> guest details)
bookings = {}


# ------------------------------------------------------------------- booking
# Bill = price x nights, plus the extra charges of that room class
def calculate_bill(room_type, nights):
    """Return (price per night, extra charges, total) for a stay."""
    info = ROOM_TYPES[room_type]
    price = info["price"]
    # RULE: Economy no extra, Deluxe +10%, Suite +Rs. 2000 per night (// drops decimals)
    extra = price * nights * info["extra_percent"] // 100 + info["extra_per_night"] * nights
    return price, extra, price * nights + extra


# Takes the guest's details and saves a new booking
def book_room():
    room = select_room(bookings)
    # IF: no valid room was selected, so stop this function
    if room is None:
        return

    name = ask_text("Customer name: ")
    phone = ask_text("Phone number: ")
    nights = ask_number("Number of nights (1-365): ", 1, 365)
    plan = ask_number("Payment: 1 = Full, 2 = Half: ", 1, 2)
    # The guest must accept the damage terms, otherwise booking is cancelled
    # IF RULE: any answer other than "yes" cancels the booking (!= means not equal)
    if input("Accept damage charges with 20% extra? (yes/no): ").strip().lower() != "yes":
        print("Booking cancelled.")
        return

    room_type = ROOMS[room]
    price, extra, total = calculate_bill(room_type, nights)
    # Full payment pays everything now, half payment pays 50%
    # ONE-LINE IF-ELSE: plan 1 pays the full total, plan 2 pays half
    paid = total if plan == 1 else total // 2
    # DICTIONARY: room number is the key, guest details are the value
    bookings[room] = {"room": room, "type": room_type, "name": name, "phone": phone,
                      "nights": nights, "price": price, "extra": extra,
                      "total": total, "paid": paid}

    print("Room", room, "booked successfully!")
    print("Total: Rs.", total, "| Paid: Rs.", paid, "| Remaining: Rs.", total - paid)


# Shows each booked room, guest name, nights and unpaid amount
def show_bookings():
    # IF: an empty dictionary means there are no bookings
    if not bookings:
        print("No bookings.")
    # FOR LOOP: prints one line for each booking
    for b in bookings.values():
        print(b["room"], b["name"], "| Nights:", b["nights"],
              "| Remaining: Rs.", b["total"] - b["paid"])


# ------------------------------------------------------------------ discount
# Gives a discount only if the guest stays the minimum number of nights
def find_discount(room_type, nights):
    """Return the discount percentage for a long stay (0 if none)."""
    deal = DISCOUNT_DEALS[room_type]
    # IF RULE: Economy 6+ nights 12%, Deluxe 4+ nights 18%, Suite 2+ nights 23%
    if nights >= deal["min_nights"]:
        return deal["percent"]
    return 0


# ------------------------------------------------------------------- receipt
# Calculates the final bill and writes it as a receipt
def make_receipt(b, damage):
    """Build the final receipt as text."""
    discount_percent = find_discount(b["type"], b["nights"])
    # RULE: discount is a percentage of the total bill
    discount = b["total"] * discount_percent // 100
    # RULE: damage is charged with 20% extra
    damage_extra = damage * DAMAGE_EXTRA_PERCENT // 100
    # Final bill = total - discount + damage cost + damage extra
    final_bill = b["total"] - discount + damage + damage_extra
    remaining = final_bill - b["paid"]
    line = "-----------------------------------"

    receipt = [
        "========== FINAL RECEIPT ==========",
        f"Name            : {b['name']}",
        f"Phone           : {b['phone']}",
        f"Room            : {b['room']} {b['type']}",
        f"Nights          : {b['nights']}",
        f"Price per night : Rs. {b['price']}",
        line,
        f"Room charges    : Rs. {b['price'] * b['nights']}",
        f"Extra charges   : Rs. {b['extra']}",
        f"Total           : Rs. {b['total']}",
    ]
    # IF-ELSE: show the saving, or write "No discount"
    if discount_percent > 0:
        receipt.append(f"Discount        : {discount_percent}%")
        receipt.append(f"You saved       : Rs. {discount}")
    else:
        receipt.append("Discount        : No discount")
    receipt += [
        f"Damage cost     : Rs. {damage}",
        f"Damage extra    : Rs. {damage_extra}",
        line,
        f"Final bill      : Rs. {final_bill}",
        f"Already paid    : Rs. {b['paid']}",
    ]
    # If the guest paid more than the final bill, show a refund
    # IF-ELSE: positive balance is paid by the guest, negative is refunded
    if remaining >= 0:
        receipt.append(f"Pay now         : Rs. {remaining}")
    else:
        receipt.append(f"Refund          : Rs. {-remaining}")
    receipt.append("============ THANK YOU ============")

    return "\n".join(receipt)


# Saves the receipt as a text file on the computer
def save_receipt(room, text):
    """Save the receipt to a text file such as receipt_101.txt."""
    filename = f"receipt_{room}.txt"
    # TRY-EXCEPT: handles an error so the program does not crash
    try:
        # WITH: opens the file and closes it automatically; "w" means write
        with open(filename, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print("Receipt saved to", filename)
    # Runs when the file cannot be created or written
    except OSError:
        print("Could not save the receipt file.")


# Prints the receipt for a booked room and then frees the room
def check_out():
    # IF: an empty dictionary means there are no bookings
    if not bookings:
        print("No bookings.")
        return
    show_bookings()
    room = select_room(bookings, booked=True)
    # IF: no valid room was selected, so stop this function
    if room is None:
        return
    damage = ask_number("Damage cost (0 if none): ", 0, 10000000)
    receipt = make_receipt(bookings[room], damage)
    print()
    print(receipt)
    # IF: save only when the user types "yes"
    if input("Save receipt to a file? (yes/no): ").strip().lower() == "yes":
        save_receipt(room, receipt)
    # Delete the booking so the room becomes available again
    del bookings[room]


# ---------------------------------------------------------------------- menu
# Shows the main menu again and again until the user chooses Exit
def main():
    # WHILE LOOP: repeats forever until "return" or "break" stops it
    while True:
        print()
        print("===== SAPPHIRE HOTEL =====")
        print("1. Show rooms")
        print("2. Room facilities & discount deals")
        print("3. Book a room")
        print("4. Current bookings")
        print("5. Check out")
        print("6. Exit")
        choice = input("Enter choice: ").strip()

        # IF-ELIF-ELSE: runs the action that matches the user's choice
        if choice == "1":
            show_rooms(bookings)
        elif choice == "2":
            info_menu()
        elif choice == "3":
            book_room()
        elif choice == "4":
            show_bookings()
        elif choice == "5":
            check_out()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


# Start the program only when this file is run directly
if __name__ == "__main__":
    main()
