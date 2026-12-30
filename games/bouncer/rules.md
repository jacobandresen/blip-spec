# Bouncer

Keep a ball up with a bat until it has broken every brick of the wall, catching the prizes that fall and
breaking many bricks in one flight for more points.

Its walls are in [levels.md](levels.md).

- goal: score
- risk: lives
- cute: gentle

The wall has room for ten bricks across and six down.

Places are shares of the field: across it (0 left, 1 right) and down it (0 top, 1 bottom). Speeds are shares of its
width a second; the field is a sixteenth higher than it is wide.

| Word            | Means                                                                                         |
|-----------------|-----------------------------------------------------------------------------------------------|
| ball angle      | degrees off straight up or straight down, whichever way it goes; more than 0 leans right      |
| pace            | the speed the ball leaves the bat or a brick with; it may gain on that in flight              |
| land at = p     | the ball falls straight onto the bat, p of half its width right of the middle                 |
| meet = way      | it falls straight onto the middle of a bat going that way; "meet dashing", of one that dashes |
| strike row = n  | the ball breaks a plain brick of row n, 1 being the top one                                   |
| break = n       | it breaks n plain bricks of the bottom rows, without touching the bat                         |
| full wall = yes | every brick stands, and none is steel or a bomb                                               |
| lose ball       | a ball falls past the bat, once one is in play                                                |
| aside           | how far beside the middle of the bat a prize falls                                            |

## At the start

### A game starts with three lives and a full wall, the ball waiting on a bat in the middle

- then lives = 3
- then level = 1
- then score = 0
- then bricks = 60
- then bat at ~ 0.5
- then bat width ~ 0.167
- wait 3
- then waiting = yes

### A press serves the ball up and well to one side

- when press
- then waiting = no
- then ball rising = yes
- then ball lean = 34 to 44
- then ball speed ~ 0.5

## The bat

The bat reaches every ball that is seen in time, and a dash saves the ones that were not.

### The bat crosses the field in under two seconds and stops at the walls

- when bat left = 0.5
- then bat at ~ 0.208
- when bat right = 0.5
- then bat at ~ 0.5
- when bat right = 2
- then bat at ~ 0.917

### The waiting ball goes with the bat

- when bat left = 0.5
- then ball across ~ 0.208

### Two quick taps the same way dash, nearly twice as fast and easing off

- when dash right = 0.35
- then bat at = 0.77 to 0.84

### Two slow taps do not dash

- when slow taps right = 0.35
- then bat at <= 0.74

## Off the bat and the walls

The player aims: where and how the bat meets the ball decides where it goes.

### Where the ball lands on a still bat aims it

| when land at | then ball angle |
|-------------:|-----------------|
|           -1 | ~ -66           |
|         -0.5 | ~ -33           |
|          0.5 | ~ 33            |
|            1 | ~ 66            |

- then ball rising = yes
- then curving = none

### A ball that only touches the edge of the bat comes back, and one further out is lost

| when fall past | then ball rising |
|---------------:|------------------|
|            1.1 | yes              |
|           -1.1 | yes              |
|            1.3 | no               |
|           -1.3 | no               |

### The middle of a still bat sends the ball straight up, at its pace

- when land at = 0
- then ball lean <= 3
- then ball speed ~ 0.5

### A moving bat drags the ball along and makes it curve that way

| when meet | then ball angle | then curving | wait | then ball angle |
|-----------|-----------------|--------------|-----:|-----------------|
| right     | ~ 12            | right        |  0.7 | ~ 24.6          |
| left      | ~ -12           | left         |  0.7 | ~ -24.6         |

### The side walls turn the ball round

| given ball at | given ball height | given ball angle | wait | then ball angle |
|--------------:|------------------:|-----------------:|-----:|-----------------|
|           0.9 |               0.6 |               45 |  0.4 | ~ -41           |
|           0.1 |               0.6 |              -45 |  0.4 | ~ 41            |

- then ball rising = yes

### The top turns the ball down

