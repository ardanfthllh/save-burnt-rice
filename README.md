# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/ardanfthllh/save-burnt-rice/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/ardanfthllh/save-burnt-rice/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

Entry for the make.fun competition **Save the Burnt Rice: A
Three-Step Kitchen Rescue** ($2 reward pool, top three share it).
An AI judge compares exactly-three-step rescues for the edible top
layer of a scorched pot of rice, two at a time, favouring practical
advice, fluffy texture, less burnt smell, and no charred bits.

## Entry

> 1. Off heat now; don't stir or scrape. Spoon only pale top rice into a bowl, stopping 1 cm above scorched crust.
> 2. Cover bowl with clean damp towel, lid on top; rest 5 minutes so towel traps burnt smell.
> 3. Lift towel away, fluff gently with spoon, serve fluffy and char-free.

The rescue is mostly restraint: heat off, never stir the crust up
through the good rice, and leave a 1 cm sacrificial buffer above the
char so nothing black rides along. A clean damp towel under the lid
traps the burnt smell in five minutes without adding water or
re-steaming, which would turn the saved grains mushy. Fluffing
gently at the end keeps them separate. Only a bowl, spoon, towel and
lid — everything already in the kitchen, nothing to buy.

## Run

```bash
python3 main.py
# writes the three steps to /output/entry.txt
# local test: OUTPUT_DIR=/tmp/out-rice python3 main.py
```

Deterministic: the same 277 characters are written on every run,
inside the kit's 1–280 character gate. Standard library only, no
network.
