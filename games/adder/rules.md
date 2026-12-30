# Adder

Vipers that never stop leave their bodies behind them in a pit; make the others run into one, slip through
the gaps, and be the last one in.

- goal: score
- toward: egg from you
- risk: lives
- over: game over
- cute: none
- tune turns a second: 0.4, 0.51, 0.65
- tune seconds between gaps: 1.5, 2.5, 4
- tune seconds to an egg: 1.2, 2.4, 4

Places are shares of the pit, across it (0 left, 1 right) and down it (0 top, 1 bottom). Lengths and speeds are shares
of its width. Headings are degrees clockwise from straight up.

| Word              | Means                                                                                                                                                                                        |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| you, second       | the vipers people steer; a rival is one that steers itself                                                                                                                                   |
| vipers            | how many the round started with                                                                                                                                                              |
| hit wall          | your viper runs into the pit's wall; "hit rival body", "hit own body", and "go through gap", of a gap in a rival's body, the same way. "rival hits ..." is the first rival that is still in. |
| meet head on      | you and that rival run into each other                                                                                                                                                       |
| aside             | how far to the side of your way the egg lies                                                                                                                                                 |
| seconds to an egg | from the round's start, or the last egg                                                                                                                                                      |

## At the start

### A game starts with you, three lives and one rival

- then lives = 3
- then score = 0
- then round = 1
- then people = 1
- then vipers = 2
- then you in = yes
- then rival in = yes

## Moving

There is no stopping and no way back: every second makes the pit smaller.

### A viper never stops, and crosses the pit in about five and a half seconds

- given you across = 0.2
- given you heading = 90
- wait 2
- then you across ~ 0.57
- then you heading = 90

### Left and right curve it, half a turn in a second, and it keeps its new way

- given you across = 0.5
- given you heading = 90

| when               | wait | then you heading |
|--------------------|-----:|------------------|
| steer left = 0.25  |  0.5 | ~ 44             |
| steer right = 0.25 |  0.5 | ~ 136            |

### The body stays where the viper has been, for the whole round

- given you across = 0.2
- given you heading = 90
- wait 2
- then body at start = yes

## Gaps

A body is a wall with doors in it, and going through one pays.

### Every two and a half seconds a body has a gap

- given you across = 0.1
- given you heading = 90
- wait 2.4
- then gaps in you = 0
- wait 0.5
- then gaps in you = 1
- then gap length ~ 0.043

### A gap lets a viper through, pays once, and stays open

- when go through gap
- then you in = yes
- then score = 50
- when go through gap again
- then you in = yes
- then score = 50

### A rival is paid for a gap too

- when rival goes through gap
- then rival in = yes
- then rival score = 50
- then score = 0

## Eggs

An egg lies in the open, away from every head: the first there has it.

### An egg comes when a round is two and a half seconds old, away from every head

- given you across = 0.1
- given you heading = 90
- wait 2.3
- then egg = no
- wait 0.7
- then egg = yes
- then egg from you >= 0.1

### An egg pays a hundred times the round, and each more in the round a hundred more

| given round | when    | then score | then egg | when    | then score |
|------------:|---------|-----------:|----------|---------|-----------:|
|           1 | eat egg |        100 | no       | eat egg |        300 |
|           3 | eat egg |        300 | no       | eat egg |        900 |

### An egg is eaten by a head that passes close by, not by one that passes wide

| given aside | when    | then egg |
|------------:|---------|----------|
|       0.022 | eat egg | no       |
|       0.035 | eat egg | yes      |

### Rivals come for the egg from the third round on, CHILL ones a round later, WICKED ones from the first

The egg lies ahead of it, to its right.

| given  | given round | when           | wait | then rival turned to the egg |
|--------|------------:|----------------|-----:|------------------------------|
| chill  |           3 | rival sees egg |  0.6 | no                           |
| chill  |           4 | rival sees egg |  0.6 | yes                          |
| sharp  |           2 | rival sees egg |  0.6 | no                           |
| sharp  |           3 | rival sees egg |  0.6 | yes                          |
| wicked |           1 | rival sees egg |  0.6 | yes                          |

## Going out

Making others run into you pays; running into them pays them.

### A wall or any body puts a viper out

| when           |
|----------------|
| hit wall       |
| hit own body   |
| hit rival body |

- then you in = no
- then lives = 2
- then score = 0

### A viper that runs into another body pays its owner a hundred

- given round = 2

| when           | then rival score |
|----------------|-----------------:|
| hit wall       |                0 |
| hit own body   |                0 |
| hit rival body |              100 |

### You are paid the same when a rival runs into you

- given round = 2

| when                 | then score |
|----------------------|-----------:|
| rival hits wall      |          0 |
| rival hits own body  |          0 |
| rival hits your body |        100 |

- then rivals in = 1
- then you in = yes

### Two heads that meet are both out, and both paid

- when meet head on
- then you in = no
- then rival in = no
- then score = 100
- then rival score = 100
- then lives = 2

