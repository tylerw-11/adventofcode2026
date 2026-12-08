# adventofcode2026
Solutions to the adventofcode2026 challenges in Python!

## Setting Up
Make sure to create a `.env` file with the following inside,

```
SESSION_COOKIE={your session cookie}
```

## Getting data
If there happens to be input data, use the following command,

#### Windows
```
py get_input_data.py {DAY}
```
#### Linux
```
./get_input_data {DAY}
```

This saves the input data as the text file `day{DAY}_input.txt` so that you can read from it for your solution.

## Running solutions
Each day has a solution written in `day{DAY}_solution.py`, which runs using the following command,

#### Windows
```
py day{DAY}_solution.py {flags}
```
#### Linux
```
./day{DAY}_solution.py {flags}
```

### Flags
`-v` - debugging mode
