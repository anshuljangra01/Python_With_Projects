# Define the Playlist class
class Playlist:
    
    def __init__(self, name):
        self.name = name
        self.songs = []  

    # Function to add a song
    def add_song(self, song):
        self.songs.append(song)
        print(f"Added: '{song}'")

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Removed: '{song}'")
        else:
            print(f"Error: '{song}' is not present in the playlist.")

  
    def All_songs(self):
        print(f"\n {self.name} Tracks ")
        if not self.songs:
            print("The playlist is empty.")
        else:
            for song in self.songs:
                print(song)
        

my_playlist =Playlist("My Favorites")


print(" Adding Songs ")
my_playlist.add_song("Alone")
my_playlist.add_song("winning speach")
my_playlist.add_song("Devil")
my_playlist.add_song("Russion Bandana")

print("\n Removing Present Song ")
my_playlist.remove_song("Alone")


print("\n Removing Missing Song ")
my_playlist.remove_song("Just you")


print("\nFinal Output ")
my_playlist.All_songs()
