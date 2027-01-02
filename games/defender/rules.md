# Defender

Slide a cannon along the ground and shoot a marching block of invaders out of the sky, one careful shot at
a time, before it lands.

Its waves are in [levels.md](levels.md).

- goal: score
- risk: lives
- over: game over
- cute: none

Places and lengths are shares of the field's width, across (0 left, 1 right) and up (0 the ground); it is as high as it
is wide. Speeds are shares of it a second.

Without "given wave" the first wave's invaders hold still, and no bomb, saucer or diver comes until a rule sends one.

| Word               | Means                                                |
|--------------------|------------------------------------------------------|
| given invaders = n | only the first n are left, counted from the top left |
| shoot ...          | the cannon's shot meets it                           |
| times              | what the next invader is multiplied by               |
| playing            | the cannon is there and can move                     |

## At the start

### A game starts with three cannons, the first in the middle, and four whole shields

- then lives = 3
- then score = 0
- then wave = 1
- then shield blocks = 48
- then across ~ 0.5

## The cannon

One cannon, on the ground, with no way up: where it stands is all the player decides.

### The cannon crosses the field in two and a half seconds

- when right = 1
- then across ~ 0.9
- when left = 1.9
- then across ~ 0.16

### The cannon stops almost at once when let go

- when right = 0.5
- wait 0.1
- then speed = 0

### The cannon stays on the field

| when      | then across |
|-----------|------------:|
| left = 3  |      0.0375 |
| right = 3 |      0.9625 |

## One shot at a time

The next shot waits for the last to hit or to leave. A near shot comes back sooner than a far one, and a miss costs most.

### Only one shot is in the air

- given invaders = 1
- when hold fire = 0.8
- then shots = 1

### A shot climbs the field in a little over a second

- given invaders = 1
- when fire
- wait 0.5
- then shot up ~ 0.49
- wait 0.65
- then shots = 0

## Points

The top rows pay most, later waves more, and a run of hits without a miss multiplies it all.

### The higher kinds of invader pay more

| when          | then score |
|---------------|-----------:|
| shoot squid   |         30 |
| shoot crab    |         20 |
| shoot octopus |         10 |

- then invaders = 39

### Every invader pays its points once for each wave

| given wave | when        | then score |
|-----------:|-------------|-----------:|
|          2 | shoot squid |         60 |
|          4 | shoot squid |        120 |
|          7 | shoot squid |        210 |

### Every three hits without a miss are worth one more time, up to twelve

| given hits in a row | when          | then score |
|--------------------:|---------------|-----------:|
|                   0 | shoot octopus |         10 |
|                   2 | shoot octopus |         10 |
|                   3 | shoot octopus |         20 |
|                   6 | shoot octopus |         30 |
|                  20 | shoot octopus |         70 |
|                  21 | shoot octopus |         80 |
|                  33 | shoot octopus |        120 |
|                  60 | shoot octopus |        120 |

### Every tenth hit in a row loads a lance

| given hits in a row | when          | then lance is loaded |
|--------------------:|---------------|----------------------|
|                   8 | shoot octopus | no                   |
|                   9 | shoot octopus | yes                  |
|                  19 | shoot octopus | yes                  |
|                  24 | shoot octopus | no                   |

### A lance takes a whole column, each invader in it worth one time more than the last, and is no miss

- given lance is loaded
- when shoot up a full column
- then invaders = 36
- then score = 350
- then hits in a row = 4
- then shield blocks = 48

### A shot that hits nothing, or a lost cannon, ends the run

- given invaders = 1
- given hits in a row = 9

| when          |
|---------------|
| fire          |
| bomb hits you |

- wait 1.2
- then times = 1

### A cannon is won at five thousand points, and every ten thousand after

| given score |
|------------:|
|        4990 |
|       14990 |
|       24990 |

- when shoot octopus
- then lives = 4

## The march

The block sways and sinks, and quickens as it thins out: the last ones are the hardest to hit.

### The fewer are left, the faster they step

