# Write code to save the `watchlist` list from prevous challenge to a file named
# `watchlist.json` using an indentation of 2 spaces.
# Note: import statements are not required.

import json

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

with open("watchlist.json", "w") as file:
    json.dump(watchlist, file, indent=2)
