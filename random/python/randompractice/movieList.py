# Given a list of movie dictionaries stored in `watchlist`
# (each having `"title"`, `"year"`, and `"rating"`), write code
# to print the title of every movie released in 2020 or later.

watchlist = [
  {
    "title": "some movie1",
    "year": 2020,
    "rating": 3.0
  },
  {
    "title": "some movie2",
    "year": 2021,
    "rating": 4.0
  },
  {
    "title": "some movie3",
    "year": 2019,
    "rating": 4.5
  }
]

for movie in watchlist:
  if movie["year"] >= 2020:
    print(movie["title"])
