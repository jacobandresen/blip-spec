# Meteors

Turn, thrust and shoot in a field whose edges join, breaking big slow rocks into small fast ones until none
is left, and aiming rather than spraying.

- goal: score
- risk: lives
- over: game over
- cute: none

The field is square. Places and lengths are shares of its side, across (0 left, 1 right) and down (0 top, 1 bottom);
speeds are shares of it a second. Headings are degrees clockwise from straight up.

Without "given wave" the field holds one large rock that lies still in a corner, and no saucer is on its way.

| Word           | Means                                                      |
|----------------|------------------------------------------------------------|
| given wave = n | that wave's rocks, as they come                            |
| turn, thrust   | for so many seconds                                        |
| shoot ...      | a still rock or a saucer is put ahead of the ship and shot |
| ... hits you   | it flies into the ship, which has no grace left            |
| aside          | how far beside the ship's middle it comes                  |
| times          | what the next hit is multiplied by                         |
| grace          | seconds the ship cannot be hurt                            |

## At the start

### A game starts with three ships and three rocks, the ship in the middle, pointing up

- given wave = 1
- then lives = 3
- then score = 0
- then rocks = 3
- then across ~ 0.5
- then down ~ 0.5
- then heading = 0
- then speed = 0
- then grace ~ 2.5

## Flying

The ship is heavy: it keeps going where it went, so every push has to be paid back.

### The ship turns half way round in under a second

- when turn right = 0.5
- then heading ~ 103
- when turn left = 0.5
- then heading = 0

### Thrust pushes the ship the way it points

- when turn right = 0.44
- when thrust = 0.5
- then speed ~ 0.175
- then across > 0.52
- then down ~ 0.5

### The ship glides on when the thrust ends, and turning does not change its way

- when thrust = 0.5
- when turn right = 0.5
- then speed ~ 0.147
- then across ~ 0.5
- wait 2
- then speed ~ 0.073

### The ship goes no faster than half the field a second

- when thrust = 3
- then speed = 0.5

### What leaves the field comes back on the other side

- given down = 0.02
- when thrust = 0.6
- then down > 0.8

## Shooting

A shot that hits makes the next worth more; a shot wasted starts over. Aim.

### A held trigger shoots between four and five times a second

- when hold fire = 0.8
- then shots ~ 4

### A shot is gone after crossing a little more than half the field

- when shoot into space
- wait 0.75
- then shots = 1
- wait 0.15
- then shots = 0

### A shot comes back on the other side too

- given down = 0.1
- when shoot into space
- wait 0.4
- then shot down > 0.7

### A smaller rock pays more

| when              | then score |
|-------------------|-----------:|
| shoot large rock  |         20 |
| shoot medium rock |         50 |
| shoot small rock  |        100 |

### Every five hits without a miss are worth one more time, up to four

| given hits in a row | when             | then score |
|--------------------:|------------------|-----------:|
|                   0 | shoot small rock |        100 |
|                   4 | shoot small rock |        100 |
|                   5 | shoot small rock |        200 |
|                  10 | shoot small rock |        300 |
|                  15 | shoot small rock |        400 |
|                  40 | shoot small rock |        400 |

### A shot that hits nothing, or a lost ship, starts the count again

- given hits in a row = 15

| when             |
|------------------|
| shoot into space |
| rock hits you    |

- wait 1
- then times = 1

## Rocks

Each hit makes the field more crowded before it makes it emptier.

### A large rock breaks into two medium ones, those into two small ones, and those into nothing

| when              | then medium rocks | then small rocks | then rocks |
|-------------------|------------------:|-----------------:|-----------:|
| shoot large rock  |                 2 |                0 |          3 |
| shoot medium rock |                 0 |                2 |          3 |
| shoot small rock  |                 0 |                0 |          1 |

### The halves fly apart

| when              | wait | then nearest two halves |
|-------------------|-----:|-------------------------|
| shoot large rock  |    1 | > 0.06                  |
| shoot medium rock |    1 | > 0.1                   |

### A rock's size is what can be hit

- then large rock across ~ 0.1176
- then medium rock across ~ 0.0647
- then small rock across ~ 0.0324

