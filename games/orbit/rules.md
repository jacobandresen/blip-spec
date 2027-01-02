# Orbit

Fly round the rim of a tunnel and shoot into the middle of it, taking each swirl of foes whole before it
gathers and dives back out at you, home past eight stops.

The swirls of its stops are in [levels.md](levels.md).

- goal: score
- risk: lives
- cute: none

Places on the ring are hours of a clock: 12 at the top, 3 to the right, 6 at the bottom, where the ship starts.
How far out a thing is goes from 0, the middle of the tunnel, to 1, the ring the ship flies on.

Nothing comes by itself in a rule, unless a "given" or a "when" brings it.

| Word                  | Means                                                                            |
|-----------------------|----------------------------------------------------------------------------------|
| swirl                 | eight foes that fly in one after another and settle round the middle             |
| foes = n              | that many have settled, and no swirl is still to come                            |
| whole swirls in a row | how many have been shot down to the last foe, none missed between                |
| pace                  | how fast everything but the ship flies: at 1 a dive takes two and a half seconds |
| bolt                  | a foe's shot                                                                     |
| run                   | what the next foe is multiplied by                                               |

## At the start

### A game starts with three ships, at the bottom of the ring

- then lives = 3
- then score = 0
- then wave = 1
- then ship = 6
- then cannon = 0
- then double shot = no
- then shield = no

## The ship

It flies to where you point. The whole ring is never more than a second away.

### The ship flies the short way to the place pointed at

| when              | then ship |
|-------------------|-----------|
| point right = 1.2 | ~ 3       |
| point up = 1.2    | ~ 12      |
| point left = 1.2  | ~ 9       |

### Half the ring takes the ship a second

- when point up = 0.8
- then ship != 12
- when point up = 0.3
- then ship ~ 12

### The ship stops almost at once when let go

- when point right = 0.3
- wait 0.15
- then speed = 0

### Pointed at where it already is, the ship goes on round

- when point down = 1
- then ship ~ 11.8
- when point down = 1
- then ship ~ 6

## Shots

A shot needs time to reach the middle, and only a few fly at once: aim beats a held button.

### A shot reaches the middle in seven tenths of a second

- when fire
- wait 0.6
- then shots = 1
- wait 0.15
- then shots = 0

### At most four shots are in the air

- when hold fire = 0.65
- then shots = 4

## Foes

A far foe is small and quick to miss, so it pays most. A whole swirl pays better than anything.

### The further in a foe is, the more it pays

| when shoot foe | then score |
|---------------:|-----------:|
|            0.2 |        150 |
|            0.5 |        100 |
|            0.8 |         50 |

### The further in a foe is, the further beside it a shot may go

| given shots go hours aside | when shoot foe | then score |
|---------------------------:|---------------:|-----------:|
|                        0.3 |            0.2 |        150 |
|                       0.15 |            0.5 |        100 |
|                        0.3 |            0.5 |          0 |
|                       0.15 |            0.7 |         50 |
|                        0.3 |            0.7 |          0 |

### A swirl is eight foes, an eighth of a second apart

- when swirl comes
- then foes = 8
- then seconds between its foes ~ 0.121

### A swirl flies for four seconds before it settles

- when swirl comes
- wait 4
- then settled foes = 0
- wait 2.5
- then settled foes = 8

### A whole swirl shot on its way pays five hundred, and more for each in a row up to eight

| given whole swirls in a row | when shoot whole swirl | then score |
|----------------------------:|-----------------------:|-----------:|
|                           0 |                    0.5 |       1300 |
|                           1 |                    0.5 |       1800 |
|                           2 |                    0.5 |       3100 |
|                           3 |                    0.5 |       4400 |
|                           4 |                    0.5 |       5700 |
|                           7 |                    0.5 |       9600 |
|                           9 |                    0.5 |      10400 |

### The run multiplies every foe too

| given whole swirls in a row | when shoot foe | then score |
|----------------------------:|---------------:|-----------:|
|                           1 |            0.5 |        100 |
|                           2 |            0.5 |        200 |
|                           3 |            0.5 |        300 |
|                           4 |            0.5 |        400 |
|                           8 |            0.5 |        800 |
|                           9 |            0.5 |        800 |

