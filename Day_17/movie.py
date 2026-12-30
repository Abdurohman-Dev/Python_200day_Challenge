class Movie:
    def __init__(self, title, genre):
        self.title = title
        self.genre = genre
        self.ratings = []
    def add_rating(self,rating):
        if 1 <= rating <= 5:
            self.ratings.append(rating)
        else:
            print(f"Invalid rating! please rate between 1 and 5.")
    def get_average_rating(self):
        if len(self.ratings) == 0:
            return 0
        else:
            return sum(self.ratings) / len(self.ratings)
    def display_movie_info(self):
        print(f"Movie title: {self.title} | Genre: {self.genre} | Rate: {self.ratings} | Average Rate: {round(self.get_average_rating(),2)}")

mov1 = Movie("Afla fker", "Drama")
mov2 = Movie("Merlin", "Action")
mov1.add_rating(4)
mov1.add_rating(3)
mov2.add_rating(5)
mov1.add_rating(4)
mov2.add_rating(4)
mov2.add_rating(6)
mov2.add_rating(5)
mov2.display_movie_info()
mov1.display_movie_info()