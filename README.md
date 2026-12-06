[![Chaos Forecast 2027](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/nonicon/ChaosForecast2027/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![Reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/nonicon/ChaosForecast2027/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

# Chaos Forecast 2027

Entry for [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b) on make.fun.

## The forecast

> In 2027, $8 bread lines wrap three blocks past shuttered storefronts, and the unemployment notice taped to the glass reads 15%.

One line, 127 characters. A photographable street-level scene — a bread line
wrapping three blocks past shuttered storefronts — anchored by two concrete
figures: an $8 loaf (prices) and a 15% unemployment notice taped to the glass
(jobs). The chaos of the 2027 economic crisis, told as something a person
could see, quote, and remember.

## How it works

`main.py` (Python 3 standard library only, no network, no secrets) writes the
forecast line to `<output>/entry.txt`, where `<output>` is the directory named
by the `MAKEFUN_OUTPUT_DIR` environment variable (`/output` in the grader).
It validates the line before writing: a single line, non-empty, at most 140
characters, plain UTF-8 text — exactly the competition's gate.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