### Every third whole swirl in a row brings a shooting star

| given whole swirls in a row | when shoot whole swirl | then star |
|----------------------------:|-----------------------:|-----------|
|                           0 |                    0.5 | no        |
|                           1 |                    0.5 | no        |
|                           2 |                    0.5 | yes       |
|                           4 |                    0.5 | no        |
|                           5 |                    0.5 | yes       |

### A star caught pays two thousand for every three in the run, up to eight, and fills the cannon

| given whole swirls in a row | when       | then score |
|----------------------------:|------------|-----------:|
|                           0 | catch star |       2000 |
|                           3 | catch star |       2000 |
|                           6 | catch star |       4000 |
|                          12 | catch star |       8000 |
|                          30 | catch star |       8000 |

- then cannon = 1
- then star = no

### The ship catches a star that touches it, and none beside it

| given star hours aside | when       | then star |
|-----------------------:|------------|-----------|
|                   0.28 | catch star | no        |
|                   0.37 | catch star | yes       |

### A star comes down on the far side of the ring, and waits there for two and a half seconds

- given whole swirls in a row = 2
- when shoot whole swirl = 0.5
- wait 2
- then hours to the star ~ 4.4
- wait 2.5
- then star = yes
- wait 1.5
- then star = no

### One foe that settles ends the run

- given whole swirls in a row = 4
- when swirl comes
- wait 7
- then run = 1

### Four swirls make a wave, and the next comes when the last foe is gone

- given foes = 1
- when shoot foe = 0.2
- wait 0.7
- then wave = 1
- wait 0.4
- then wave = 2

## Dives

What gathers in the middle comes back out, on a path that sways across the ring.

### A foe glows for about a second before it dives

- when foe glows
- wait 0.9
- then diving = no
- wait 0.2
- then diving = yes

### A dive passes the ring in three seconds, and the foe comes round again

- given ship cannot be hurt
- when foe dives
- wait 2.4
- then diving = yes
- wait 0.5
- then diving = no
- then foes = 1

### The better their AI, the more often they dive

| given  | then seconds between dives |
|--------|----------------------------|
| chill  | ~ 3.33                     |
| sharp  | ~ 2.5                      |
| wicked | ~ 1.88                     |

### A diver fires once, while it is still deep

- when foe dives
- wait 1.5
- then bolts = 1

### A bolt flies straight out and takes over a second

- given bolt ahead = 0.34
- wait 1.2
- then lives = 3
- wait 0.2
- then lives = 2

### A bolt that comes an hour aside misses, but a WICKED one bends toward the ship from nearly three

| given  | given bolt hours aside | wait | then lives |
|--------|-----------------------:|-----:|-----------:|
| chill  |                      1 |  1.4 |          3 |
| sharp  |                      1 |  1.4 |          3 |
| wicked |                    2.5 |  1.4 |          2 |
| wicked |                    3.4 |  1.4 |          3 |

### What only passes beside the ship does no harm

| given bolt hours aside | wait | then lives |
|-----------------------:|-----:|-----------:|
|                    0.1 |  1.4 |          2 |
|                   0.25 |  1.4 |          3 |

### Nor does a rock, or a diver that sweeps by

| given diver hours aside | given rock hours aside | wait | then lives |
|------------------------:|-----------------------:|-----:|-----------:|
|                       3 |                    0.2 |    3 |          2 |
|                       3 |                    0.4 |    3 |          3 |
|                    0.15 |                     -3 |    3 |          2 |
|                    0.45 |                     -3 |    3 |          3 |

### Whoever stays in one place is hit, sooner at the later stops, and soonest by WICKED foes

| given  | given wave | then seconds you last standing still |
|--------|-----------:|--------------------------------------|
| sharp  |          1 | ~ 17.9                               |
| sharp  |         10 | ~ 13.6                               |
| sharp  |         22 | ~ 10                                 |
| wicked |          2 | ~ 6.85                               |
| wicked |          7 | ~ 6.9                                |

### The last five dive twice as often, and fewer dive while swirls still come

| given wave | then seconds between dives of the last five | then seconds between dives while swirls come |
|-----------:|---------------------------------------------|----------------------------------------------|
|          1 | ~ 1.25                                      | ~ 3.75                                       |
|         24 | ~ 0.7                                       | ~ 2.1                                        |

