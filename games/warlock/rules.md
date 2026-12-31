# Warlock

A young wizard goes down through a rival's tower, chamber by chamber, shooting monsters along the corridors and
casting a light that shows what hides, cleans the cursed stones and opens the way down.

Its chambers are in [levels.md](levels.md).

- goal: score
- toward: what is left to do, share away
- risk: lives
- over: game over
- cute: none

A chamber is fifteen tiles wide and thirteen high. Lengths are tiles, speeds tiles a second.

Without monsters of its own a rule plays in the first chamber with nobody home, and a monster put there stands still
unless the rule says it roams, or that the chamber's own monsters are home. The wizard starts in the top left corner and looks right.

| Word     | Means                                                                               |
|----------|-------------------------------------------------------------------------------------|
| reveal   | the light: it shows wraiths, cleans a stone beside the wizard, and calls the hounds |
| way down | the stairs out of the chamber                                                       |
| wards    | what the Warlock must lose before he falls                                          |

## At the start

### A game starts in the first chamber with three lives

- then chamber = 1
- then lives = 3
- then score = 0
- then wizards = 1

## Walking

Quick feet on a grid: one tile at a time, and always somewhere to stop.

### The wizard walks over eight tiles a second

- when right = 1
- then went ~ 8.6

### A wall stops the wizard, and so does a monster, which hurts only when it comes to the wizard

| given imp ahead | when right | then went |
|----------------:|-----------:|----------:|
|               1 |          1 |         0 |
|               4 |          1 |         3 |

- then lives = 3

### A chamber waits a moment before it begins

- given just entered
- when right = 0.9
- then went = 0
- wait 0.3
- when right = 0.5
- then went > 0

## The bolt

It flies straight down the corridor and stops at the first thing it meets.

### A bolt crosses the chamber in less than a second and ends at the wall

- when bolt
- wait 0.4
- then bolts = 1
- wait 0.5
- then bolts = 0

### A held bolt goes again six times a second

- given facing a wall
- when hold bolt = 1
- then bolts cast ~ 6

### There are never more than three bolts in the air

| when bolt | then bolts |
|----------:|-----------:|
|         2 |          2 |
|         3 |          3 |
|         5 |          3 |

### Every monster falls to one bolt, and the harder ones pay more

| given              | when | wait | then score |
|--------------------|------|-----:|-----------:|
| imp ahead = 4      | bolt |  0.4 |        100 |
| wraith ahead = 4   | bolt |  0.4 |        200 |
| hound ahead = 4    | bolt |  0.4 |        250 |
| gargoyle ahead = 4 | bolt |  0.4 |        300 |

- then monsters = 0

### A bolt cast just after a reveal is a lance: it goes through every monster in line, and each pays double the last

- given imps in line = 3
- when reveal

| wait | when | wait | then monsters | then score |
|-----:|------|-----:|--------------:|-----------:|
|  0.6 | bolt |  0.8 |             0 |        700 |
|  1.0 | bolt |  0.8 |             2 |        100 |

## The reveal

One spell that does three things, so casting it is always a choice.

### The next reveal can be cast after two and a half seconds

- when reveal
- wait 2.3
- when reveal
- then reveals = 1
- wait 0.2
- when reveal
- then reveals = 2

### A reveal shows every wraith for three and a half seconds

- given wraith ahead = 8
- when reveal
- then wraith shows = yes
- wait 3.2
- then wraith shows = yes
- wait 0.6
- then wraith shows = no

### Beside a cursed stone the game shows what to press, and the reveal cleans it

| given tiles from the stone | then what to press shows | when   | then stones left | then score |
|---------------------------:|--------------------------|--------|-----------------:|-----------:|
|                          1 | yes                      | reveal |                0 |        150 |
|                          2 | no                       | reveal |                1 |          0 |

### A reveal calls the hounds to where it was cast, and there they stay

- given roaming hound
- when reveal
- when down = 0.6
- wait 2
- then hound is where the light was = yes
- wait 1
- then hound is where the light was = yes

## The monsters

Each one asks for something else: aim, light, patience, or an eye on the corridor.

### Monsters on patrol go straight on, each at its own pace

| given            | wait | then monster went |
|------------------|-----:|------------------:|
| roaming imp      |  3.1 |                 6 |
| roaming wraith   |  3.1 |                 7 |
| roaming hound    |  3.1 |                 5 |
| roaming gargoyle |  3.1 |                 0 |

### Monsters set out away from the wizard, and none is ever there in the first two and a half seconds of a chamber

- given wicked

