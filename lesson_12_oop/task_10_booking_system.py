class Ticket:
    def __init__(self, movie, seat, price):
        self.movie=movie
        self.seat=seat
        self.price=price

        
class Booking:
    def __init__(self):
        self.book=[]
        
    def add_ticket(self,ticket):
        self.book.append(ticket)
        print('Билет добавлен')

    def show_tickets(self):
        for ticket in self.book:
            print(ticket.movie)
            print(ticket.seat)
            print(ticket.price)

    def remove_ticket(self, seat):
        for ticket in self.book:
            if ticket.seat == seat:
                self.book.remove(ticket)
                print ('Билет удален')
                return
        print('Билета не существует')

    def calculate_total(self):
        total=0
        for ticket in self.book:
            total=total+ticket.price
        print(total)

tickets=Booking()
interstellar=Ticket('interstellar', 'A1', 700)
begin=Ticket('begin', 'B2', 600)
matrix=Ticket('matrix', 'C3', 800)
tickets.add_ticket(interstellar)
tickets.add_ticket(begin)
tickets.add_ticket(matrix)
tickets.show_tickets()
tickets.remove_ticket('B2')
tickets.calculate_total()
tickets.remove_ticket('Z9')

    
