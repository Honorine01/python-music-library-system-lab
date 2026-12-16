# Music Library System

## Overview

The Music Library System is a Python Object-Oriented Programming (OOP) project that demonstrates the use of classes, objects, instance attributes, class attributes, and class methods.

The project implements a `Song` class that represents individual songs while maintaining shared information about the music library.

Whenever a new song is created, the system automatically updates the total number of songs, tracks unique artists and genres, and maintains counts for each artist and genre.

## Features

- Create song objects with a name, artist, and genre.
- Track the total number of songs created.
- Maintain a list of unique music genres.
- Maintain a list of unique artists.
- Count the number of songs belonging to each genre.
- Count the number of songs belonging to each artist.
- Automatically update class attributes whenever a new song is created.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Pytest for automated testing
- Pipenv for virtual environment and dependency management
- Git and GitHub for version control

## Project Structure

```text
python-music-library-system-lab/
│
├── lib/
│   ├── song.py
│   └── testing/
│       ├── conftest.py
│       └── song_test.py
│
├── Pipfile
├── Pipfile.lock
├── pytest.ini
└── README.md
```

## Song Class

The `Song` class is implemented in `lib/song.py`.

### Instance Attributes

Each Song object has three instance attributes:

- `name`: The title of the song.
- `artist`: The name of the artist.
- `genre`: The music genre.

### Class Attributes

The class maintains shared information across all Song objects:

| Attribute | Description |
|---|---|
| `count` | Tracks the total number of songs. |
| `genres` | Stores unique music genres. |
| `artists` | Stores unique artists. |
| `genre_count` | Tracks the number of songs per genre. |
| `artist_count` | Tracks the number of songs per artist. |
| `artists_count` | Alternative plural name for the artist count dictionary. |

### Class Methods

The class contains five class methods:

1. `add_song_to_count()` – Increases the total song count by one.
2. `add_to_genres(genre)` – Adds a genre if it does not already exist.
3. `add_to_artists(artist)` – Adds an artist if it does not already exist.
4. `add_to_genre_count(genre)` – Updates the number of songs belonging to a genre.
5. `add_to_artists_count(artist)` – Updates the number of songs belonging to an artist.

These methods are automatically called inside the constructor whenever a new Song object is created.

## Example Usage

```python
from song import Song

song1 = Song("99 Problems", "Jay Z", "Rap")
song2 = Song("Halo", "Beyonce", "Pop")
song3 = Song("Smells Like Teen Spirit", "Nirvana", "Rock")
song4 = Song("Song 2", "Jay Z", "Rap")

print(Song.count)
print(Song.genres)
print(Song.artists)
print(Song.genre_count)
print(Song.artist_count)
```

Expected output:

```text
4
['Rap', 'Pop', 'Rock']
['Jay Z', 'Beyonce', 'Nirvana']
{'Rap': 2, 'Pop': 1, 'Rock': 1}
{'Jay Z': 2, 'Beyonce': 1, 'Nirvana': 1}
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate into the project directory:

```bash
cd python-music-library-system-lab
```

3. Install the project dependencies:

```bash
pipenv install
```

4. Activate the virtual environment:

```bash
pipenv shell
```

## Running Tests

Run the automated tests using:

```bash
pytest
```

The project was tested successfully, with all 6 tests passing.

## Learning Objectives

This project demonstrates practical understanding of:

- Python classes and objects.
- Constructors and instance attributes.
- Class attributes and shared data.
- Class methods and the `@classmethod` decorator.
- The use of `cls` to access class-level information.
- Lists and dictionaries.
- Conditional statements.
- Automated testing with Pytest.

## Author

Honorine Kosgei