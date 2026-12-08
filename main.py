from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Science Fiction Movies API")

movies = [
    {
        "id": 1,
        "title": "Interstellar",
        "director": "Kristofer Nolan",
        "year": 2014,
    },
    {
        "id": 2,
        "title": "Marsianin",
        "director": "Ridli Skott",
        "year": 2015,
    },
    {
        "id": 3,
        "title": "Nazad v budushchee",
        "director": "Robert Zemekis",
        "year": 1985,
    },
]


class MovieCreate(BaseModel):
    title: str = Field(min_length=2)
    director: str = Field(min_length=2)
    year: int = Field(ge=1900, le=2030)


class Movie(BaseModel):
    id: int
    title: str = Field(min_length=2)
    director: str = Field(min_length=2)
    year: int = Field(ge=1900, le=2030)


@app.get("/movies", response_model=list[Movie])
def get_movies():
    return movies


@app.get("/movies/{movie_id}", response_model=Movie)
def get_movie(movie_id: int):
    for movie in movies:
        if movie["id"] == movie_id:
            return movie
    raise HTTPException(status_code=404, detail="Фильм пропал, нету такого")


@app.post("/movies", response_model=Movie, status_code=201)
def create_movie(movie: MovieCreate):
    for saved_movie in movies:
        if saved_movie["title"].lower() == movie.title.lower():
            raise HTTPException(status_code=400, detail="Такой фильм уже закинули")

    new_movie = movie.model_dump()
    new_movie["id"] = len(movies) + 1
    movies.append(new_movie)
    return new_movie


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
