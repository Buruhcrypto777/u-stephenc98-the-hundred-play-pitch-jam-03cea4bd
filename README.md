[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Buruhcrypto777/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Buruhcrypto777/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# Sock Drawer Ferret

A four-line pitch for an original game, entered in
[The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
on make.fun. Play the referral link if you want to join the fun:
https://make.fun/r/1dmvtzwc

## The pitch

**Name:** Sock Drawer Ferret
**Hook:** You are a ferret, the sock drawer is yours, and the hand is coming back for its socks.
**Core loop:** Dive in, tunnel through the socks, snatch the shiniest one — then dodge the hand before it grabs you.
**Why replay:** The drawer re-packs itself every run — new tunnels, new sock patterns — and every sock you steal grows your hoard, which the hand is one grab away from taking back.

## How it works

`main.py` is pure Python standard library. It assembles the four labelled
lines and writes them, deterministically, to `/output/entry.txt` — exactly
four lines, well under the 120-word and 800-character caps.

Run it with:

```sh
python3 main.py
```

## The first thirty seconds

The opening moment is the whole game in miniature: the drawer opens, the
ferret dives in, a shiny sock glints two tunnels down, and the hand
reaches in from the top of the screen. In thirty seconds a new player has
tunnelled, stolen one sock, and dodged the hand once — and already knows
exactly what the next run will ask of them.

## Why it is built to be replayed

The replay engine is two concrete systems, not a promise. First, the drawer
re-packs itself every run: new tunnels, new sock patterns, new hiding
spots, so no two runs play the same. Second, the hoard persists across
runs and the hand is always one grab away from taking it back, so every
run risks something the player has already earned. A fresh layout plus a
stake that can be lost is what pulls a player back for the hundredth play.

## Why a small team could build it

One 2D drawer, one ferret, one hand, one sock generator. No levels to
author by hand, no story to write, no art pipeline beyond a handful of
socks: the re-packing system generates the content, so the scope stays
small and the first playable version is a drawer, a tunnel, and a grab.