| given chamber |
|--------------:|
|             1 |
|             2 |
|             3 |
|             4 |
|             5 |
|             8 |
|             9 |
|            10 |
|            11 |
|            17 |

- then seconds until the first is found, of many >= 2.5

### CHILL monsters take a quarter longer over a step

| given  | given       | wait | then monster went |
|--------|-------------|-----:|------------------:|
| chill  | roaming imp |  2.8 |                 4 |
| sharp  | roaming imp |  2.8 |                 5 |
| wicked | roaming imp |  2.8 |                 5 |

### Whoever just stands there is found, and sooner by WICKED monsters: every other wall turns them toward the wizard

| given  | given chamber | then seconds you last standing still |
|--------|--------------:|-------------------------------------:|
| sharp  |             1 |                             12 to 16 |
| sharp  |             2 |                           11.5 to 16 |
| sharp  |             4 |                            9.5 to 12 |
| sharp  |            10 |                              7 to 10 |
| wicked |             1 |                            8.3 to 11 |
| wicked |             2 |                             7 to 9.5 |
| wicked |             3 |                             14 to 40 |
| wicked |             5 |                             17 to 33 |
| wicked |             8 |                             5.8 to 8 |

### No monster steps where another stands, nor begins there

| given chamber |
|--------------:|
|             1 |
|             4 |
|             7 |
|            10 |

- then monsters that step where another stands = 0

### The last monsters left are quicker

- given roaming imp

| given monsters at first | wait | then monster went |
|------------------------:|-----:|------------------:|
|                       1 |  3.1 |                 6 |
|                       4 |  3.1 |                 7 |

### A hound that is called runs twice as fast

- given roaming hound

| when          | wait | then monster speed |
|---------------|-----:|--------------------|
| reveal        |  1.1 | ~ 3.85             |
| wait a moment |  1.1 | ~ 1.82             |

### A wraith only flickers into sight, a fifth of a second in every one and a fifth

- given wraith ahead = 8
- wait 0.9
- then wraith shows = no
- wait 0.2
- then wraith shows = yes
- wait 0.2
- then wraith shows = no

### A cleaned stone shows every wraith within two tiles of it

| given stone is clean | given wraith tiles from the stone | wait | then wraith shows |
|----------------------|----------------------------------:|-----:|-------------------|
| yes                  |                                 2 |  0.5 | yes               |
| yes                  |                                 3 |  0.5 | no                |
| no                   |                                 2 |  0.5 | no                |

### A wraith close to the wizard stands in sight for a moment, and then it pounces

- given wraith closing in = 2
- wait 0.5
- then wraith shows = yes
- then lives = 3
- wait 0.3
- then lives = 2

### A gargoyle raises its wings for almost a second before a fireball

- given waking gargoyle
- wait 0.8
- then wings are up = yes
- then fireballs cast = 0
- wait 0.2
- then fireballs cast = 1

### A gargoyle's fireballs are four seconds apart

- given waking gargoyle

| wait | then fireballs cast |
|-----:|--------------------:|
|    1 |                   1 |
|  4.8 |                   1 |
|  5.2 |                   2 |

### A gargoyle's fireball goes up if it can, or else down, or else to the side

| given                         | wait | then fireball goes |
|-------------------------------|-----:|--------------------|
| waking gargoyle               |    1 | up                 |
| waking gargoyle under a wall  |    1 | down               |
| waking gargoyle between walls |    1 | left               |

### A fireball flies on until it meets a wall, at less than half a bolt's speed

- given fireball at the far end
- when down = 0.3
- wait 0.6
- then fireballs = 1
- wait 0.7
- then fireballs = 0

## Potions

Some monsters had something in their pockets.

### About one monster in six leaves a potion: half of them gold, most others haste, a few a life

- when slay many
- then potions in a hundred ~ 18
- then gold in ten ~ 5
- then haste in ten ~ 4
- then lives in ten ~ 1

### Gold is worth five hundred points

- when drink gold
- then score = 500

### Haste makes the wizard half as fast again, for six seconds

- when drink haste

| wait | when right | then went |
|-----:|-----------:|-----------|
|    0 |        0.8 | ~ 10      |
|  6.1 |        0.8 | ~ 7       |

### A life is one more, up to six

| given lives | when       | then lives |
|------------:|------------|-----------:|
|           3 | drink life |          4 |
|           5 | drink life |          6 |
|           6 | drink life |          6 |

### A potion left lying is gone after nine seconds

- given potion ahead = 6
- wait 8.9
- then potions = 1
- wait 0.2
- then potions = 0

## The way down