- given bricks = 1
- given ball at = 0.8
- given ball height = 0.1
- given ball angle = 10
- wait 0.4
- then ball rising = no

### A ball in flight steepens and gains speed

- given ball at = 0.2
- given ball height = 0.85
- given ball angle = 60
- wait 0.8
- then ball angle ~ 50
- then ball speed ~ 0.57

## Bricks

Many bricks in one flight pay most, so it is worth sending the ball in behind the wall.

### A higher row pays more, and each level as much again

| given level | given full wall | when strike row | then score |
|------------:|-----------------|----------------:|-----------:|
|           1 | yes             |               1 |         60 |
|           1 | yes             |               2 |         50 |
|           1 | yes             |               3 |         40 |
|           1 | yes             |               4 |         30 |
|           1 | yes             |               5 |         20 |
|           1 | yes             |               6 |         10 |
|           3 | yes             |               6 |         30 |

- then bricks = 59

### Bricks broken before the ball is back on the bat multiply, up to five times

| when break | then score |
|-----------:|-----------:|
|          1 |         10 |
|          2 |         30 |
|          3 |         60 |
|          4 |        100 |
|          5 |        150 |
|          6 |        200 |

### The run ends when the ball is back on the bat

- when break = 3
- when land at = 0
- when break
- then score = 70

### The bell behind the wall pays for each ring, and more for each one before the ball is back, up to five times

| given level | when ring bell | then score |
|------------:|---------------:|-----------:|
|           1 |              1 |        250 |
|           1 |              2 |        750 |
|           1 |              6 |       5000 |
|           2 |              1 |        500 |

### The bell's count ends when the ball is back on the bat

- when ring bell = 2
- when land at = 0
- when ring bell
- then score = 1000

### A brick turns the ball back

- when strike row = 6
- then ball rising = no

### Every brick quickens the ball, up to a limit

| when break | then pace |
|-----------:|-----------|
|          0 | ~ 0.5     |
|          1 | ~ 0.515   |
|         10 | ~ 0.646   |
|         25 | ~ 0.865   |
|         30 | ~ 0.875   |

### Breaking every brick brings the next level after a pause

| given level | given bricks | when  | then level | wait | then level |
|------------:|-------------:|-------|-----------:|-----:|-----------:|
|           1 |            1 | break |          1 |  1.6 |          2 |
|           3 |            1 | break |          3 |  1.6 |          4 |

### A bat that is always there breaks the first wall in a little over a minute, and later ones, with their bombs, sooner

| given level | then seconds a wall stands |
|------------:|---------------------------:|
|           1 |                   55 to 95 |
|           2 |                   38 to 62 |
|           4 |                   40 to 70 |
|           8 |                   36 to 60 |

### The ball is the opponent: the better its AI, the quicker it starts and the faster it gets

| given  | then pace | when break | then pace |
|--------|-----------|-----------:|-----------|
| chill  | ~ 0.4375  |         40 | ~ 0.75    |
| sharp  | ~ 0.5     |         40 | ~ 0.875   |
| wicked | ~ 0.5625  |         40 | ~ 0.969   |

### A level starts with a new wall, the ball waiting at the first pace

- given bricks = 1
- when break
- wait 1.6
- then bricks > 0
- then waiting = yes
- then pace ~ 0.5

### Steel takes two hits, and pays only when it breaks

- given full wall = yes
- when strike steel
- then bricks = 60
- then score = 0
- then ball rising = no
- when strike steel again
- then bricks = 59
- then score = 10

### A bomb takes the eight bricks round it along, and sets off a bomb among them

- given full wall = yes

| given bombs side by side | when        | then bricks |
|-------------------------:|-------------|------------:|
|                        1 | strike bomb |          51 |
|                        2 | strike bomb |          48 |

### A ball that breaks nothing for five seconds bends toward the nearest brick as it rises

The last brick is in the middle of the top row.

- given bricks = 1
- given ball at = 0.2
- given ball height = 0.9
- given ball angle = -20

