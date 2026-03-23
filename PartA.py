import random

class Artist:
    def __init__(self, name, date_of_birth, country):
        self.name = name
        self.date_of_birth = date_of_birth
        self.country = country
        self.list_of_albums = []
        self.list_of_songs = []

    def display_info(self):
        print(f'Artist Name: {self.name}')
        print(f'Date of Birth: {self.date_of_birth}')
        print(f'Country: {self.country}')
        print(f'List of Albums: {[album.album_title for album in self.list_of_albums]}')
        print(f'List of Songs: {[song.song_title for song in self.list_of_songs]}')

    def add_album(self, album):
        self.list_of_albums.append(album)

    def add_song(self, song):
        self.list_of_songs.append(song)

class Song:
    def __init__(self, song_title, artist_name, year_of_release):
        self.song_title = song_title
        self.artist_name = artist_name
        self.year_of_release = year_of_release

    def display_info(self):
        print(f'Song Title: {self.song_title}')
        print(f'Artist Name: {self.artist_name}')
        print(f'Year of Release: {self.year_of_release}')

class Album:
    def __init__(self, album_title, artist_name, year_of_release):
        self.album_title = album_title
        self.artist_name = artist_name
        self.year_of_release = year_of_release
        self.list_of_songs = []

    def display_info(self):
        print(f'Album Title: {self.album_title}')
        print(f'Artist Name: {self.artist_name}')
        print(f'Year of Release: {self.year_of_release}')
        print(f'List of Songs: {[song.song_title for song in self.list_of_songs]}')

    def add_song(self, title, year):
        new_song = Song(title, self.artist_name, year)
        self.list_of_songs.append(new_song)

class Playlist:
    def __init__(self, playlist_title):
        self.playlist_title = playlist_title
        self.list_of_songs = []

    def add_song(self, song):
        self.list_of_songs.append(song)

    def print_all_song(self):
        for song in self.list_of_songs:
            print(song.song_title)

    def sort_playlist(self, order='ASC'):
        if order == 'ASC':
            self.list_of_songs.sort(key = lambda song: song.song_title)
        elif order == 'DES':
            self.list_of_songs.sort(key = lambda song: song.song_title, reverse = True)

    def shuffle_playlist(self):
        random.shuffle(self.list_of_songs)

# Example For Testing
artist = Artist('Cian', '2005', 'Ireland')

album = Album('Cya', 'Cian', 2026)
song1 = Song('Hello', 'Cian', 2027)
song2 = Song('Yo', 'Cian', 2028)

artist.add_album(album)
artist.add_song(song1)
artist.add_song(song2)

playlist = Playlist('Liked Songs')
playlist.add_song(song1)
playlist.add_song(song2)

artist.display_info()