### A viper that is out leaves its body

- given round = 2
- when rival hits wall
- then rival body stays = yes

### A person who outlasts a rival keeps the life

- given round = 2
- when rival hits wall
- when hit wall
- then you in = no
- then lives = 3

## Rounds

Every round has one more rival, until the pit is full.

### The last viper in wins the round

| given round | when            | then round over | then score |
|------------:|-----------------|-----------------|-----------:|
|           1 | rival hits wall | yes             |        250 |
|           3 | rival hits wall | no              |          0 |

### A round ends when the last person is out, however many rivals are left

- given round = 3
- when hit wall
- then rivals in = 3
- then round over = yes

### The next round starts two seconds after the last

- when rival hits wall

| wait | then round |
|-----:|-----------:|
|  1.9 |          1 |
|  2.1 |          2 |

### A round starts with an empty pit and one more rival, and keeps the points

- when go through gap
- when rival hits wall
- wait 2.1
- then vipers = 3
- then you in = yes
- then rivals in = 2
- then gaps = 0
- then score = 300

### Everyone starts apart, clear of the walls, and with room ahead

| given round |
|------------:|
|           1 |
|           6 |

- then nearest head >= 0.09
- then nearest wall >= 0.09
- wait 0.6
- then you in = yes

### A rival turns away from a wall

- given round = 3
- when rival faces wall
- wait 2
- then rival in = yes

### The first rounds' rivals see less far ahead

| given round | when             | when        | then rival from wall |
|------------:|------------------|-------------|---------------------:|
|           1 | rival faces wall | rival turns |        0.03 to 0.051 |
|           2 | rival faces wall | rival turns |       0.051 to 0.075 |
|           3 | rival faces wall | rival turns |        0.075 to 0.12 |

### The better the rivals see, the longer a round lasts for whoever steers no better than they do

| given  | given round | then seconds a round lasts among rivals |
|--------|------------:|----------------------------------------:|
| chill  |           2 |                              3.2 to 7.5 |
| sharp  |           1 |                              2.9 to 7.4 |
| sharp  |           2 |                              4.9 to 8.6 |
| sharp  |           3 |                             6.8 to 11.6 |
| wicked |           1 |                             7.3 to 13.5 |

### Whoever steers no better than the rivals wins no more and no fewer rounds than they do

| given round | then rounds won in a hundred among rivals |
|------------:|------------------------------------------:|
|           1 |                                  32 to 68 |
|           3 |                                  11 to 40 |
|           5 |                                   5 to 32 |

### CHILL rivals see as those a round before, WICKED ones as those two rounds on

| given  | given round | when             | when        | then rival from wall |
|--------|------------:|------------------|-------------|---------------------:|
| chill  |           2 | rival faces wall | rival turns |        0.03 to 0.051 |
| chill  |           3 | rival faces wall | rival turns |       0.051 to 0.075 |
| wicked |           1 | rival faces wall | rival turns |        0.075 to 0.12 |

## Two people

A friend can step in at any time, and neither has to wait for long.

### A second person takes the first rival's place at any time, with three lives

- when second press
- then people = 2
- then vipers = 2
- then second lives = 3
- then second in = yes
- then rivals in = 0

### If the first rival is out, the second person has its place from the next round

- given round = 2
- when rival hits wall
- when second press
- then second in = no
- when hit wall
- wait 2.1
- then people = 2
- then second in = yes

### Someone who joins between rounds starts with the next one

- when rival hits wall
- when second press
- then people = 1
- wait 2.2
- then people = 2
- then second lives = 3

### The second viper steers like the first

- when second press
- given second heading = 90
- when second steers right = 0.25
- then second heading ~ 136

### The round goes on while a person is in

- given round = 3
- when second press
- when hit wall
- then lives = 2
- then round over = no

### A person without lives sits out while the other plays on

- when second press
- given lives = 1
- when hit wall
- wait 2.1
- then game over = no
- then you in = no
- then second in = yes
- then vipers = 2

### Outlasting the other person pays as outlasting a rival does

- when second press
- when hit wall
- then second score = 250

## The end

The game lasts as long as someone has a life.

### The game is over when no person has a life left

- given lives = 1
- when hit wall
- then game over = yes

## Another game

As in [other arcade games](../../shared/another-game.md), in this game's words:

- shares: another game
  - where place is round
  - where lose the game is given lives = 1; when hit rival body
  - where full is 3

## Round by round

The pit fills up, and a gap is worth more the fuller it is.

### What each round brings

| given round | then vipers | when           | then score |
|------------:|------------:|----------------|-----------:|
|           1 |           2 | go through gap |         50 |
|           2 |           3 | go through gap |        100 |
|           3 |           4 | go through gap |        150 |
|           4 |           5 | go through gap |        200 |
|           5 |           6 | go through gap |        250 |
|           6 |           6 | go through gap |        300 |
|          12 |           6 | go through gap |        600 |