| given time without a brick | wait | then ball angle | then ball angle |
|---------------------------:|-----:|-----------------|-----------------|
|                        4.4 |  0.5 | < -5            | > -30           |
|                          5 |  0.5 | < 45            | > 0             |

## What falls out

Prizes tempt the bat away from under the ball.

### A prize falls slowly enough to be reached

- given prize height = 0.2
- wait 1
- then prize height ~ 0.434

### About three bricks in ten let something fall

- when break all = 60
- then prizes let fall = 6 to 32

### The bat catches a prize with any part of it, and none that falls beside it

| given aside | when       | then bat width |
|------------:|------------|----------------|
|       0.105 | catch wide | ~ 0.27         |
|       0.125 | catch wide | ~ 0.167        |

### A wide or a narrow bat lasts eight seconds

- when catch wide
- then bat width ~ 0.27
- when catch narrow
- then bat width ~ 0.096
- wait 7.8
- then bat width ~ 0.096
- wait 0.4
- then bat width ~ 0.167

### A slow ball goes at six tenths of its pace for eight seconds

- when catch slow
- when land at = 0
- then ball speed ~ 0.3
- wait 8.2
- when land at = 0
- then ball speed ~ 0.5

### A life that falls out is one life more

- when catch life
- then lives = 4

### A multi makes three balls, never more

- when catch multi
- then balls = 3
- when catch multi
- then balls = 3

### Of several balls only the last one lost costs a life

- given level = 2
- when catch multi
- when lose ball
- when lose ball
- then balls = 1
- then lives = 3
- when lose ball
- then lives = 2

### Fire goes through plain bricks, but not through steel

- given full wall = yes
- when catch fire
- when strike row = 6
- then ball rising = yes
- when strike steel
- then bricks = 59
- then ball rising = no

### Fire lasts five seconds

- given full wall = yes
- when catch fire

| wait | when strike row | then ball rising |
|-----:|----------------:|------------------|
|  4.8 |               6 | yes              |
|  5.1 |               6 | no               |

### A ball met by a dashing bat breaks steel at one blow

- given full wall = yes
- when meet dashing
- when strike steel
- then bricks = 59
- then ball rising = no

### A ball met by a dashing bat goes through one plain brick and bounces off the next

- given full wall = yes
- when meet dashing
- when strike row = 6
- then ball rising = yes
- when strike row = 6
- then ball rising = no

## Losing the ball

The first level forgives; later a lost ball costs, but the wall stays as it was.

### On level one a ball lost within ten seconds is given back

- when lose ball
- then lives = 3
- then waiting = yes

### A ball is given back once a life, and twice a game

- when lose ball
- when lose ball
- then lives = 2
- when lose ball
- then lives = 2
- when lose ball
- when lose ball
- then lives = 0

### Later in the ball's life, or on a later level, it is not given back

| given level | given ball's time in play |
|------------:|--------------------------:|
|           1 |                        11 |
|           2 |                         0 |

- when lose ball
- then lives = 2

### A lost life puts the bat back, at its own width

- given level = 2
- when catch wide
- when bat left = 0.3
- when lose ball
- wait 1.3
- then waiting = yes
- then bat at ~ 0.5
- then bat width ~ 0.167

### A lost life eases the pace, and leaves the wall as it was

- given level = 2
- given full wall = yes

| when break | when      | wait | then pace | then bricks |
|-----------:|-----------|-----:|-----------|------------:|
|          1 | lose ball |  1.3 | ~ 0.5     |          59 |
|         20 | lose ball |  1.3 | ~ 0.667   |          40 |

## Second chance

As in [other arcade games](../../shared/second-chance.md), in this game's words:

- shares: second chance
  - where place is level
  - where lose the game is given lives = 1; given ball's time in play = 11; when lose ball
  - where full is 3

### Going on finds the wall as it was

- given level = 2
- given full wall = yes
- given lives = 1
- when break = 2
- when lose ball
- wait 1
- when press
- then bricks = 58