Clean the stones, slay the monsters, and go. No manual is needed: what is done flies there as a light, and the number on the bars
goes down.

### The way down says how much is left to do, and opens when every stone is clean and every monster slain

| when              | then the way down says | then way down is open |
|-------------------|-----------------------:|-----------------------|
| clean the stones  |                      2 | no                    |
| slay the monsters |                      1 | no                    |
| do both           |                      0 | yes                   |

### A wisp shows what to do next: the stones, then the monsters, then the way down

- given its monsters are home

| when              | wait | then wisp at a stone | then wisp at a monster | then wisp at the way down |
|-------------------|-----:|----------------------|------------------------|---------------------------|
| wait a moment     |    2 | yes                  | no                     | no                        |
| clean the stones  |    2 | no                   | yes                    | no                        |
| do both           |    2 | no                   | no                     | yes                       |

### It comes at once in the first chamber, later when nothing has got done for ten seconds, and goes when something has

| given chamber | wait | then wisp |
|--------------:|-----:|-----------|
|             1 |    2 | yes       |
|             2 |    9 | no        |
|             2 |   11 | yes       |

- when clean the stones
- then wisp = no

### Leaving pays a thousand, if no life was lost in the chamber

| given fell here | when             | when              | given score | when    | then score |
|-----------------|------------------|-------------------|------------:|---------|-----------:|
| no              | clean the stones | slay the monsters |           0 | go down |       1000 |
| yes             | clean the stones | slay the monsters |           0 | go down |          0 |

- then chamber = 2

### From the second chamber the last monster brings a dragon whelp, but never in the sanctum

| given chamber | when              | then whelp |
|--------------:|-------------------|------------|
|             1 | slay the monsters | no         |
|             2 | slay the monsters | yes        |
|             5 | slay the monsters | yes        |
|             6 | slay the monsters | no         |
|             7 | slay the monsters | yes        |
|            12 | slay the monsters | no         |

### The whelp flies off after seven seconds, with its prize

- given chamber = 2
- when do both

| wait | then whelp |
|-----:|------------|
|  6.8 | yes        |
|  7.2 | no         |

- then next chamber pays double = no

### The whelp keeps the way down shut

- given chamber = 2
- when do both

| wait | then way down is open |
|-----:|-----------------------|
|  6.8 | no                    |
|  7.2 | yes                   |

### The whelp flits about six tiles a second

- given chamber = 2
- when slay the monsters
- wait 4.2
- then whelp steps ~ 22

### Striking the whelp pays a thousand, and opens the way down

- given chamber = 2
- when do both
- given score = 0
- when strike the whelp
- then score = 1000
- then way down is open = yes

### After a struck whelp everything in the next chamber pays double

- given chamber = 2
- when do both
- when strike the whelp
- when go down
- given score = 0
- given imp ahead = 2
- when bolt
- wait 0.4
- then score = 200

### Only one chamber pays double

- given chamber = 2
- when do both
- when strike the whelp
- when go down
- when do both
- wait 7.2
- when go down
- then chamber pays double = no

## Gates

A marked tile at one end of the chamber is a door to its twin at the other.

### Stepping on a gate takes the wizard to its twin, unless somebody stands there

- given chamber = 4

| given monster at the far gate | when             | then at the far gate |
|-------------------------------|------------------|----------------------|
| no                            | step on the gate | yes                  |
| yes                           | step on the gate | no                   |

### A used pair stays shut for three seconds, and nobody can step on it

- given chamber = 4
- when step on the gate
- wait 2.7
- then gate is open = no
- when step on the gate
- then at the far gate = no
- wait 0.3
- then gate is open = yes

## The Warlock

He keeps to a rhythm: appear, aim, cast, linger. Only lingering can he be hurt.

### The Warlock appears, aims and casts his fire in under two seconds

- given chamber = 6

| wait | then fireballs cast | then he lingers |
|-----:|--------------------:|-----------------|
|  1.7 |                   0 | no              |
|  1.9 |                   1 | yes             |

### He casts along the row or the column, whichever the wizard is further away on

- given chamber = 6

| given wizard at column | given wizard at row | wait | then fireball goes |
|-----------------------:|--------------------:|-----:|--------------------|
|                      1 |                   1 |  1.9 | left               |
|                     13 |                   1 |  1.9 | right              |
|                      7 |                   9 |  1.9 | down               |

### His fire keeps to the way he aimed: whoever stays there is hit, and there is time to step aside

- given chamber = 6
- given wizard at column = 7
- given wizard at row = 3
- wait 1.2

