# Serpent

Steer a snake that grows with every meal round a meadow, eating quickly for more points, without hitting a
wall, an obstacle or itself.

Its meadows are in [levels.md](levels.md).

- goal: score
- toward: food share away
- risk: lives
- over: game over
- cute: round 0.5, big eyes, soft colours
- tune quick steps: 16, 22, 28, 34
- tune mouse stays: 4, 6, 8, 10
- tune meals a level: 3, 5, 7

The board is made of cells, and the snake goes one cell a step. The board's size is each version's own; "share" is of
its width and height together.

| Word        | Means                                                                                 |
|-------------|---------------------------------------------------------------------------------------|
| eat         | the next step lands on food (so "eat = 3" is three meals in three steps)              |
| step        | that many steps straight on, or by the turns asked for, on a clear way                |
| wander      | that many steps round and round, meeting nothing                                      |
| multiple    | what the latest meal in a run of quick ones was multiplied by; 1 when there is no run |
| time        | seconds since the rule's first "when"                                                 |
| quick steps | how long a run of quick meals waits for the next                                      |
| mouse stays | seconds                                                                               |

## At the start

### A game starts with three lives, on level one, with a short snake going right

- then lives = 3
- then level = 1
- then score = 0
- then length = 4
- then direction = right
- then obstacles = 0

### The snake steps faster each level, down to a limit

| given level | when step | then time |
|------------:|----------:|-----------|
|           1 |         6 | ~ 1.08    |
|           2 |         6 | ~ 1.02    |
|           6 |         6 | ~ 0.78    |
|          11 |         6 | ~ 0.48    |
|          12 |         6 | ~ 0.42    |
|          20 |         6 | ~ 0.42    |

### CHILL steps as two levels before, WICKED as two levels on

| given  | given level | when step |    then time |
|--------|------------:|----------:|-------------:|
| chill  |          13 |         6 | 0.47 to 0.49 |
| chill  |          14 |         6 | 0.41 to 0.44 |
| wicked |           9 |         6 | 0.47 to 0.49 |
| wicked |          10 |         6 | 0.41 to 0.44 |

## Steering

Steering forgives quick hands: turns made faster than the snake steps are kept, and none can kill it outright.

### Two turns made within one step are both taken, one a step

- when turn = down
- when turn = left
- when step
- then direction = down
- when step
- then direction = left

### A third turn within one step is dropped

- when turn = down
- when turn = left
- when turn = up
- when step = 3
- then direction = left

### The snake never turns straight back, nor does a turn still waiting

- when turn = left
- when step
- then direction = right
- when turn = up
- when turn = down
- when step = 2
- then direction = up

## Meals

Eating is worth more the quicker it goes on, so a straight dash to the next meal beats a safe way round.

### A meal makes the snake one longer

| when eat | then length |
|---------:|------------:|
|        1 |           5 |
|        3 |           7 |

### A meal pays ten points for each level

| given level | when | then score |
|------------:|------|-----------:|
|           1 | eat  |         10 |
|           2 | eat  |         20 |
|           7 | eat  |         70 |

### Quick meals multiply, one more each, up to five times

| when eat | then multiple | then score |
|---------:|--------------:|-----------:|
|        1 |             1 |         10 |
|        2 |             2 |         30 |
|        3 |             3 |         60 |
|        4 |             4 |        100 |
|        5 |             5 |        150 |
|        6 |             5 |        250 |
|        7 |             5 |        350 |

### A run of quick meals is lost twenty-two steps after the last one

- when eat = 3

| when wander | then multiple |
|------------:|--------------:|
|          21 |             3 |
|          22 |             1 |

### Every fifth meal is a new level

| when eat | then level |
|---------:|-----------:|
|        4 |          1 |
|        5 |          2 |
|        9 |          2 |
|       10 |          3 |

## Obstacles

Every level changes the shape of the meadow, but never springs a trap on a moving snake.

### Whoever makes straight for each meal without looking has about eight on the open meadow, and half as many among obstacles

| given level | then meals of a snake that does not look |
|------------:|-----------------------------------------:|
|           1 |                                  6 to 13 |
|           2 |                               2.4 to 6.5 |
|           4 |                                   2 to 6 |
|           8 |                               2.5 to 6.5 |