### The last rock brings the next wave at once, clear of the ship

| given wave | when             | then wave |
|-----------:|------------------|----------:|
|          1 | shoot every rock |         2 |
|          4 | shoot every rock |         5 |

- then nearest rock >= 0.155

## Crystals

A prize out in the field: a reason to leave the safe middle.

### A large or medium rock leaves a crystal one time in three, a small one never

- then crystals in a hundred large rocks ~ 33
- then crystals in a hundred medium rocks ~ 33
- then crystals in a hundred small rocks = 0

### A crystal pays five hundred, whatever the hits in a row

- given hits in a row = 15
- when fly through crystal
- then score = 500
- then crystals = 0

### Each crystal after the first pays five hundred more, up to two thousand, until one is let fade

| when fly through crystal | then score |
|-------------------------:|-----------:|
|                        1 |        500 |
|                        2 |       1500 |
|                        4 |       5000 |
|                        5 |       7000 |

### A crystal let fade starts the count again

- when fly through crystal = 2
- when crystal fades
- when fly through crystal
- then score = 2000

### A crystal is there for seven seconds

- given crystals = 1
- wait 6.9
- then crystals = 1
- wait 0.2
- then crystals = 0

### There are three crystals at most

- given crystals = 3
- when shoot large rock = 10
- then crystals = 3

## Jumping

A way out that usually works: one jump in twenty is the ship's last.

### A jump puts the ship somewhere clear of rocks, standing still

- given wave = 8
- when thrust = 0.5
- when safe jump
- then speed = 0
- then nearest rock > 0.13

### One jump in twenty costs the ship

- then ships lost in a hundred jumps ~ 5

## The saucer

It will not let the player sit and turn in the middle.

### A saucer flies across in eight seconds and is gone

- when saucer comes
- then saucer = yes
- wait 7.9
- then saucer = yes
- wait 0.6
- then saucer = no

### Saucers come by themselves, the next after a wait that begins when the last is gone

- given saucers come

| wait | then saucers that came |
|-----:|-----------------------:|
|  8.9 |                 0 to 0 |
| 18.1 |                 1 to 1 |
| 25.5 |                 1 to 1 |
|   45 |                 2 to 3 |

### A saucer fires its first shot after half its wait, and then once every full wait

- given wave = 1
- given grace = 9
- when saucer comes

| wait | then saucer shots |
|-----:|------------------:|
| 0.65 |                 0 |
| 0.75 |                 1 |
|    2 |                 0 |
|  2.2 |                 1 |

### The better its AI, the truer a large saucer aims; a small one always does

| given  | when                | then aim off |
|--------|---------------------|--------------|
| chill  | large saucer shoots | <= 34.5      |
| sharp  | large saucer shoots | <= 20.1      |
| wicked | large saucer shoots | <= 9.2       |
| chill  | small saucer shoots | <= 2.4       |

### CHILL saucers are as keen as two waves before, WICKED ones as three waves on

| given  | given wave | then seconds between saucer shots | then latest saucer |
|--------|-----------:|-----------------------------------|--------------------|
| chill  |          6 | ~ 1.04                            | ~ 14.4             |
| wicked |          2 | ~ 0.92                            | ~ 13.2             |

### A saucer's shots are slower than yours, and gone in under a second

- when large saucer shoots
- then saucer shot speed ~ 0.382
- wait 1
- then saucer shots = 0

### A small saucer pays five times a large one

| when               | then score |
|--------------------|-----------:|
| shoot large saucer |        200 |
| shoot small saucer |       1000 |

- then saucer = no

### A saucer counts as a hit in a row

- given hits in a row = 5
- when shoot large saucer
- then score = 400

## Losing a ship

The field goes on without the ship, and waits until there is room for the next.

### A rock, a saucer and a saucer's shot each cost a ship

| when                 |
|----------------------|
| rock hits you        |
| saucer hits you      |
| saucer shot hits you |

- then ship = no
- then lives = 2

### Only what touches the ship costs one

| given aside | when                 | then ship |
|------------:|----------------------|-----------|
|        0.07 | rock hits you        | no        |
|        0.08 | rock hits you        | yes       |
|       0.035 | saucer hits you      | no        |
|       0.045 | saucer hits you      | yes       |
|       0.012 | saucer shot hits you | no        |
|       0.022 | saucer shot hits you | yes       |

