from movies import movies
from booking import book_ticket

def show_movies():
    print("\n🎬 Available Movies:")
    for i, movie in enumerate(movies, 1):
        print(f"{i}. {movie['name']} - {movie['time']}")

def main():
    print("=== Movie Ticket Booking System ===")

    while True:
        show_movies()
        choice = input("\nSelect a movie (1/2/3 or q to quit): ")

        if choice.lower() == 'q':
            print("Thank you for using the system!")
            break

        if not choice.isdigit() or int(choice) not in range(1, len(movies) + 1):
            print("Invalid choice. Try again.")
            continue

        movie_index = int(choice) - 1
        book_ticket(movies[movie_index])

if __name__ == "__main__":
    main()
