# Song class
class Song:

    # Class attributes
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}
    artists_count = artist_count

    # Constructor
    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Automatically update the class attributes
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    # Method 1: Count the total number of songs
    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    # Method 2: Keep track of all unique genres
    @classmethod
    def add_to_genres(cls, genre):
        if genre not in cls.genres:
            cls.genres.append(genre)

    # Method 3: Keep track of all unique artists
    @classmethod
    def add_to_artists(cls, artist):
        if artist not in cls.artists:
            cls.artists.append(artist)

    # Method 4: Count songs belonging to each genre
    @classmethod
    def add_to_genre_count(cls, genre):
        if genre not in cls.genre_count:
            cls.genre_count[genre] = 0

        cls.genre_count[genre] += 1

    # Method 5: Count songs belonging to each artist
    @classmethod
    def add_to_artists_count(cls, artist):
        if artist not in cls.artist_count:
            cls.artist_count[artist] = 0

        cls.artist_count[artist] += 1
        cls.artists_count = cls.artist_count