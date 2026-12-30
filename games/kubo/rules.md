# Kubo

Hop from cube to cube until the whole board is lit, wasting as few hops as you can, while dangers drop in,
follow you and put the lights out again.

Its stages are in [levels.md](levels.md).

- goal: score
- risk: lives
- over: game over
- cute: round, big heads, big eyes 0.5, soft colours 0.5

The board is a stair seen from a corner: a hop goes one row up or down and one column left or right, so the cubes a hop
apart touch at a corner on the maps. Rows and columns count from 1 at the map's top left.

| Word            | Means                                                                                                                                                        |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| hop ... = n     | that many hops that way, each to its end (a spring's throw and all)                                                                                          |
| tap ...         | one way alone, let go at once; "roll from up to left" is a moment of up, of both, of left                                                                    |
| given unlit = n | every cube is lit but n: the one down left of the hero, and the first of the rest, row by row                                                                |
| given die ...   | a die that is already there, on the cube that way from the hero; "coming" is one still showing where it will be. The same for shadow, moth, glitch and comet |
| when die comes  | a die sets out as it does by itself                                                                                                                          |
| due in          | seconds until the first comes                                                                                                                                |
| biting          | dangers that can catch a hero now                                                                                                                            |
| time            | seconds since the rule's first "when"                                                                                                                        |

## At the start

### A game starts with three lives on the first stage, the start cube dark

- then lives = 3
- then score = 0
- then stage = 1
- then row = 1
- then column = 7
- then lit = 0
- then stomp left = yes
- then playing = yes

## Hops

The way is the puzzle: a run of hops that each light a new cube pays up to four times as much.

### A hop takes a third of a second, rest and all

- when hop down left = 4
- then time ~ 1.35

### A hop goes one row and one column

- given row = 3
- given column = 7

| when           | then row | then column |
|----------------|---------:|------------:|
| hop up left    |        2 |           6 |
| hop up right   |        2 |           8 |
| hop down left  |        4 |           6 |
| hop down right |        4 |           8 |

### One way alone hops to the corner clockwise of it, for whoever has no corners to push

- given row = 3
- given column = 7

| when      | wait | then row | then column |
|-----------|-----:|---------:|------------:|
| tap up    |  0.4 |        2 |           8 |
| tap right |  0.4 |        4 |           8 |
| tap down  |  0.4 |        4 |           6 |
| tap left  |  0.4 |        2 |           6 |

### A second way a moment after the first makes one hop to the corner between them

- given row = 3
- given column = 7

| when                   | wait | then row | then column |
|------------------------|-----:|---------:|------------:|
| roll from up to left   |  0.8 |        2 |           6 |
| roll from left to down |  0.8 |        4 |           6 |
| roll from right to up  |  0.8 |        2 |           8 |

### A cube is lit by landing on it, and stays lit

- when hop down left
- then lit = 1
- when hop up right
- then lit = 2
- when hop down left
- then lit = 2

### A new cube pays ten, and more in a run of them: one more time for every four, up to four times

| given run | when          | then score |
|----------:|---------------|-----------:|
|         0 | hop down left |         10 |
|         3 | hop down left |         10 |
|         4 | hop down left |         20 |
|         8 | hop down left |         30 |
|        12 | hop down left |         40 |
|        30 | hop down left |         40 |

### A hop onto a lit cube pays nothing

- given row = 3
- given column = 7
- given unlit = 2
- when hop up left
- then score = 0

### A hop onto a lit cube ends the run

- given row = 3
- given column = 7
- given run = 8
- given unlit = 2
- when hop up left
- when hop down right
- when hop down left
- then score = 10

### Off the board the hero falls, and loses a life

- when hop up left
- then falling = yes
- then lives = 3
- wait 1.2
- then falling = no
- then lives = 2
- then row = 1

### A lost life leaves the board as it was

- when hop down left
- when hop up right
- when hop up left
- wait 1.2
- then lives = 2
- then lit = 2

### A lost life ends the run

- given run = 8
- when hop up left
- wait 1.2
- when hop down right
- then score = 10

## The cubes

Each kind of cube bends the way: lamps shorten it, cracked cubes close it, switches undo it, springs leap over it.

### A lamp lights the four cubes round it

- given stage = 2
- when hop down left
- when hop down right
- then lit = 2
- wait 0.2
- then lit = 5

### A lamp pays ten for each cube it lights, whatever the run

- given stage = 2
- given run = 8
- when hop down left
- when hop down right
- then score = 60
- wait 0.2
- then score = 90

### A lamp lit by a lamp passes the light on, a moment later

- given stage = 12
- when hop down left

| wait | then lit |
|-----:|---------:|
|    0 |        1 |
| 0.12 |        4 |
| 0.21 |        6 |
|  0.3 |        8 |

### A lamp works once

- given stage = 2
- given unlit = 2
- when hop down left
- when hop down right
- wait 0.2
- then lit = 27
- then score = 10

### A cracked cube holds the first time

- given stage = 3
- given row = 2
- given column = 4
- when hop down right
- when hop up right
- then cubes = 25

### A cracked cube is gone when it is left after the second landing

- given stage = 3
- given row = 2
- given column = 4
- when hop down right
- when hop up right
- when hop down left
- when hop up left
- then cubes = 24

### Where a cracked cube was the hero falls

- given stage = 3
- given row = 2
- given column = 4
- when hop down right
- when hop up right
- when hop down left
- when hop up left
- when hop down right
- then falling = yes

### A cracked cube the rest of the board hangs on holds

- given stage = 11
- given row = 4
- given column = 7
- when hop up right
- when hop down left
- when hop up right
- when hop down left
- when hop up right
- then cubes = 25
- then falling = no

### A switch turns the rest of its row off

- given stage = 4
- given unlit = 2
- when hop down left = 2
- then lit = 20
- then score = 10

### A spring throws the hero two cubes on, the same way

- given stage = 5
- when hop down left = 2
- then row = 5
- then column = 3
- then lit = 3
- then score = 30

### A spring can throw a hero off the board

- given stage = 5
- given row = 6
- given column = 6
- when hop up right
- then falling = yes

## The balloons

Two ways out of a corner, worth points to those who do not need them.

### A hop onto a balloon beside the board rides it, once

- given row = 5
- given column = 3
- when hop up left
- then riding = yes
- then balloons = 1

### A balloon takes the hero back to the start

- given row = 5
- given column = 3
- when hop up left
- wait 1.8
- then riding = no
- then row = 1
- then lit = 1
- then lives = 3

### A balloon can be taken once

- given row = 5
- given column = 3
- when hop up left
- wait 1.8
- given row = 5
- given column = 3
- when hop up left
- then falling = yes

### Nothing catches a hero on a balloon, nor just after

- given row = 5
- given column = 3
- when hop up left
- wait 1.75
- then grace ~ 0.8

### A shadow cannot bite a hero on a balloon

- given row = 5
- given column = 3
- given shadow down left
- when hop up left
- then biting = 0

### A shadow that lost its hero is gone in two and a half seconds

- given row = 5
- given column = 3
- given shadow down left
- when hop up left

| wait | then dangers |
|-----:|-------------:|
|  2.3 |            1 |
|  2.7 |            0 |

## Dangers

Every danger shows itself before it can hurt, and each asks for something else: look up, keep moving, guard the lit cubes,
keep away, get off the line.

### A die, a shadow or a glitch catches the hero who hops onto it

| given            |
|------------------|
| die down left    |
| shadow down left |
| glitch down left |

- when hop down left
- then caught = yes

### Being caught costs a life, and takes every danger away

| given            |
|------------------|
| die down left    |
| shadow down left |
| glitch down left |

- when hop down left
- wait 1.3
- then caught = no
- then lives = 2
- then row = 1
- then dangers = 0

### After a lost life nothing catches the hero for two seconds

- when hop up left
- wait 1.15
- then grace ~ 2
- given die down left
- when hop down left
- then caught = no

### A danger still showing itself is harmless, then bites

- given die coming down left
- when hop down left
- then caught = no
- wait 0.9
- then caught = yes

### A glitch does not bite a hero who stands where it shows

- given glitch coming down left
- when hop down left
- wait 1
- then caught = no
- then dangers = 0

## The die

### A die shows for a second, then drops onto one of the top two rows

- given grace = 9
- when die comes

| wait | then biting |
|-----:|------------:|
|  0.9 |           0 |
|  1.1 |           1 |

- then dangers = 1
- then danger row <= 2

### A die bounces down a row every three quarters of a second

- given row = 6
- given column = 2
- given die on the start

| wait | then danger row |
|-----:|----------------:|
|  0.7 |               1 |
|    1 |               2 |
|  1.8 |               3 |

### A die is gone after five bounces, or off the foot of the board

- given grace = 9
- when die comes
- wait 5.4
- then dangers = 1
- wait 1.2
- then dangers = 0

### A die bounces to either side, a WICKED one always to the nearest hero's, a CHILL one always to the other

| given  | given row | given column | then dice to your side in a hundred |
|--------|----------:|-------------:|------------------------------------:|
| chill  |         6 |            2 |                              0 to 0 |
| sharp  |         6 |            2 |                            40 to 60 |
| wicked |         6 |            2 |                          100 to 100 |

### CHILL dangers are as slow as a time round less, WICKED ones as fast as one more

| given  | given stage | then dangers speed |
|--------|------------:|--------------------|
| chill  |          14 | ~ 0.85             |
| wicked |          14 | ~ 1.15             |

## The shadow

### A shadow shows at the start for a second, four hops behind

- when hop down left = 4
- when shadow comes
- then danger row = 1
- wait 0.9
- then dangers = 1
- then biting = 0

### A shadow follows the hero's own hops

- when hop down left = 4
- when shadow comes

| wait | then caught |
|-----:|-------------|
|  3.5 | no          |
|  3.8 | yes         |

- then danger row >= 4

### There is no shadow before the hero has hopped four times

- when hop down left = 3
- when shadow comes
- then dangers = 0

## The moth

### A moth turns off a lit cube it lands on, every second and a half or so

- given row = 6
- given column = 2
- given unlit = 1
- given moth on the start
- wait 2
- then lit = 20
- wait 0.4
- then lit = 19

### A moth catches no one; a hero who lands on it shoos it for two hundred

- given moth down left
- when hop down left
- then caught = no
- then dangers = 0
- then score = 210

## The glitch

### A glitch shows two hops or more away, and bites after a second

- when glitch comes
- then danger hops away >= 2
- wait 0.9
- then biting = 0
- wait 0.2
- then biting = 1

### A glitch stays three and a half seconds

- when glitch comes
- wait 4.4
- then dangers = 1
- wait 0.2
- then dangers = 0

## The comet

### A comet shows its line for over a second, then streaks down it from the top row

- when comet comes
- wait 1.2
- then caught = no
- wait 0.3
- then caught = yes

### Whoever hops off a comet's line while it shows is left alone

- when comet comes
- when hop down left
- when hop down right
- wait 1.5
- then caught = no

### Whoever just stands at the start is found by comets alone

| given stage | then seconds you last standing still |
|------------:|--------------------------------------|
|           8 | ~ 60                                 |
|          11 | ~ 20                                 |
|          14 | ~ 17.6                               |

### A comet is over the board in about a second

- given row = 6
- given column = 6
- when comet comes
- wait 2.2
- then dangers = 1
- wait 0.3
- then dangers = 0
- then caught = no

## When dangers come

A stage starts calm and fills up, one kind at a time.

### Each danger of the stage comes when it is due

- given stage = 2
- given grace = 20
- wait 5.8
- then dangers = 0
- wait 0.4
- then dangers = 1

### Another comes as long after the last one is gone

- given stage = 2
- given grace = 60
- given row = 7
- given column = 2

| wait | then dangers |
|-----:|-------------:|
|  6.1 |            1 |
| 13.1 |            0 |
| 20.1 |            1 |

### After a lost life the next danger comes within four seconds

| given stage | when        | wait | then die due in |
|------------:|-------------|-----:|-----------------|
|           2 | hop up left | 1.12 | ~ 4             |
|           5 | hop up left | 1.12 | ~ 4             |
|          14 | hop up left | 1.12 | ~ 4             |

## The stomp

One way out of a tight spot on every stage, so when to use it matters.

### A stomp stuns what is a row and two columns away or nearer, for three seconds and a hundred points

| given             | when  | then score | then stunned |
|-------------------|-------|-----------:|-------------:|
| die down left     | stomp |        100 |            1 |
| shadow down left  | stomp |        100 |            1 |
| moth down left    | stomp |        100 |            1 |
| die two down left | stomp |          0 |            0 |

### A stunned danger does not bite

- given shadow down left
- when stomp
- wait 2
- when hop down left
- then caught = no
- wait 1
- then caught = yes

### A stomp shakes a glitch apart, and a comet pays it no heed

| given                  | when  | then dangers | then score |
|------------------------|-------|-------------:|-----------:|
| glitch down left       | stomp |            0 |        100 |
| comet coming down left | stomp |            1 |          0 |

### There is one stomp a stage

- when stomp
- then stomp left = no
- given die down left
- when stomp
- then score = 0

## The star

A prize far away: go for it, or keep the run?

### A star comes when a third of the cubes are lit, three hops away or more

| given unlit | wait | then star |
|------------:|-----:|-----------|
|          15 |  0.1 | no        |
|          14 |  0.1 | yes       |

### A star is far when it comes, and stays seven seconds

- given unlit = 14
- wait 0.1
- then star hops away >= 3
- wait 6.7
- then star = yes
- wait 0.4
- then star = no

### A second star comes when two thirds are lit, and no third

- given unlit = 7
- wait 7.3
- then star = yes
- wait 7.2
- then star = no

### A star pays five hundred

- given star down left
- when hop down left
- then score = 510
- then star = no

## The end of a stage

Quick, careful play that leaves the balloons alone pays best.

### The stage is cleared when every cube is lit

| given unlit | when          | then stage cleared |
|------------:|---------------|--------------------|
|           2 | hop down left | no                 |
|           1 | hop down left | yes                |

### Each balloon left pays 250, no life lost 1000, and every second under one a cube 20

- given unlit = 1

| given stage time | when          | then score |
|-----------------:|---------------|-----------:|
|               10 | hop down left |       1710 |
|               30 | hop down left |       1510 |

### A life lost on the stage costs the thousand

- when hop up left
- wait 1.2
- given unlit = 1
- given stage time = 30
- when hop down left
- then score = 510

### A stage waits for light still passing between lamps

- given stage = 12
- given unlit = 1
- when hop down left
- then stage cleared = no
- wait 0.15
- then stage cleared = yes

### The next stage comes after three and a half seconds

- given unlit = 1
- when hop down left

| wait | then stage |
|-----:|-----------:|
|  3.3 |          1 |
|  3.5 |          2 |

### A new stage is dark, and its stomp is back

- given unlit = 1
- when hop down left
- wait 3.5
- then lit = 0
- then stomp left = yes

### A new stage can be looked at for two seconds before it is played

- given unlit = 1
- when hop down left

| wait | then playing |
|-----:|--------------|
|  5.3 | no           |
|  5.6 | yes          |

### A press after a second and a half goes on to it

- given unlit = 1
- when hop down left
- wait 1.5
- when press
- then stage = 1
- wait 0.2
- when press
- then stage = 2

### A hop starts the stage early

- given unlit = 1
- when hop down left
- wait 3.5
- wait 0.4
- when hop down left
- then playing = yes
- then row = 2

### After the last stage they come again from the sixth, the dangers a little faster each time

| given stage | then cubes | then dangers speed |
|------------:|-----------:|--------------------|
|          14 |         36 | ~ 1                |
|          15 |         21 | ~ 1.15             |
|          16 |         28 | ~ 1.15             |
|          23 |         36 | ~ 1.15             |
|          24 |         21 | ~ 1.3              |
|          60 |         21 | ~ 1.9              |

## The bonus stage

A race against the clock, with nothing to lose.

### A bonus stage pays fifty more a cube, and five thousand for them all

- given stage = 6

| given unlit | when          | wait | then score |
|------------:|---------------|-----:|-----------:|
|           2 | hop down left |  0.2 |         60 |
|           1 | hop down left |  0.2 |       5060 |

### A bonus stage lasts fifteen seconds, lit or not

- given stage = 6
- wait 14.8
- then stage cleared = no
- wait 0.3
- then stage cleared = yes
- then score = 0

### A fall on a bonus stage costs no life

- given stage = 6
- when hop up left
- wait 1.2
- then lives = 3
- then falling = no

## Lives

Good play earns lives, and a lost game can be taken up where it ended.

### A life is won at ten thousand points

| given score | when          | then lives |
|------------:|---------------|-----------:|
|        9980 | hop down left |          3 |
|        9990 | hop down left |          4 |

## Second chance

As in [other arcade games](../../shared/second-chance.md), in this game's words:

- shares: second chance
  - where place is stage
  - where lose the game is given lives = 1; when hop up left; wait 1.1
  - where full is 3

### Going on finds the board as it was, and the hero at the top

- given lives = 1
- when hop down left
- when hop up right
- when hop up left
- wait 2.2
- when press
- then lit = 2
- then row = 1

## Two heroes

Two light one board together, each for their own points.

### A second hero joins at any time beside the start, with three lives

- when second press
- then second in = yes
- then second lives = 3
- then second row = 2
- then second column = 8
- then lives = 3

### Two heroes side by side pay each other a hundred, every four seconds at most

- when second press
- when hop down left
- then score = 110
- then second score = 100
- when hop up right
- when hop down left
- then score = 120
- then second score = 100

### Each hero is paid for the cubes they light

- when second press
- when second hops down right
- then second score = 10
- then score = 0

### One hero plays on while the other is out

- given lives = 1
- when second press
- when hop up left
- wait 1.2
- then playing = yes
- then continue offered = no
- when second hops down right
- then second row = 3
