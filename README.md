# advent_of_code
my efforts at solving [Advent of Code](https://adventofcode.com) challenges. Enjoy.

Also on the web: **[advent.of.powerizzle.de](https://advent.of.powerizzle.de)**

## Progress

| Year | Days solved | Notes |
|------|-------------|-------|
| 2022 | 1 – 9 | |
| 2023 | 1 – 14 | part one and part two committed separately |
| 2024 | 1 – 9, 12 | |
| 2025 | 1 – 4 | |
| 2026 | 1 | in progress |

## Layout

```
<year>/
├── day_XX.py            # one script per day, solves both parts
└── inputs/
    ├── input_day_XX.txt # puzzle input
    └── test_day_XX.txt  # example input (2026 onwards)
```

2022 and 2023 differ a bit: 2022 has some separate `day_XX_part_two.py` files, and 2023 names files `dayXX.py`.

## Running

Plain Python, no dependencies. Run a day from inside its year folder, since the input paths are relative:

```sh
cd 2026
python day_01.py
```

To run against the example input instead, set `TEST = True` at the top of the script (2026 onwards).

# 2022
Only ever got around to solving challenges until day 9. Too much politics going on I suppose.

# 2023
For this year I commited after solving the first part, and commited again after finishing the second. This way it is possible to derive solution of part one from the history.

`more_complicated_than_needed/` holds more robust versions of days 8 and 9.

# 2024
during my masterthesis i didnt get around to solving a lot.

# 2025
Days 1 – 4.

# 2026
Here we go again.
