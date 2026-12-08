"""WAHAB - Booking, receipt and discount process.

Run the whole hotel program with:   python wahab_booking.py

Uses:  zaima_rooms.py  (room classes, prices, discount deals)
       jawad_select.py (room selection and input helpers)
"""

# Bring in the room data prepared by Zaima
from zaima_rooms import ROOMS, ROOM_TYPES, DISCOUNT_DEALS, DAMAGE_EXTRA_PERCENT, info_menu
# Bring in the input and room selection functions made by Jawad
from jawad_select import ask_number, ask_text, show_rooms, select_room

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