| given invaders | then seconds between steps |
|---------------:|----------------------------|
|             40 | ~ 0.52                     |
|             20 | ~ 0.26                     |
|             10 | ~ 0.13                     |
|              1 | ~ 0.065                    |

### At the edge the block drops and turns back

- when invaders reach the edge
- then invaders go = left
- then they sank ~ 0.0208

### Left alone, the first wave's block sinks seven times in half a minute

- given invaders march

| wait | then they sank |
|-----:|----------------|
|    5 | ~ 0.0208       |
|   30 | ~ 0.146        |

### Invaders that reach the ground end the game, however many cannons are left

- given lives = 3
- when invaders land
- wait 1
- then game over = yes

### A cleared field brings the next wave after a second and a half

- when shoot every invader
- wait 1.4
- then wave = 2
- then invaders = 0
- wait 0.2
- then invaders = 50

## Bombs and shields

Shields stop everything, the cannon's own shots too, and wear away block by block.

### At most four bombs fall at once

- when bombs fall = 9
- then bombs = 4

### CHILL invaders take a third longer between bombs, WICKED ones no less than SHARP

| given  | given wave | then seconds between bombs |
|--------|-----------:|---------------------------:|
| chill  |          2 |               0.62 to 1.84 |
| wicked |          2 |               0.47 to 1.38 |

### WICKED invaders drop every other bomb from right above the cannon

| given  | given across | then bombs from above you in a hundred |
|--------|-------------:|---------------------------------------:|
| chill  |          0.4 |                                0 to 30 |
| sharp  |          0.4 |                                0 to 30 |
| wicked |          0.4 |                               40 to 75 |

### A shot and a bomb each take a block out of a shield

| when             |
|------------------|
| shoot shield     |
| bomb hits shield |

- then shield blocks = 47
- then shots = 0
- then bombs = 0

### A bomb falls between two shields if there is room for it, and only then

| when bomb falls at | then shield blocks | then lives |
|-------------------:|-------------------:|-----------:|
|               0.46 |                 47 |          3 |
|              0.465 |                 48 |          2 |
|              0.535 |                 48 |          2 |
|               0.54 |                 47 |          3 |

### Invaders low enough go through the shields

- when invaders reach the shields
- then shield blocks < 48
- then lives = 3

### Whoever just stands in the middle is hit, sooner on each wave to the fifth, and WICKED invaders halve the time

| given  | given wave | then seconds you last standing still |
|--------|-----------:|--------------------------------------|
| sharp  |          1 | ~ 13                                 |
| sharp  |          2 | ~ 8.9                                |
| sharp  |          3 | ~ 7.8                                |
| sharp  |          5 | ~ 5.75                               |
| wicked |          1 | ~ 7                                  |
| wicked |          3 | ~ 4.2                                |

### A new wave has new shields

- given shield blocks = 5
- when shoot every invader
- wait 1.6
- then shield blocks = 48

### A bomb costs a cannon, and play stops for two and a half seconds

- when bomb hits you
- then lives = 2
- then invaders = 40
- wait 2.3
- then playing = no
- wait 0.2
- then playing = yes
- then bombs = 0

### What was coming down on the lost cannon does not wait for the next one

- given wave = 3

| when        |
|-------------|
| diver comes |
| ray comes   |

- wait 1.9
- when bomb hits you
- wait 2.6
- then diver = no
- then saucer = no

### The next cannon cannot shoot for its first second

- given invaders = 1
- when bomb hits you
- wait 2.5
- when hold fire = 0.5
- then shots = 0
- wait 0.8
- when hold fire = 0.1
- then shots = 1

## The saucer

It crosses the top for whoever dares to look away from the block, and from the second wave it may be hunting.

### A saucer comes every six to twelve seconds

- then seconds between saucers = 6 to 12

### A saucer passes in six and a half seconds

- when saucer comes

| wait | then saucer |
|-----:|-------------|
|  6.3 | yes         |
|  6.6 | no          |

### A saucer drops one bomb, half way

- when saucer comes

| wait | then saucer bombs |
|-----:|------------------:|
|  2.9 |                 0 |
|  3.1 |                 1 |

### Its bomb falls on when the saucer has left