### Foes left over slip away into the dark, and the wave is over

- given foes = 5
- given ship cannot be hurt
- wait 16
- then foes = 5
- wait 22
- then wave = 2

## The cannon

Foes shot fill it. It is slow and wide, and takes what shots cannot.

### Every foe shot fills the cannon a little: twenty-four fill it up

- when shoot foe = 0.5
- then cannon ~ 0.0417
- when shoot foes = 23
- then cannon = 1
- when shoot foe = 0.5
- then cannon = 1

### The cannon fires from a third full, and is empty after

| given cannon | when        | then cannon shots | then cannon |
|-------------:|-------------|------------------:|------------:|
|          0.3 | fire cannon |                 0 |         0.3 |
|         0.35 | fire cannon |                 1 |           0 |
|            1 | fire cannon |                 1 |           0 |

### The fuller the cannon, the wider it sweeps

| given cannon | when        | then hours swept |
|-------------:|-------------|------------------|
|          0.4 | fire cannon | ~ 0.78           |
|          0.7 | fire cannon | ~ 1.08           |
|            1 | fire cannon | ~ 1.375          |

### The cannon's wave takes a second and a half to the middle, twice as long as a shot

- given cannon = 1
- when fire cannon

| wait | then cannon shots |
|-----:|------------------:|
| 1.35 |                 1 |
| 1.65 |                 0 |

### The cannon takes every foe, bolt and rock before it

- given cannon = 1
- given bolt ahead = 0.4
- given rock ahead = 0.3
- when fire cannon
- wait 1.5
- then bolts = 0
- then rocks = 0
- then score = 300
- then lives = 3

## Rocks and gates

They come up the tunnel down a lane that lights up first: a warning, and a way past.

### A lane is lit for a second before anything comes down it

- when lane lights for rock
- wait 0.8
- then rock moves = no
- wait 0.3
- then rock moves = yes

### A rock is on the ring two seconds after it starts

- when lane lights for rock
- wait 2.8
- then lives = 3
- wait 0.5
- then lives = 2

### A gate is on the ring over two seconds after it starts

- given gate ahead = 0.1

| wait | then lives |
|-----:|-----------:|
|  2.1 |          3 |
|  2.5 |          2 |

### Where a stop has rocks or gates they keep coming

| given stop | given                  | given               | wait | then rocks that came | then gates that came |
|-----------:|------------------------|---------------------|-----:|---------------------:|---------------------:|
|          2 | wave goes on by itself | ship cannot be hurt |   20 |               3 to 6 |               0 to 0 |
|          3 | wave goes on by itself | ship cannot be hurt |   20 |               0 to 0 |               3 to 5 |
|          8 | wave goes on by itself | ship cannot be hurt |   20 |               1 to 4 |               1 to 4 |

### Two lanes are never close together

- given stop = 8
- then hours between two lanes >= 2.4

### A shot does nothing to a rock

- given rock ahead = 0.5
- when shoot rock
- then score = 0
- then rocks = 1
- then rock hits = 1

### A gate's beam reaches nearly an hour to either side

- given ship cannot be hurt
- given gate ahead = 0.5
- then gate half width ~ 0.88

### Shooting a post opens the gate and pays two hundred, and the other post pays as much

- given gate ahead = 0.5
- when shoot post
- then score = 200
- then gates opened = 1
- when shoot other post
- then score = 400
- then gates opened = 1
- then gates = 0

### An open gate lets the ship through

- given gate ahead = 0.5
- when shoot post
- wait 2.5
- then lives = 3

## The buoys

When a wave's swirls are all in, a gift passes in front of the ship. The middle one is the one to want.

### Three buoys come a second after the last swirl has settled

- given foes = 8
- wait 0.9
- then buoys = 0
- wait 0.3
- then buoys = 3

### The buoys stay seven seconds

- given foes = 8
- given ship cannot be hurt
- wait 8
- then buoys = 3
- wait 1
- then buoys = 0

### The buoys shoot back

- given foes = 8
- given ship cannot be hurt
- wait 3.3
- then bolts = 1

