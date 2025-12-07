def display_seats(seats):
    print("\n🎟 Seat Layout (0 = available, 1 = booked)\n")
    for i in range(1, len(seats) + 1):
        print(seats[i - 1], end="  ")
        if i % 5 == 0:
            print()

def book_ticket(movie):
    print(f"\nYou selected: {movie['name']} ({movie['time']})")
    display_seats(movie['seats'])

    seat = input("\nEnter seat number to book (1–20): ")

    if not seat.isdigit() or int(seat) not in range(1, 21):
        print("Invalid seat number!")
        return

    seat = int(seat)

    if movie['seats'][seat - 1] == 1:
        print("❌ Seat already booked!")
    else:
        movie['seats'][seat - 1] = 1
        print(f"✅ Seat {seat} booked successfully!")
        print(f"🎫 Enjoy watching {movie['name']}!")
