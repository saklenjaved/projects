class Song:
    def __init__(self, title, singer):
        self.title = title
        self.singer = singer
    
    def song_details(self):
        return f"this song: {self.title} was sung by singer: {self.singer}"

    def __str__(self):
        return f"{self.title} - {self.singer}"
    
song1 = Song("khawaja mere khwaja", "AR Rahman")
song2 = Song("Ya nabi salam alaika", "owais raza qadri")

print(song2.song_details())
        
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs_list = []
        
    def add_song(self, song):
        self.songs_list.append(song)
        return f"the song: {song.title} was added to playlist: {self.name}"
    
    def show_songs(self):
        for song in self.songs_list:
            print(song)
        
    def __str__(self):
        return f"the name of this playlist is {self.name}"
        

playlist1 = Playlist("saklens playlist")
print(playlist1)
print(playlist1.add_song(song1))
print(playlist1.add_song(song2))
print("---------")
print(playlist1.show_songs())










