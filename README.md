# Dec 6 World News in One Image

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/zhuhuibin1986-blip/dec6-news-image/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/zhuhuibin1986-blip/dec6-news-image/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the [news-image-20261206 bounty](https://make.fun/bounty/news-image-20261206): sum up 6 December's world news in one image.

## What the image shows

A newspaper front page, "THE WORLD TODAY", dated Sunday, 6 December 2026. The lead story is the F-16 that went down over the Strait of Hormuz, its pilot rescued by an unmanned drone boat while the US probes whether friendly fire brought the jet down. Below it, the Saudi-led coalition's interception of a missile bound for Riyadh sits beside thousands of Congolese families fleeing to Burundi as M23 rebels advance on Uvira a year after the Washington peace deal. An "Also Today" strip rounds out the day: Trump naming Mike Waltz press secretary, Gaza flooding, a US immigration agent critically injuring a man in Texas, the Pakistan mine attack, Japan's household support, hackers using AI to breach US agencies, Putin skipping the Florida G20, the deadly tunnel fire, the Fort Hood execution, and Trump's Reagan Library speech.

## How it is made

`build_frontpage_fresh.py` (in the project root) lays out the page with PIL: three AI-generated photos plus typeset headlines, standfirsts and the news strip, rendered to `entry/entry.png` at 1024×1024.

## Run

```sh
python3 entry/main.py
```

This checks that `entry.png` is a genuine PNG under 1 MiB and copies it to `$MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png`.