- when saucer comes
- wait 6.8
- then saucer = no
- then lives = 2

### A saucer that is shot takes its bomb with it

- when saucer comes
- wait 3.1
- when shoot saucer
- then saucer bombs = 0

### A saucer pays fifty to three hundred, and is no part of a run

- given hits in a row = 9
- when shoot saucer
- then score = 50 to 300
- then times = 4
- then saucer = no

### From the second wave about one saucer in three comes with a ray, until one has

| given wave | then rays in a hundred saucers |
|-----------:|--------------------------------|
|          1 | ~ 0                            |
|          2 | ~ 35                           |
|          6 | ~ 35                           |

### A wave has one ray at most

- given wave = 2
- given ray came
- then rays in a hundred saucers = 0

### The ray hunts the cannon before it charges above it

- given wave = 2
- when ray comes

| wait | then charging |
|-----:|---------------|
|  1.7 | no            |
|  1.9 | yes           |

### The ray charges for nearly two seconds, and then burns all below

- given wave = 2
- when ray comes

| wait | then lives | then invaders |
|-----:|-----------:|---------------|
|  3.5 |          3 | <= 50         |
|  3.8 |          2 | <= 49         |

### The ray burns out in less than half a second, and the saucer with it: only the invaders it burned pay

Here it burned two columns.

- given wave = 2
- when ray comes
- wait 1.9
- when right = 0.5

| wait | then saucer |
|-----:|-------------|
|  1.5 | yes         |
|  1.9 | no          |

- then score = 360

### A charging ray no longer follows: get out from under it

- given wave = 2
- when ray comes
- wait 1.9
- when right = 0.5
- wait 1.6
- then lives = 3
- then invaders < 50

### A ray charges after four seconds, even if the cannon will not stand still

- given wave = 2
- when ray comes
- when dodge = 3.8
- then charging = no
- when dodge = 0.4
- then charging = yes

### A ray can be shot down before it burns

- given wave = 2
- when ray comes
- wait 2.5
- when shoot saucer
- wait 3
- then lives = 3
- then invaders = 50

## Divers

From the third wave the block is not the only thing coming down.

### An invader shakes for most of a second, leaves the block and dives at the cannon

- given wave = 3
- given next dive = 0
- wait 0.7
- then diver = no
- wait 0.2
- then diver = yes
- then invaders = 29

### A diver falls at a third of the field a second, and steers for the cannon

- given wave = 3
- given across = 0.2
- when diver comes
- wait 1
- then diver fell ~ 0.3125
- then diver came nearer ~ 0.125

### A diver that meets the cannon costs it

- given wave = 3
- when diver hits you
- then lives = 2
- then diver = no

### A diver that misses is gone in the ground

- given wave = 3
- given across = 0.05
- when diver comes
- wait 4
- then diver = no
- then lives = 3

### A shot diver pays double, whatever the run

- given wave = 3
- given hits in a row = 9

| when                | then score |
|---------------------|-----------:|
| shoot squid diver   |        180 |
| shoot crab diver    |        120 |
| shoot octopus diver |         60 |

### Divers come from the third wave on, every seven to twelve seconds

| given wave | then divers come |
|-----------:|------------------|
|          1 | no               |
|          2 | no               |
|          3 | yes              |
|          4 | yes              |
|          5 | yes              |
|          6 | yes              |
|         12 | yes              |

- then seconds between dives = 7 to 12

### The last five never dive

- given wave = 3

| given invaders | given next dive | wait | then dives |
|---------------:|----------------:|-----:|-----------:|
|              5 |               0 |   60 |          0 |
|              6 |               0 |   60 |          1 |

## The mothership

Every fifth wave the block is only the doorway.

### Every fifth wave a mothership comes when the block is gone

| given wave | when                | then mothership |
|-----------:|---------------------|-----------------|
|          4 | shoot every invader | no              |
|          5 | shoot every invader | yes             |
|          9 | shoot every invader | no              |
|         10 | shoot every invader | yes             |

### Each mothership is tougher, faster and quicker to shoot than the last