### A buoy pays two hundred, and the last of the three a thousand

- given foes = 8
- given ship cannot be hurt
- wait 2
- when shoot side buoy
- when shoot other side buoy
- then score = 400
- when shoot middle buoy
- then score = 1400

### The middle buoy gives a double shot

- given foes = 8
- given ship cannot be hurt
- wait 2

| when              | then double shot |
|-------------------|------------------|
| shoot side buoy   | no               |
| shoot middle buoy | yes              |

- then buoys = 2

## Losing a ship

A lost ship takes the run, the double shot and the cannon with it.

### A foe, a bolt, a rock and a gate all cost a ship

| when          |
|---------------|
| foe hits you  |
| bolt hits you |
| rock hits you |
| gate hits you |

- then lives = 2

### A lost ship takes the run, the double shot and the cannon with it

- given whole swirls in a row = 4
- given double shot
- given cannon = 0.9
- when bolt hits you
- then run = 1
- then double shot = no
- then cannon = 0

### The next ship comes after a second and a half, where the last one was

- when point right = 1
- when bolt hits you

| wait | then flying |
|-----:|-------------|
|  1.3 | no          |
|  1.5 | yes         |

- then ship ~ 3

### The next ship is safe for two seconds

- when bolt hits you

| wait | when          | then lives |
|-----:|---------------|-----------:|
|  3.5 | bolt hits you |          2 |
|  3.8 | bolt hits you |          1 |

### A shield takes one hit

- given shield
- when bolt hits you
- then lives = 3
- then shield = no

### A broken shield leaves a second to get clear

- given shield
- when bolt hits you

| wait | when          | then lives |
|-----:|---------------|-----------:|
|    1 | bolt hits you |          3 |
|  1.3 | bolt hits you |          2 |

### An extra ship comes at twenty thousand points, and every fifty thousand after

| given score |
|------------:|
|       19900 |
|       69900 |
|      119900 |

- when shoot foe = 0.5
- then lives = 4

## A second pilot

They share the ships and the score, and can do one thing no one can alone.

### A second pilot may join the trip, with no ships of their own

- when second pilot joins
- then pilots = 2
- then lives = 3

### Two cannons fired together join into one, as wide as both

- when second pilot joins
- given cannon = 1
- given second cannon = 1
- when fire both cannons
- then hours swept ~ 2.75

## The stops

Three waves to a stop, then a flight where nothing can hurt, and help from a friend whose call was answered.

### A stop is three waves

| given wave | then stop |
|-----------:|----------:|
|          1 |         1 |
|          3 |         1 |
|          4 |         2 |
|         12 |         4 |
|         24 |         8 |

### After the third wave comes the bonus flight

- given wave = 3
- when clear the wave
- wait 3
- then bonus flight = no
- wait 0.4
- then bonus flight = yes

### The bonus flight is four flights of eight: a hundred a foe, a thousand a flight, five thousand for them all

- given wave = 3
- when clear the wave

| when shoot flights | then score |
|-------------------:|-----------:|
|                  0 |          0 |
|                  1 |       1800 |
|                  3 |       5400 |
|                  4 |      12200 |

- then lives = 3

### An answered call pays two thousand and brings the friend's help

| given wave | given whole swirls got | given gates opened | when           | when shoot flights | then shield | then double shot | then cannon |
|-----------:|-----------------------:|-------------------:|----------------|-------------------:|-------------|------------------|------------:|
|          3 |                      1 |                  3 | clear the wave |                  0 | yes         | no               |           0 |
|          6 |                      1 |                  3 | clear the wave |                  0 | no          | yes              |           0 |
|          9 |                      1 |                  3 | clear the wave |                  0 | no          | no               |           1 |

- then score = 2000

### A call not answered brings nothing

| given wave |
|-----------:|
|          3 |
|          9 |

- given gates opened = 2
- when clear the wave
- when shoot flights = 0
- then score = 0
- then shield = no
- then cannon = 0

### Hitting the rocks too often is no answer

- given wave = 6

| given rock hits | when           | when shoot flights | then score |
|----------------:|----------------|-------------------:|-----------:|
|               5 | clear the wave |                  0 |       2000 |
|               6 | clear the wave |                  0 |          0 |