### New obstacles can be seen before they can be hit

At level two six steps take a second, and eight 1.4.

- when eat = 5
- then obstacles solid = no
- when wander = 6
- then obstacles solid = no
- when wander = 2
- then obstacles solid = yes

### New obstacles leave the snake and its next three steps clear

| given level |
|------------:|
|           1 |
|           2 |
|           3 |
|           4 |
|           5 |

- when eat = 5
- then obstacles on the snake = 0
- then obstacles just ahead = 0

## The golden mouse

A prize worth five meals, far off and soon gone: is it worth the way?

### A golden mouse comes with the third meal of a level

| when eat | then mouse |
|---------:|------------|
|        2 | no         |
|        3 | yes        |
|        7 | yes        |
|        8 | yes        |

### The mouse comes a third of the board away

- when eat = 3
- then mouse share away >= 0.32

### The mouse stays six seconds

- given mouse = yes

| when wander | then mouse |
|------------:|------------|
|          32 | yes        |
|          35 | no         |

### The mouse pays fifty points for each level, and is no meal

| given level | when        | then score |
|------------:|-------------|-----------:|
|           1 | catch mouse |         50 |
|           4 | catch mouse |        200 |

- then length = 4
- then mouse = no

### The mouse runs from a head within five cells, a cell at a time

The head is three steps nearer when the mouse looks up.

| given mouse ahead | wait | then mouse hops |
|------------------:|-----:|----------------:|
|                 8 |  0.6 |               1 |
|                 9 |  0.6 |               0 |

### A CHILL mouse looks up later and sees three cells, a WICKED one sooner and seven

| given  | given mouse ahead | wait | then mouse hops |
|--------|------------------:|-----:|----------------:|
| chill  |                 6 | 0.75 |               1 |
| chill  |                 7 | 0.75 |               0 |
| wicked |                 9 | 0.45 |               1 |
| wicked |                10 | 0.45 |               0 |

## The shears

A long snake gets a chance to be shorter, and so to live longer.

### Shears come with the first meal of every second level, for a snake of twenty-five or more

| given level | given length | when | then shears |
|------------:|-------------:|------|-------------|
|           1 |           25 | eat  | no          |
|           2 |           24 | eat  | no          |
|           2 |           25 | eat  | yes         |
|           3 |           25 | eat  | no          |
|           4 |           25 | eat  | yes         |

### Only a level's first meal brings the shears

- given level = 2
- given length = 24
- when eat = 2
- then shears = no

### The shears cut four from the tail but leave three, and pay nothing

| given length | when         | then length |
|-------------:|--------------|------------:|
|           30 | catch shears |          26 |
|            6 | catch shears |           3 |
|            4 | catch shears |           3 |

- then score = 0
- then shears = no

### The shears stay seven seconds

- given shears = yes

| when wander | then shears |
|------------:|-------------|
|          37 | yes         |
|          40 | no          |

## Crashing

A crash costs a life and the run of meals, not what has been won.

### Wall, body and obstacle each cost a life

- given level = 3

| when         |
|--------------|
| hit wall     |
| hit body     |
| hit obstacle |

- then lives = 2
- then playing = no

### After a crash the snake starts again, short and going right

- given length = 12
- when hit wall
- wait 1.6
- then playing = yes
- then length = 4
- then direction = right

### The cell the tail is leaving is safe

- when step onto the tail
- then lives = 3
- then playing = yes

### A crash keeps score, level and the count of meals

- when eat = 4
- when hit wall
- wait 1.6
- then score = 100
- then level = 1
- when eat
- then level = 2

### A crash ends the run of quick meals and takes mouse and shears away

- given mouse = yes
- given shears = yes
- when eat = 2
- when hit wall
- wait 1.6
- then multiple = 1
- then mouse = no
- then shears = no

## Another game

As in [other arcade games](../../shared/another-game.md), in this game's words:

- shares: another game
  - where place is level
  - where lose the game is given lives = 1; when hit wall
  - where full is 3
  - where press is press start