| given wave | when             | then hits it takes | then mothership speed | then seconds between volleys |
|-----------:|------------------|-------------------:|-----------------------|------------------------------|
|          5 | mothership comes |                 16 | ~ 0.1625              | ~ 1.05                       |
|         10 | mothership comes |                 24 | ~ 0.192               | ~ 0.96                       |
|         15 | mothership comes |                 32 | ~ 0.221               | ~ 0.87                       |
|         30 | mothership comes |                 56 | ~ 0.308               | ~ 0.6                        |
|         50 | mothership comes |                 88 | ~ 0.425               | ~ 0.42                       |

### A mothership drops three bombs at a time, the first after a moment

- given wave = 5
- when mothership comes
- wait 1.3
- then bombs = 0
- wait 0.2
- then bombs = 3

### A mothership turns at the edges: it does not leave

- given wave = 5
- when mothership comes
- given grace for the cannon
- wait 30
- then mothership = yes
- then mothership on the field = yes

### A hit on the mothership pays ten, and the last one five hundred more for each wave

| given wave | when             | when             | then score | when                  | then score |
|-----------:|------------------|------------------|-----------:|-----------------------|-----------:|
|          5 | mothership comes | shoot mothership |         10 | shoot mothership down |       2660 |
|         10 | mothership comes | shoot mothership |         10 | shoot mothership down |       5240 |

### The wave is over when the mothership is down

- given wave = 5
- when mothership comes
- when shoot mothership down
- wait 1.6
- then wave = 6
- then mothership = no

## Another game

As in [other arcade games](../../shared/another-game.md), in this game's words:

- shares: another game
  - where place is wave
  - where lose the game is given lives = 1; when bomb hits you
  - where full is 3

## The waves

Five blocks take turns. Every second or third one has no shields, and drops slower bombs but more of them.

### Each wave marches and drops faster than the last, to the fifth

| given wave | then invaders | then shields | then seconds between steps | then one drop | then first bomb after | then seconds between bombs | then bomb speed |
|-----------:|--------------:|-------------:|----------------------------|---------------|-----------------------|---------------------------:|-----------------|
|          1 |            40 |            4 | ~ 0.52                     | ~ 0.0208      | ~ 3.5                 |                     1 to 3 | ~ 0.267         |
|          2 |            50 |            4 | ~ 0.484                    | ~ 0.025       | ~ 2                   |               0.47 to 1.38 | ~ 0.417         |
|          3 |            30 |            0 | ~ 0.447                    | ~ 0.0292      | ~ 2                   |               0.31 to 0.84 | ~ 0.375         |
|          4 |            40 |            4 | ~ 0.411                    | ~ 0.0333      | ~ 2                   |                0.36 to 0.9 | ~ 0.458         |
|          5 |            48 |            0 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |               0.22 to 0.57 | ~ 0.417         |

### The same five come again, the first two with a row more, and from then on it gets no harder

| given wave | then invaders | then shields | then seconds between steps | then one drop | then first bomb after | then seconds between bombs | then bomb speed |
|-----------:|--------------:|-------------:|----------------------------|---------------|-----------------------|---------------------------:|-----------------|
|          6 |            50 |            4 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                0.4 to 1.25 | ~ 0.333         |
|          7 |            60 |            4 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                0.35 to 0.9 | ~ 0.417         |
|          8 |            30 |            0 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                0.25 to 0.6 | ~ 0.375         |
|          9 |            40 |            4 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                 0.3 to 0.7 | ~ 0.458         |
|         10 |            48 |            0 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                 0.2 to 0.5 | ~ 0.417         |
|         11 |            50 |            4 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                0.4 to 1.25 | ~ 0.333         |
|         12 |            60 |            4 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                0.35 to 0.9 | ~ 0.417         |
|         13 |            30 |            0 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                0.25 to 0.6 | ~ 0.375         |
|         14 |            40 |            4 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                 0.3 to 0.7 | ~ 0.458         |
|         15 |            48 |            0 | ~ 0.374                    | ~ 0.0333      | ~ 2                   |                 0.2 to 0.5 | ~ 0.417         |