### The fourth friend's blanket slows a wave by a quarter

- given wave = 12
- when clear the wave
- when shoot flights = 0
- wait 2
- when press
- then wave = 13
- then pace ~ 0.854

### The blanket is gone with the next wave

- given wave = 12
- when clear the wave
- when shoot flights = 0
- wait 2
- when press
- when clear the wave
- wait 0.1
- then wave = 14
- then pace ~ 1.157

### The next stop begins by itself after four seconds, but half way home it waits for you

| given wave | when           | when shoot flights | wait | then wave | when  | then wave |
|-----------:|----------------|-------------------:|-----:|----------:|-------|----------:|
|          3 | clear the wave |                  0 |    5 |         4 | press |         4 |
|         12 | clear the wave |                  0 |    5 |        12 | press |        13 |

## Harder

Every wave from the first to the last presses a little more.

### Everything flies faster, and more of them dive and shoot

| given wave | then pace | then seconds between dives | then divers at once | then most bolts |
|-----------:|-----------|----------------------------|--------------------:|----------------:|
|          1 | ~ 0.92    | ~ 2.5                      |                   1 |               2 |
|          6 | ~ 1.011   | ~ 2.261                    |                   1 |               3 |
|         12 | ~ 1.121   | ~ 1.974                    |                   2 |               4 |
|         18 | ~ 1.23    | ~ 1.687                    |                   2 |               5 |
|         24 | ~ 1.34    | ~ 1.4                      |                   3 |               7 |

### From the second wave a swirl shoots on its way in

| given wave | given               | when        | wait | then bolts |
|-----------:|---------------------|-------------|-----:|-----------:|
|          1 | ship cannot be hurt | swirl comes |    3 |          0 |
|          2 | ship cannot be hurt | swirl comes |    3 |          1 |
|          4 | ship cannot be hurt | swirl comes |    3 |          1 |

## The end

Losing the last ship is not the end of the trip, only of the one-coin prize.

## Second chance

As in [other arcade games](../../shared/second-chance.md), in this game's words:

- shares: second chance
  - where place is wave
  - where lose the game is given lives = 1; when bolt hits you
  - where full is 3

### Home on one coin is worth twenty thousand

- given wave = 24
- when clear the wave
- wait 3.4
- then home = yes
- then score = 20000

### Home on a second coin is still home

- given wave = 24
- given lives = 1
- when bolt hits you
- wait 1
- when press
- when clear the wave
- wait 3.4
- then home = yes
- then score = 0

## The eight stops

Each adds one idea.

### Each stop adds an idea, and the last has nearly all of them

| given stop | then rocks come | then gates come | then mirrored | then ring draws in | then dust |
|-----------:|-----------------|-----------------|---------------|--------------------|-----------|
|          1 | no              | no              | no            | no                 | no        |
|          2 | yes             | no              | no            | no                 | no        |
|          3 | no              | yes             | no            | no                 | no        |
|          4 | yes             | no              | yes           | no                 | no        |
|          5 | no              | yes             | no            | yes                | no        |
|          6 | yes             | no              | no            | no                 | yes       |
|          7 | no              | yes             | no            | no                 | no        |
|          8 | yes             | yes             | yes           | no                 | no        |

### Swirls come about three seconds apart, and on the last two stops two at a time

| given stop | then first swirl after | then seconds from first swirl to second | then seconds from second swirl to third |
|-----------:|------------------------|-----------------------------------------|-----------------------------------------|
|          1 | ~ 1.94                 | ~ 2.9                                   | ~ 2.9                                   |
|          2 | ~ 1.9                  | ~ 2.86                                  | ~ 2.86                                  |
|          3 | ~ 1.88                 | ~ 2.81                                  | ~ 2.81                                  |
|          4 | ~ 1.97                 | ~ 2.95                                  | ~ 2.95                                  |
|          5 | ~ 1.85                 | ~ 2.77                                  | ~ 2.77                                  |
|          6 | ~ 2                    | ~ 3                                     | ~ 3                                     |
|          7 | ~ 1.82                 | ~ 0.45                                  | ~ 5                                     |
|          8 | ~ 1.76                 | ~ 0.44                                  | ~ 4.85                                  |
