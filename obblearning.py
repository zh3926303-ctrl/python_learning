# class car:
#     def __init__(self,brand):
#         self.brand = brand

#     def start(self):
#         print(f"Hello car brand name is {self.brand}")

#     def bye(self):
#         self.start() 


# class Person:
#     name = None
#     age = None
#     def __init__(self,name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"Name is {self.name} Age is {self.age}"


# person = Person("Mg Mg",18)
# print(person)

# class Bike:
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model

#     def __str__(self):
#         return f"Brand is {self.brand} Model is {self.model}"

#     def modify(self,new_model):
#         self.model = new_model

# result = Bike("BMW",2016)
# print(result)
# result.modify(2019)
# print(result)
# del result.model
# print(result.brand)
# print(result.model)

# class Playlist:
#   def __init__(self, name):
#     self.name = name
#     self.songs = []

#   def add_song(self, song):
#     self.songs.append(song)
#     print(f"Added: {song}")

#   def remove_song(self, song):
#     if song in self.songs:
#       self.songs.remove(song)
#       print(f"Removed: {song}")

#   def show_songs(self):
#     print(f"Playlist '{self.name}':")
#     for song in self.songs:
#       print(f"- {song}")

# my_playlist = Playlist("Favorites")
# my_playlist.add_song("Bohemian Rhapsody")
# my_playlist.add_song("Stairway to Heaven")
# my_playlist.show_songs()

# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

#   def __str__(self):
#     return f"{self.name} ({self.age})"

# p1 = Person("Tobias", 36)
# print(p1)