| when                | wait | then lives |
|---------------------|-----:|-----------:|
| wait a moment = 0.4 |  1.5 |          2 |
| right = 0.4         |  1.5 |          3 |

### The Warlock lingers for a second, and moves on to the next circle

- given chamber = 6
- given wizard at row = 10

| wait | then circle |
|-----:|------------:|
|  2.7 |           1 |
|  3.1 |           2 |

### A bolt breaks a ward while he lingers, and flies through him at any other time

- given chamber = 6

| given he lingers | when        | then wards | then score |
|------------------|-------------|-----------:|-----------:|
| yes              | bolt at him |          3 |        500 |
| no               | bolt at him |          4 |          0 |

### A broken ward seals its circle, and he never comes back to it

- given chamber = 6

| when break wards | then circle | then circles sealed | wait | then circle |
|-----------------:|------------:|--------------------:|-----:|------------:|
|                1 |           2 |                   1 |  3.2 |           3 |
|                2 |           3 |                   2 |  3.2 |           4 |
|                3 |           4 |                   3 |  3.2 |           4 |

### The Warlock falls with his fourth ward, and then the way down can open

- given chamber = 6
- when do both
- when break wards = 3
- then way down is open = no
- when break wards = 1
- then way down is open = yes

## The spell circle

After the sanctum, a quiet game of memory.

### Out of the sanctum the way leads to the spell circle

- given chamber = 6
- when break wards = 4
- when do both
- when go down
- then in the spell circle = yes

### Five stones light up one by one, in under four seconds

- given the spell circle

| wait | then stones are showing |
|-----:|-------------------------|
|  3.4 | yes                     |
|  3.8 | no                      |

### There are twenty seconds to touch the stones in that order, and then the next chamber

- given the spell circle

| wait | then in the spell circle | wait | then chamber |
|-----:|--------------------------|-----:|--------------|
| 23.2 | yes                      |  0.1 | >= 6         |
| 23.8 | no                       |  0.1 | >= 7         |

### Every right stone pays a hundred more than the last, and the fifth ends it

- given the spell circle

| when touch right stones | then score | then in the spell circle |
|------------------------:|-----------:|--------------------------|
|                       1 |        100 | yes                      |
|                       4 |       1000 | yes                      |
|                       5 |       1500 | no                       |

### One wrong stone ends it at once

- given the spell circle
- when touch right stones = 2
- when touch wrong stone
- then score = 300
- then in the spell circle = no
- then chamber = 7

## Getting hurt

### A monster's touch and a fireball each cost a life

| when           |
|----------------|
| touch imp      |
| touch wraith   |
| touch hound    |
| touch gargoyle |
| touch fireball |

- then lives = 2

### The wizard is back at the start after two seconds

- when right = 0.5
- when touch imp
- wait 1.9
- then wizard is down = yes
- wait 0.2
- then wizard is down = no
- then went = 0

### The wizard back at the start is safe for two more seconds

- when touch imp

| wait | when      | then lives |
|-----:|-----------|-----------:|
|  3.7 | touch imp |          2 |
|  4.1 | touch imp |          1 |

### A monster that waits at the start is sent elsewhere

- when right = 0.5
- when touch imp
- given imp at the start
- wait 2.1
- then monsters at the start = 0
- then monsters = 1

## Second chance

As in [other arcade games](../../shared/second-chance.md), in this game's words:

- shares: second chance
  - where place is chamber
  - where lose the game is given lives = 1; when touch imp
  - where full is 3
  - where press is bolt

## Two wizards

### A second wizard may join at any time, with three lives of their own

- given lives = 2
- when second wizard joins
- then wizards = 2
- then second lives = 3
- then lives = 2

### Their bolts do not hurt each other

- when second wizard joins
- given second wizard ahead = 3
- given imp ahead = 6
- when bolt
- wait 0.6
- then second lives = 3
- then monsters = 0

### A wizard out of lives comes back with one when the other clears the chamber

- when second wizard joins
- given second lives = 0
- then wizards = 1
- when do both
- when go down
- then wizards = 2
- then second lives = 1

## The chambers

Six, each with a lesson of its own. Then they come again, mirrored, with more imps.

### After the sixth the chambers come mirrored, and after the twelfth as they were

| given chamber | then mirrored |
|--------------:|---------------|
|             6 | no            |
|             7 | yes           |
|            12 | yes           |
|            13 | no            |

### Each chamber past the sixth has one imp more than the last, up to five

| given chamber | then extra imps |
|--------------:|----------------:|
|             6 |               0 |
|             7 |               1 |
|             8 |               2 |
|            11 |               5 |
|            12 |               5 |
|            20 |               5 |
