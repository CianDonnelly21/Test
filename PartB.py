from PartA import Artist, Song, Album, Playlist
import unittest

class TestClass(unittest.TestCase):

    # Instance Test
    def test_artist_instance(self):
        artist = Artist('Cian', 2005, 'Ireland')
        self.assertIsInstance(artist, Artist)

    def test_song_instance(self):
        song = Song('Yo', 'Cian', 2026)
        self.assertIsInstance(song, Song)

    def test_album_instance(self):
        album = Album('Cya', 'Cian', 2027)
        self.assertIsInstance(album, Album)

    def test_playlist_instance(self):
        playlist = Playlist('Liked Songs')
        self.assertIsInstance(playlist, Playlist)

    # Not Instance Test
    def test_artist_not_instance(self):
        artist = Artist('Cian', 2005, 'Ireland')
        self.assertNotIsInstance(artist, Song)

    def test_song_not_instance(self):
        song = Song('Yo', 'Cian', 2026)
        self.assertNotIsInstance(song, Album)

    def test_album_not_instance(self):
        album = Album('Cya', 'Cian', 2027)
        self.assertNotIsInstance(album, Playlist)

    def test_playlist_not_instance(self):
        playlist = Playlist('Liked Songs')
        self.assertNotIsInstance(playlist, Artist)

    # Identical Test
    def test_identical_objects(self):
        song1 = Song('Hello', 'Cian', 2026)
        song2 = song1
        self.assertIs(song1, song2)

    def test_similar_objects(self):
        song1 = Song('Hello', 'Cian', 2015)
        song2 = Song('Yo', 'Cian', 2015)
        self.assertIsNot(song1, song2)

    # add_song and add_album tests
    def test_artist_add_album(self):
        artist = Artist('Cian', 2005, 'Ireland')
        album = Album('Cya', 'Cian', 2027)
        artist.add_album(album)
        self.assertIn(album, artist.list_of_albums)

    def test_artist_add_song(self):
        artist = Artist('Cian', 2005, 'Ireland')
        song = Song('Yo', 'Cian', 2026)
        artist.add_song(song)
        self.assertIn(song, artist.list_of_songs)

    def test_album_add_song(self):
        album = Album('Cya', 'Cian', 2027)
        album.add_song('Track1', 2027)
        self.assertEqual(len(album.list_of_songs), 1)

    def test_playlist_add_song(self):
        playlist = Playlist('Liked Songs')
        song = Song('Yo', 'Cian', 2026)
        playlist.add_song(song)
        self.assertIn(song, playlist.list_of_songs)

    # Sorting tests
    def test_sort_playlist(self):
        playlist = Playlist('Liked Songs')
        s1 = Song('B', 'Cian', 2026)
        s2 = Song('A', 'Cian', 2026)

        playlist.add_song(s1)
        playlist.add_song(s2)

        playlist.sort_playlist()
        self.assertEqual(playlist.list_of_songs[0].song_title, 'A')

    def test_shuffle_playlist(self):
        playlist = Playlist('Liked Songs')
        s1 = Song('A', 'Cian', 2026)
        s2 = Song('B', 'Cian', 2026)

        playlist.add_song(s1)
        playlist.add_song(s2)

        original = playlist.list_of_songs.copy()
        playlist.shuffle_playlist()

        self.assertCountEqual(playlist.list_of_songs, original)

    def test_shuffle_length(self):
        playlist = Playlist('Liked Songs')
        s1 = Song('A', 'Cian', 2026)

        playlist.add_song(s1)
        playlist.shuffle_playlist()

        self.assertEqual(len(playlist.list_of_songs), 1)


if __name__ == "__main__":
    unittest.main()