class Movie:
    def __init__(self,title,rows,cols,price):
        self.title = title
        self.rows = rows
        self.cols = cols
        self.price = price
        self.booked_seats = set()
        self.revenue = 0
    
    def valid_seat(self,seat):
        row = seat[0]
        col = int(seat[1:])
        
        row_number = ord(row) - ord("A") + 1  
        
        if 1 <= row_number <= self.rows and 1 <= col <= self.cols:
            return True
        else:
            return False

class Booking:
    def __init__(self,booking_id,customer,movie,seats,amount,cancelled=False):
        self.booking_id = booking_id
        self.customer = customer
        self.movie = movie
        self.seats = seats
        self.amount = amount
        self.cancelled = cancelled

class Cinema:
    def __init__(self):
        self.movies = {}
        self.bookings = {}
        self.next_booking_id = 1   
        
    def add_movie(self,movie):
        self.movies[movie.title]=movie
        total_seats = movie.rows * movie.cols
        print(f"Added {movie.title}: {total_seats} seats at {movie.price}")
        
    def book(self,moviename, seats, customer):
        if moviename not in self.movies:
            print("ERROR: unknown movie")
            return

        movie = self.movies[moviename]
        seat_list = seats.split(",")
        
        seen = set()
        
        for seat in seat_list:
            if not movie.valid_seat(seat):
                print("ERROR: invalid seat", seat)
                return
            if seat in seen:
                print(f"ERROR: duplicate seat {seat}")
                return
            
            seen.add(seat)
            
            if seat in movie.booked_seats:
                print(f"ERROR: seat {seat} already booked")
                return
            
        for seat in seat_list:
            movie.booked_seats.add(seat)
        
        amount = len(seat_list) * movie.price
        
        if len(seat_list) >= 4:
            amount *= 0.9   
            
        booking = Booking(
            self.next_booking_id,
            customer,
            movie,
            seat_list,
            amount
        )         
        self.bookings[self.next_booking_id] = booking
        self.next_booking_id += 1      
        print(f"Booking #{booking.booking_id} confirmed: {customer} booked {moviename} seats {' '.join(sorted(seat_list, key=lambda s: (s[0], int(s[1:]))))} for {amount:.2f}")
        
        movie.revenue += amount
        
    def cancel(self, booking_id):
        if booking_id not in self.bookings or self.bookings[booking_id].cancelled:
            print("ERROR: no such booking")
            return

        booking = self.bookings[booking_id]
        
        movie = booking.movie 
        
        for seat in booking.seats:
            movie.booked_seats.remove(seat)
            
        refund = booking.amount * 0.80
        movie.revenue -= refund
        booking.cancelled = True
        
        print(f"Booking #{booking.booking_id} cancelled: refund {refund:.2f}")
        
    def report(self):
        total_revenue = 0 
        
        for title in sorted(self.movies):
            movie = self.movies[title]
            
            sold = len(movie.booked_seats)
            total_seats = movie.rows * movie.cols
            percentage = (sold / total_seats) * 100

            print(f"{title}: {sold} seats sold, {percentage:.1f}% full, revenue {movie.revenue:.2f}")

            total_revenue += movie.revenue

        print(f"Total revenue: {total_revenue:.2f}")            
            
            
            
            
# movie1 = Movie("Dune",3,4, 800)
# movie2 = Movie("Joker",2,5, 500)        

# cinema = Cinema()

# cinema.add_movie(movie1)
# cinema.add_movie(movie2)

# print(cinema.movies.keys())
# print(movie1.valid_seat("B3"))
# print(movie1.valid_seat("D2"))
# print(movie1.valid_seat("B5"))

cinema = Cinema()

while True:
    command = input().split()

    if command[0] == "END":
        break

    elif command[0] == "ADD_MOVIE":
        _, title, rows, cols, price = command
        movie = Movie(title, int(rows), int(cols), int(price))
        cinema.add_movie(movie)

    elif command[0] == "BOOK":
        _, title, seats, customer = command
        cinema.book(title, seats, customer)

    elif command[0] == "CANCEL":
        booking_id = int(command[1])
        cinema.cancel(booking_id)

    elif command[0] == "REPORT":
        cinema.report()