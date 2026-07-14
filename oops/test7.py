class Song():
    def __init__(self, title, singer):
        self.title = title
        self.singer = singer
        
    def songs_detail(self):
        return f"this song {self.title} was sang by {self.singer}"
    
    def __str__(self):
        return f"song: {self.title} - singer: {self.singer}"
    
song1 = Song("Khwaja Mere Khwaja", "A.R. Rahman")
song2 = Song("Tajdar-E-Haram", "Atif Aslam")

# print(song1.songs_detail())
# print(song2.songs_detail())


class Playlist():
    def __init__(self, name):
        self.name = name
        self.songs_list = []
    
    def add_songs(self, song):
        self.songs_list.append(song)
        return f"the song: {song.title} was added to {self.name}"
    
    def show_songs(self):
        for song in self.songs_list:
            print(song)
        
        
    def __str__(self):
        return f"Playlist Name: {self.name}"
    
    
playlist1 = Playlist("Saklen's Playlist")
print("-------")
print(playlist1.add_songs(song1))
print(playlist1.add_songs(song2))
print("-------")
print(playlist1.show_songs())    


