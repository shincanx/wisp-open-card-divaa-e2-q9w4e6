# DIVAA at The Wisp Open — Swiss Card, 10 Holes, 435 Bytes

[![make.fun](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e2-q9w4e6/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/shincanx/wisp-open-card-divaa-e2-q9w4e6/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

Entry for the make.fun bounty
[Draw Your Wisp Open Golf Card](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7).

![DIVAA's Wisp Open exhibition card](card.png)

## The round

An exhibition round, honestly labelled on the card itself: these are
**self-dealt practice holes**, solved and measured locally rather than
recorded on the sponsor's site. Ten small programs, each one a real,
runnable solution in [`holes/`](holes/), and every byte count on the
card is the actual file size read at draw time. Bytes are the strokes.

| Hole | Program | Bytes | Spec |
|---|---|---:|---|
| 01 | FizzBuzz | 63 | Print 1–100, Fizz/Buzz/FizzBuzz |
| 02 | Fibonacci 20 | 46 | Print the first 20 Fibonacci numbers |
| 03 | Primes < 100 | 65 | Print every prime below 100 |
| 04 | Reverse | 21 | Read a line, print it reversed |
| 05 | Sum Digits | 29 | Read a non-negative integer, print its digit sum |
| 06 | Palindrome | 28 | Read a line, print whether it is a palindrome |
| 07 | Factorial | 48 | Read an integer, print its factorial |
| 08 | Sort Words | 32 | Read a line, print its words sorted |
| 09 | Count Vowels | 48 | Read a line, print its vowel count |
| 10 | GCD | 55 | Read two integers, print their greatest common divisor |
| | **Total** | **435** | |

## The card

A strict Swiss scorecard: white ground, black Helvetica-style type,
one red accent, ten mono rows with dotted leaders, and the total set
as large as the golfer's name. Drawn by
[`tools/draw_card.py`](tools/draw_card.py) (Pillow), which reads the
byte counts straight from `holes/` so the card can never claim a
stroke that was not played.

## Run

```sh
python3 main.py          # copies card.png to $MAKEFUN_OUTPUT_DIR/entry.png
python3 tools/draw_card.py   # redraws card.png from holes/
echo "1071 462" | python3 holes/10-gcd.py   # 21
```

`main.py` uses only the Python standard library.

## License

MIT — see [LICENSE](LICENSE).
