# Advent of Code

[![GitHub Actions CI](https://github.com/brbcza/advent-of-code/actions/workflows/pipeline.yml/badge.svg?branch=master)](https://github.com/brbcza/advent-of-code/actions/workflows/pipeline.yml)&nbsp;&nbsp;[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Python solutions for [Advent of Code](https://adventofcode.com/).

## Run a solution

With Python 3.14 and Poetry installed, run `task install` from the repository root.
Copy `template.env` to `.env` and set `AOC_SESSION` to your Advent of Code session token.

```sh
poetry run aoc_runner <year> <day>
```

Replace the year and day as needed. Add `--submit` to submit the answers to Advent of Code.

## Run tests

With [Task](https://taskfile.dev/) installed and `AOC_SESSION` configured, run `task poetry-test`.

## License

The source code is available under the [MIT License](LICENSE).
