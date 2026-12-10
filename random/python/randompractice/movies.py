# Create a dictionary named `movie` with keys `"title"`, `"year"`, and `"rating"`.
# Increase `"rating"` by 0.5, then print a sentence showing the movie's title and
# updated rating (without hardcoding).

movie = {
  "title": "some movie",
  "year": 2020,
  "rating": 4
}

movie["rating"] += 0.5

print(f"{movie['title']} was made in {movie['year']} and has a rating of {movie['rating']}")
