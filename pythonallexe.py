# def minutes_to_seconds(minutes):
#     return(minutes * 60)
# print(minutes_to_seconds(3) + minutes_to_seconds(2))

# def delivery_total(subtotal,fee = 40, free_at = 500):
#     if subtotal < free_at:
#         return subtotal + fee
#     return subtotal
# print(delivery_total(499))
# print(delivery_total(500))
# print(delivery_total(free_at=800, subtotal=500, fee=25))


# def split_bill(total,/,*,people):
#     return total / people
# print(split_bill(120, people=4))
# split_bill(total=120, people=4)
# split_bill(120, 4)


# visits = 10
# def visit():
#     global visits
#     visits += 1
#     return visits
# print(visit())
# print(visit())
# print(visits)

# def make_tally(start=0):
#     total = start
#     def add(amount=1):
#         nonlocal total
#         total += amount
#         return total
#     return add
# red = make_tally()
# blue = make_tally(10)
# print(red(), red(2))
# print(blue(), red())

# class Player:
#     def __init__(self,name,level = 1):
#         self.name = name
#         self.level = level
# a = Player("Mai")
# b = Player("Nok", level=3)
# a.name = "Mali"
# print(a.name, a.level)
# print(b.name, b.level)

# class Player:
#     def __init__(self,name,level = 1):
#         self.name = name
#         self.level = level
#         self.points = 0
#     def earn(self,amount):
#         self.points += amount
#     def spend(self,amount):
#         if self.points >= amount:
#             self.points -= amount
#             return True
#         else:
#             return False
# a, b = Player("Mai"), Player("Nok")
# a.earn(2)
# a.earn(3)
# print(a.spend(6), a.points, b.points)
# print(a.spend(5), a.points)


# class TransitPass:
#     fare = 30
#     def cost(self,rides):
#         return self.fare * rides
# a, b = TransitPass(), TransitPass()
# b.fare = 20
# TransitPass.fare = 35
# print(a.cost(2), b.cost(2))
# del b.fare
# print(a.cost(2), b.cost(2))

# class TaskList:
#     def __init__(self):
#         self.tasks  = []
#     def add(self, task):
#         self.tasks.append(task)
# home, school = TaskList(), TaskList()
# home.add("Buy rice")
# print(home.tasks)
# print(school.tasks)

# class OrderLine:
#     def __init__(self,name,unit_price,quantity = 1):
#         self.name = name
#         self.unit_price = unit_price
#         self.quantity = quantity
#     def subtotal(self):
#         return self.unit_price * self.quantity
#     def __str__(self):
#         return (f"{self.name} = {self.subtotal()}")
# line = OrderLine("Tea", 60, 2)
# print(line)
# line.quantity = 3
# print(line.subtotal())
# print(line)

# class Student:
#     def __init__(self,student_id,name):
#         self.student_id = student_id
#         self.name = name
#     def __eq__(self,other):
#         return self.student_id == other.student_id
#     def __repr__(self):
#         return f"Student(student_id = {self.student_id},name = {self.name})"
# a = Student(42, "Mai")
# b = Student(42, "Mali")
# c = Student(43, "Mai")
# print(a == b)
# print(a == c)
# print(repr(a))

# class Duration:
#     def __init__(self,minutes,seconds):
#         self.minutes = minutes
#         self.seconds = seconds
#     def __add__(self,other):
#         total_minutes = self.minutes + other.minutes
#         total_seconds = self.seconds + other.seconds
#         total_minutes += total_seconds // 60
#         total_seconds += total_seconds % 60
#         return Duration(total_minutes, total_seconds)
#     def __lt__(self,other):
#         self_total = self.minutes * 60 + self.seconds
#         other_total = other.minutes * 60 + other.seconds
#         return self_total < other_total
#     def __str__(self):
#         return f"{self.minutes} minutes {self.seconds} seconds"       
# a = Duration(1, 50)
# b = Duration(0, 25)
# total = a + b
# for duration in sorted([total, a, b]):
#     print(duration) 


# def call():
#     print("call")
#     def insideCaller():
#         print("abc")
#     return insideCaller
# result = call()

# class Plant:
#     def __init__(self,name, watered = False):
#         self.name = name
#         self.watered = watered
# basil = Plant("Basil")
# other = Plant("Basil")
# alias = basil
# alias.watered = True
# print(basil.watered, other.watered)
# del alias
# print(basil.name)    


# class Thermostat:
#     def __init__(self, target):
#         self.target = target
#     def adjust(self, degrees):
#         self.target = self.target + degrees
# room = Thermostat(20)
# room.adjust(3)
# print(room.target)
# room.adjust(-1)
# print(room.target)



# class Badge:
#     issued = 0
#     def __init__(self,name):
#         self.name = name
#         Badge.issued += 1
#         self.number = Badge.issued
# a = Badge("Mai")
# b = Badge("Nok")
# print(a.number, b.number, Badge.issued)
# c = Badge("Kit")
# print(a.number, c.number, Badge.issued)

# class BookCopy:
#     def __init__(self,title):
#         self.title = title
#         self.borrower = None
#     def borrow(self,name):
#         if self.borrower is None:
#             self.borrower = name
#             return True
#         return False
#     def return_book(self,name):
#         if self.borrower == name:
#             self.borrower = None
#             return True
#         return False
# book = BookCopy("Moon Atlas")
# print(book.borrow("Mai"), book.borrow("Nok"))
# print(book.return_book("Nok"), book.borrower)
# print(book.return_book("Mai"), book.borrower)
# print(book.borrow("Nok"))

# class GuestList:
#     def __init__(self):
#         self.names = []
#     def invite(self,name):
#         name = name.lower()
#         if name not in self.names:
#             self.names.append(name)
#     def __len__(self):
#         return len(self.names)
#     def __contains__(self,name):
#         return name.lower() in self.names
# guests = GuestList()
# guests.invite("Mali")
# guests.invite("mali")
# guests.invite("Nok")
# print(len(guests))
# print("MALI" in guests)
# print("Mal" in guests)

# class RunningAverage:
#     def __init__(self):
#         self.total = 0
#         self.count = 0
#     def __call__(self,number):
#         self.total += number
#         self.count += 1
#         average = self.total / self.count
#         return average
# a, b = RunningAverage(), RunningAverage()
# print(a(10), a(20))
# print(b(100), a(30))


# class Move:
#     def __init__(self,dx,dy):
#         self.dx = dx
#         self.dy = dy
#     def __add__(self,other):
#         return Move(self.dx + other.dx , self.dy + other.dy)
#     def __eq__(self, other):
#         if not isinstance(other, Move):
#             return NotImplemented
#         return self.dx == other.dx and self.dy == other.dy

# first = Move(2, 1)
# second = Move(-2, 4)
# combined = first + second
# print(combined == Move(0, 5))
# print(combined == Move(5, 0))
# print(first.dx, first.dy)


# class StampCard:
#     def __init__(self, stamps_needed):
#         self.stamps_needed = stamps_needed
#         self.stamps = 0
#     def __call__(self):
#         self.stamps += 1
#         if self.stamps == self.stamps_needed:
#             self.stamps = 0
#             return True
#         return False
# card = StampCard(3)
# print(card(), card(), card())
# print(card(), card.stamps)


