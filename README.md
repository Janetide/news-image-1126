# The World in One Page — 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Janetide/news-image-1126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Janetide/news-image-1126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A program that writes one picture of the world's news on Thursday
26 November 2026. The picture holds 43 stories: three big illustrated
headlines, ten illustrated cards, and thirty briefs, plus a map of where
it all happened, a numbers bar, a UTC timeline and a date check. Every
story carries the name of a real outlet that reported it that day.

## Why one page

A single day of world news is too much for a feed and too little for a
book. One page forces a choice: what mattered, where it happened, and
what it means in a sentence. This entry makes that choice for
26 November 2026 — a tariff plan that rattled markets, strikes across
the Red Sea, a nuclear vow from Pyongyang, a million satellites cleared
for launch, and the first Pakistani astronaut aboard China's space
station, among thirty-eight other stories.

## How it is built

`draw26.py` draws `entry.png` from scratch with Pillow: fixed seed, no
clock, no network, so running it twice writes byte-identical output.
`main.ts` (Node 22) only checks the picture — PNG signature, 1024 by
1024, at most 1 MiB — and copies it to `/output/entry.png`, verifying
the copy's hash before it exits. `make_ad.py` renders the referral
poster `ad.png`, and `index.html` is the page that shows the picture.

## Run it

```sh
python3 draw26.py        # writes entry.png (deterministic)
node main.ts             # copies entry.png to /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
