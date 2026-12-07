The objective of this project was for me to experiment a little with pandas,
jupyters, unit tests, and demonstrate classes and inheritance. A composable
base, with the ability to parse and customize things relatively easily through
REST APIs, and more.

# C Level
## Demonstrating classes, inheritance, composability.
url.py, exceptions.py -> Basic errors and setting up of a composable workspace.
The workspace would have been dedicated to querying and parsing REST APIs, that
for crypto exchanges typically return dict[str, any] or list[any] which url.py
acknowledges.

okx.py -> Demonstration utilizing the OKX api built off of the classes.

# B Level
## ipynb, documentation, demonstrations...
All functions are documented.

ipynb goes to show a composable query, basic how to look through the OKX api,
and even create a custom query to parse OHLC candles from the exchange and
put them in plotly

# A Level
## Demonstrating basic unit tests.
test_url, test_okx -> A level pytest. 

Utilize `uv run pytest` to run tests.

__init__ is intentionally empty. 
