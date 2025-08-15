CREATE TABLE movies (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    director VARCHAR(255),
    release_year INTEGER,
    genre VARCHAR(100),
    movie_url TEXT NOT NULL
);


movie_db