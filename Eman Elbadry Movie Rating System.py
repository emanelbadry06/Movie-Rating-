class Movie:
    def __init__(self,name,rating)
        self.name = name 
        self.rating = rating

    def average_rating(self):
        if len(self.ratings) == 0:
            return 0
        return sum(self.ratings) / len(self.ratings)
    
    def add_rating(self, rating):
        if 1 <= rating <= 5:
            self.ratings.append(rating)
        else:
            print("Rating must be between 1 and 5.")

class MovieRating:
    def __init__(self):
        self.movies = {}

    def add_movie(self, name):
        if name in self.movies:
            print("Movie already exists.")
        else:
            self.movies[name] = Movie(name)
            print("Movie added.")

    def rate_movie(self, name, rating):
        if name in self.movies:
            self.movies[name].add_rating(rating)
            print("Rating added.")
        else:
            print("Movie not found.")


    def show_movies(self):
        if not self.movies:
            print("No movies available.")
        else:
            for movie in self.movies.values():
                avg = movie.average_rating()
                if avg == 0:
                    print(movie.name, "- No ratings yet")
                else:
                    print(movie.name, "- Average Rating:", round(avg, 2))
    def main():
        System = MovieRatingSystem()

    while True:
        print("\n--- Movie Rating System ---")
        print("1. Add Movie")
        print("2. Rate Movie")
        print("3. Show Movies")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter movie name: ")
            system.add_movie(name)

        elif choice == "2":
            name = input("Enter movie name: ")
            rating = float(input("Enter rating (1-5): "))
            system.rate_movie(name, rating)

        elif choice == "3":
            system.show_movies()

        elif choice == "4":
            print("Goodbye!")
            break

    else:
            print("Invalid choice.")


main()   