### Whatever the ship flies into breaks too, and pays nothing

| when            | then medium rocks |
|-----------------|------------------:|
| rock hits you   |                 2 |
| saucer hits you |                 0 |

- then score = 0
- then saucer = no

### The next ship comes after a second and a half

- given across = 0.2
- when rock hits you

| wait | then ship |
|-----:|-----------|
|  1.5 | no        |
|  1.7 | yes       |

### The next ship is at rest in the middle, with two and a half seconds of grace

- given across = 0.2
- when rock hits you
- wait 1.7
- then across ~ 0.5
- then speed = 0
- then grace ~ 2.5

### The next ship waits until no rock is near the middle

- when rock hits you
- given rock in the middle
- wait 5
- then ship = no
- given middle clear
- wait 0.5
- then ship = yes

### Nothing hurts the ship during its grace

- given grace = 1
- when rock flies at you
- then ship = yes
- wait 1.1
- then ship = no

### A ship is won every ten thousand points

| given score | when             |
|------------:|------------------|
|        9980 | shoot large rock |
|        9900 | shoot small rock |
|       19900 | shoot small rock |

- then lives = 4

## The end

## Another game

As in [other arcade games](../../shared/another-game.md), in this game's words:

- shares: another game
  - where place is wave
  - where lose the game is given lives = 1; when rock hits you
  - where full is 3

## Wave by wave

One rock more each wave, and the saucers come and shoot more often. The first two are slower, to learn to steer.

### What each wave brings

| given wave | then large rocks | then slowest rock | then fastest rock | then soonest saucer | then latest saucer | then seconds between saucer shots |
|-----------:|-----------------:|-------------------|-------------------|---------------------|--------------------|-----------------------------------|
|          1 |                3 | >= 0.023          | <= 0.053          | ~ 9                 | ~ 18               | ~ 1.4                             |
|          2 |                4 | >= 0.031          | <= 0.069          | ~ 8.4               | ~ 16.8             | ~ 1.28                            |
|          3 |                5 | >= 0.036          | <= 0.081          | ~ 7.8               | ~ 15.6             | ~ 1.16                            |
|          4 |                6 | >= 0.036          | <= 0.081          | ~ 7.2               | ~ 14.4             | ~ 1.04                            |
|          5 |                7 | >= 0.036          | <= 0.081          | ~ 6.6               | ~ 13.2             | ~ 0.92                            |
|          6 |                8 | >= 0.036          | <= 0.081          | ~ 6                 | ~ 12               | ~ 0.8                             |
|          7 |                9 | >= 0.036          | <= 0.081          | ~ 5.4               | ~ 10.8             | ~ 0.7                             |
|          8 |               10 | >= 0.036          | <= 0.081          | ~ 5.4               | ~ 10.8             | ~ 0.7                             |
|         12 |               14 | >= 0.036          | <= 0.081          | ~ 5.4               | ~ 10.8             | ~ 0.7                             |
|         20 |               14 | >= 0.036          | <= 0.081          | ~ 5.4               | ~ 10.8             | ~ 0.7                             |

### Whoever just stands in the middle is hit within half a minute, and twice as soon on the sixth wave

| given  | given wave | then seconds you last standing still |
|--------|-----------:|--------------------------------------|
| sharp  |          1 | ~ 25.3                               |
| sharp  |          3 | ~ 17                                 |
| sharp  |          6 | ~ 12                                 |
| wicked |          1 | ~ 18.6                               |
| wicked |          6 | ~ 10.7                               |

### Small saucers come from five thousand points on, and more of them each wave

| given score | given wave | then small saucers in a hundred |
|------------:|-----------:|---------------------------------|
|        4990 |          1 | ~ 0                             |
|        5000 |          1 | ~ 33                            |
|        5000 |          2 | ~ 38                            |
|        5000 |          3 | ~ 43                            |
|        5000 |          5 | ~ 53                            |
|        5000 |          8 | ~ 68                            |
|        5000 |         20 | ~ 75                            |
