# Bubbler

A small dragon blows bubbles to catch the toy monsters that roam a room, then pops them, as many as it can
at once, before the toys break out and the room turns against it.

Its rooms are in [levels.md](levels.md).

- goal: score
- toward: nearest monster, share away
- risk: hearts
- over: game over
- cute: round, big heads, big eyes, soft colours, gentle

A room is twenty-six tiles wide and twenty-four high. Lengths are tiles, speeds tiles a second. Tiles are counted from 0
at the left wall; the dragon starts on the floor at tile 1 and looks right.

Without monsters of its own a rule plays in an empty room that does not end, and a monster put in it only does what
its rule asks for.

| Word          | Means                                                                                 |
|---------------|---------------------------------------------------------------------------------------|
| caught        | in a bubble                                                                           |
| angry         | faster, and harder to be near                                                         |
| hat           | the strawberry hat: it takes the first touch                                          |
| multiple      | what the latest pop with a catch was multiplied by; 1 when there is no run            |
| friends about | four monsters on the floors round a dragon that nothing hurts, but what the rule says |

## At the start

### A game starts with five hearts and a hat

- then hearts = 5
- then hat = yes
- then score = 0
- then round = 1

## The dragon

It runs and jumps well. The room does the rest: slopes, water, doors and pins.

### The dragon runs nearly five tiles a second and jumps nearly five high

- when right = 1
- then went ~ 4.8
- when jump
- wait 1.2
- then jumped ~ 4.8

### A platform holds from above and lets a jump through from below

- given tile = 5
- when jump
- wait 1.5
- then up = 4

### Who falls through the hole in the floor comes back in at the ceiling

- given tile = 12
- wait 0.5
- then up > 15

### A slope slides whoever stands on it

- given round = 2
- given on a slope down to the right
- wait 0.5
- then slides = right

### Under a waterfall a jump is a third lower

- given round = 7

| given tile | when | wait | then jumped |
|-----------:|------|-----:|-------------|
|          3 | jump |    1 | ~ 4.8       |
|          5 | jump |    1 | ~ 3.2       |

### A trapdoor shakes for a moment, drops whoever is on it, and closes again

- given round = 4
- given on a trapdoor

| wait | then trapdoor open |
|-----:|--------------------|
|  0.5 | no                 |
|  0.8 | yes                |
|    3 | yes                |
|  3.4 | no                 |

### Pins show most of a second before they come

- given round = 4
- given pins just down

| wait | then pins show |
|-----:|----------------|
|  2.3 | no             |
|  2.5 | yes            |

### Pins are up for one second in four and a half

- given round = 4
- given pins just down

| wait | then pins up |
|-----:|--------------|
|  2.5 | no           |
|  3.3 | yes          |
|  4.3 | yes          |
|  4.5 | no           |

## Bubbles

A bubble catches only in the moment it is blown. After that it is a thing to pop, or to stand on.

### A bubble flies a little over three tiles, then floats up

- when blow
- wait 0.5
- then bubble went ~ 3.6
- then bubble floats = yes

### Four bubbles a second, no more

- when blow
- when blow
- then bubbles = 1
- wait 0.2
- when blow
- then bubbles = 2

### A bubble catches the first monster it meets on the way out

| given walker ahead | when | wait | then caught |
|-------------------:|------|-----:|------------:|
|                  2 | blow |  0.5 |           1 |
|                  7 | blow |  0.5 |           0 |

### A caught monster floats up faster than an empty bubble

| given           | wait | then bubble rose |
|-----------------|-----:|------------------|
| floating bubble |    1 | ~ 1.83           |
| floating catch  |    1 | ~ 2.58           |

### Bubbles gather under the middle of the ceiling

- given bubble near the ceiling
- wait 8
- then bubble tile ~ 13

### An empty bubble lasts nine seconds

- given floating bubble
- wait 8.8
- then bubbles = 1
- wait 0.4
- then bubbles = 0

### Any touch pops a bubble, and a dragon that lands on it holding the jump is thrown up again

- given bubble below

| when                     | then goes up |
|--------------------------|--------------|
| fall holding jump = 0.45 | yes          |
| fall = 0.45              | no           |

- then bubbles = 0

## Popping

One monster is worth a thousand. Waiting for a second, and a third, is worth far more: that is the whole game.

### Every monster in one pop is worth twice the one before, up to the fifth

| when pop caught | then score |
|----------------:|-----------:|
|               1 |       1000 |
|               2 |       3000 |
|               3 |       7000 |
|               4 |      15000 |
|               5 |      31000 |
|               6 |      47000 |

### Bubbles that touch pop together, ten points for each empty one

| when pop empty | then score |
|---------------:|-----------:|
|              1 |         10 |
|              5 |         50 |

- then bubbles = 0

### Every pop with a catch pays one time more than the one before it, up to five times

| when pop one by one | then multiple | then score |
|--------------------:|--------------:|-----------:|
|                   1 |             1 |       1000 |
|                   2 |             2 |       3000 |
|                   3 |             3 |       6000 |
|                   5 |             5 |      15000 |
|                   6 |             5 |      20000 |

### The run of quick pops is over after eight seconds without one

- given dragon cannot be hurt
- when pop one by one = 3

| wait | then multiple |
|-----:|--------------:|
|  7.8 |             3 |
|  8.2 |             1 |

### A touch ends the run of quick pops

- when pop one by one = 3
- when touch walker
- then multiple = 1

### Each popped monster drops a sweet, better for each one in the pop

- when pop caught = 3
- then sweets = 3
- then best sweet = 3

### Two monsters or more in one pop let a letter of BLIP go

| when pop caught | then letters afloat |
|----------------:|--------------------:|
|               1 |                   0 |
|               2 |                   1 |
|               5 |                   1 |

### Every room has a letter of its own, after twelve seconds

- given dragon cannot be hurt
- wait 11.8
- then letters afloat = 0
- wait 0.4
- then letters afloat = 1

### A letter sinks through the other half of the room, waits on the floor, and is gone after some seventeen seconds

- given dragon cannot be hurt
- given tile = 20
- given seconds gone = 20
- when pop caught = 2

| wait | then letters afloat |
|-----:|--------------------:|
|   16 |                   1 |
| 17.2 |                   0 |

### A letter pays two thousand, and the whole word ten thousand more and a heart

| given letters | when         | then score | then hearts | then letters |
|--------------:|--------------|-----------:|------------:|-------------:|
|             0 | catch letter |       2000 |           5 |            1 |
|             2 | catch letter |       2000 |           5 |            3 |
|             3 | catch letter |      12000 |           6 |            0 |

### The whole word turns every monster into a sweet

- given walker ahead = 6
- given letters = 3
- when catch letter
- then sweets = 1

### Sweets pay, the better ones more

| when eat sweet | then score |
|---------------:|-----------:|
|              1 |        500 |
|              2 |       1000 |
|              3 |       2000 |
|              4 |       4000 |

### A sweet from two or more in one pop brings back the hat; with CHILL ones any sweet does

| given  | given hat | when eat sweet | then hat |
|--------|-----------|---------------:|----------|
| chill  | no        |              1 | yes      |
| sharp  | no        |              1 | no       |
| sharp  | no        |              2 | yes      |
| wicked | no        |              1 | no       |
| wicked | no        |              2 | yes      |

### A dragon eats the sweet it touches, and none a tile away

| given sweet ahead | wait | then sweets |
|------------------:|-----:|------------:|
|              0.65 |  0.6 |           0 |
|               1.1 |  0.6 |           1 |

### A sweet left lying is gone after nine seconds

- given sweet ahead = 5
- wait 8.8
- then sweets = 1
- wait 0.4
- then sweets = 0

### A monster caught too long breaks out, angry

- given floating catch
- wait 9.8
- then caught = 1
- wait 0.4
- then caught = 0
- then angry monsters = 1

## The monsters

Four toys with four ways to be in the way. None of them hunts without a warning.

### Each kind of monster has its own pace

- given dragon cannot be hurt

| given            | wait | then fastest |
|------------------|-----:|--------------|
| walker ahead = 6 |    4 | ~ 2.42       |
| hopper ahead = 6 |    4 | ~ 3.54       |
| ghost ahead = 6  |    4 | ~ 2.58       |
| clever ahead = 6 |    4 | ~ 2.17       |

### A hopper crouches before it leaps

- given hopper ahead = 6
- when it wants to leap
- wait 0.15
- then leaps = no
- wait 0.1
- then leaps = yes

### The clever one jumps over a bubble that comes at it

- given clever ahead = 4
- when blow
- wait 0.1
- then jumps the bubble = yes
- wait 0.4
- then caught = 0

### SHARP and WICKED ones all jump over a bubble blown from three tiles away or more, but not over a second right after it

| given  | given walker ahead | when | wait | then jumps the bubble |
|--------|-------------------:|------|-----:|-----------------------|
| chill  |                  4 | blow |  0.1 | no                    |
| sharp  |                  4 | blow |  0.1 | yes                   |
| sharp  |                2.5 | blow |  0.1 | no                    |
| wicked |                  4 | blow |  0.1 | yes                   |
| wicked |                2.5 | blow |  0.1 | no                    |

### The clever one finds its way down to a dragon right below it

- given round = 2
- given clever on the ledge above
- given dragon cannot be hurt
- wait 12
- then clever is level with the dragon = yes

### From the fourth round a walker level with the dragon rolls a rock, after winding up

| given round | given walker ahead | when              | wait | then shots | wait | then shots |
|------------:|-------------------:|-------------------|-----:|-----------:|-----:|-----------:|
|           3 |                  8 | it wants to throw |  0.5 |          0 |  0.2 |          0 |
|           4 |                  8 | it wants to throw |  0.5 |          0 |  0.2 |          1 |

### It rolls one only at a dragon within twelve tiles

- given round = 4

| given walker ahead | when              | wait | then shots |
|-------------------:|-------------------|-----:|-----------:|
|                  9 | it wants to throw |  0.7 |          1 |
|                 14 | it wants to throw |  0.7 |          0 |

### They come for one who just stands in the corner: after some ten seconds, later with CHILL ones and sooner with WICKED ones

| given  | given round | then seconds until you are touched standing still |
|--------|------------:|--------------------------------------------------:|
| chill  |           1 |                                          12 to 20 |
| sharp  |           1 |                                           7 to 13 |
| sharp  |           2 |                                           9 to 16 |
| sharp  |           5 |                                           9 to 17 |
| sharp  |           7 |                                           8 to 14 |
| wicked |           5 |                                           6 to 11 |

### From the fifth round an angry ghost sends a spark after the dragon

| given round | given                | when              | wait | then shots |
|------------:|----------------------|-------------------|-----:|-----------:|
|           4 | ghost ahead = 8      | it wants to throw |  0.1 |          0 |
|           5 | ghost ahead = 8      | it wants to throw |  0.1 |          1 |
|           5 | calm ghost ahead = 8 | it wants to throw |  0.1 |          0 |

### A rock and a spark from eight tiles away give a second and a half to get clear

- given round = 5

| given            | when              | wait | then hat |
|------------------|-------------------|-----:|----------|
| walker ahead = 8 | it wants to throw | 1.45 | yes      |
| walker ahead = 8 | it wants to throw |    2 | no       |
| ghost ahead = 8  | it wants to throw |  1.6 | yes      |
| ghost ahead = 8  | it wants to throw |    2 | no       |

### A bubble stops a shot

- given rock coming = 3
- when blow
- wait 0.5
- then shots = 0
- then hat = yes

## Their moods

Left alone they have lives of their own. Every one of them is a chance to catch something standing still.

### A cheeky one teases the dragon for a second, runs off a few tiles, and teases again

- given cheeky walker ahead = 4
- wait 0.6
- then teases = yes
- wait 0.9
- then runs off = yes
- wait 1.2
- then teases = yes

### Two that meet stop to play more often than not, for about two seconds

- given two about to meet
- then meetings that end in play, in a hundred = 50 to 80
- when they play

| wait | then playing |
|-----:|-------------:|
|  1.4 |            2 |
|  2.7 |            0 |

### A sleeper wakes with a start when the dragon comes near

- given sleeper ahead = 16
- wait 1
- then sleeps = yes
- when come near
- wait 0.1
- then gasps = yes

### Three or more that are near each other meet and dance for four and a half seconds

- given flock
- when dance begins
- then dancers >= 3
- wait 4.3
- then dancers >= 3
- wait 0.4
- then dancers = 0

### One caught at the dance sends the rest running

- given flock
- when dance begins
- when catch a dancer
- wait 0.1
- then dancers = 0
- then gasps = yes
- wait 1.1
- then runs off = yes

## Getting hurt

The hat forgives one touch. The heart after it does not.

### A monster, a rock, a spark, the skull and the pins all knock the hat off

| when         |
|--------------|
| touch walker |
| touch rock   |
| touch spark  |
| touch skull  |
| touch pins   |

- then hat = no
- then hearts = 5

### A monster beside the dragon does not touch it: they must be within half a tile

| when walker this far off | then hat |
|-------------------------:|----------|
|                      0.3 | no       |
|                      0.7 | yes      |

### Nor does a rock that passes close by

| when rock this far off | then hat |
|-----------------------:|----------|
|                    0.3 | no       |
|                    0.7 | yes      |

### Without the hat the touch costs a heart, after a fall

- given hat = no
- when touch walker
- wait 1.3
- then hearts = 5
- wait 0.2
- then hearts = 4
- then hat = yes
- then tile = 1

### A lost hat leaves nearly two seconds to get away

- given hat = yes
- when touch walker

| wait | when         | then falls |
|-----:|--------------|------------|
|  1.7 | touch walker | no         |
|  1.9 | touch walker | yes        |

- then hat = no

### A new heart comes with a hat, and three and a half seconds to get away

- given hat = no
- when touch walker

| wait | when         | then hat |
|-----:|--------------|----------|
|  4.8 | touch walker | yes      |
|    5 | touch walker | no       |

- then falls = no

## Their plans

Now and then a few of them put their heads together. They tell it three times: they whisper, they go on tiptoe, and they
whistle before they come. Catch one, or be gone; or wait, and have them all in one pop.

### From wherever they are they find their way to the dragon, in every room

| given round |
|------------:|
|           1 |
|           2 |
|           3 |
|           4 |
|           5 |
|           6 |
|           7 |
|           8 |
|           9 |
|          10 |
|          11 |
|          12 |
|          13 |
|          14 |

- then ways lost = 0

### They whisper for a good second, and only then set out

- given friends about
- when they plan to close in
- wait 1
- then whispers = yes
- then sneaks = no
- wait 0.4
- then whispers = no
- then sneaks = yes

### They whistle when the ways out are held, and only come after it

- given friends about
- when they plan to close in
- when they whistle
- then ways out held >= 2
- wait 0.5
- then come = no
- wait 0.2
- then come = yes

### The dragon outruns them, if it has somewhere to run

| given  | given         | when                  | when         | wait | then fastest |
|--------|---------------|-----------------------|--------------|-----:|--------------|
| chill  | friends about | they plan to close in | they whistle |  1.5 | ~ 3.25       |
| sharp  | friends about | they plan to close in | they whistle |  1.5 | ~ 3.93       |
| wicked | friends about | they plan to close in | they whistle |  1.5 | ~ 4.43       |

### They give up after some four seconds, and sulk

- given friends about
- when they plan to close in
- when they whistle

| wait | then come | then sulks |
|-----:|-----------|------------|
|  4.4 | yes       | no         |
|  4.8 | no        | yes        |

### One caught in time sends CHILL ones running; the others find somebody to take its place

| given  | given         | when                  | wait | when          | wait | then gasps |
|--------|---------------|-----------------------|-----:|---------------|-----:|------------|
| chill  | friends about | they plan to close in |  1.5 | catch a sneak |  0.1 | yes        |
| sharp  | friends about | they plan to close in |  1.5 | catch a sneak |  0.1 | no         |
| wicked | friends about | they plan to close in |  1.5 | catch a sneak |  0.1 | no         |

### They cheer when it worked

- given friends about
- when they plan to close in
- when they whistle
- when one of them touches the dragon
- wait 0.1
- then cheers = yes

### A bait teases, and runs on when the dragon comes near, to where the others wait

- given friends about
- when they plan a lure
- when the bait teases
- when come near the bait
- wait 0.2
- then runs off = yes
- when go where it leads
- then whistles = yes

### Between two plans they rest, longer the milder they are

| given  | then rest after a plan |
|--------|-----------------------:|
| chill  |                9 to 11 |
| sharp  |                 3 to 5 |
| wicked |             1.5 to 3.5 |

## The clock

A room is never safe for long.

### In time every monster turns angry, and then the skull comes

| given round | then angry after | then skull after |
|------------:|------------------|------------------|
|           1 | ~ 70             | ~ 95             |
|           2 | ~ 67.5           | ~ 91.5           |
|           3 | ~ 65             | ~ 88             |
|           4 | ~ 62.5           | ~ 84.5           |
|           5 | ~ 60             | ~ 81             |
|          14 | ~ 50             | ~ 67             |

### HURRY UP! The music hurries, too

- given seconds gone = 69.7
- then music hurries = no
- wait 0.5
- then music hurries = yes

### Another room, another tune

- then tunes = 8
- then rooms with the tune of the room before = 0

### Anger makes a monster a third faster

- given dragon cannot be hurt
- given walker ahead = 6
- given seconds gone = 69.9
- wait 0.3
- then angry monsters = 1
- then fastest ~ 3.26

### The skull goes straight through everything at the dragon, faster all the time

- given seconds gone = 94.9
- given dragon cannot be hurt
- wait 1.2
- then skull speed ~ 2.1
- wait 4
- then skull speed ~ 2.75
- wait 6
- then skull is at the dragon = yes

### The better their AI, the faster the monsters, and the surer they come for the dragon

| given  | then pace | then leaps toward the dragon in a hundred | then walks turned toward the dragon in a hundred |
|--------|----------:|------------------------------------------:|-------------------------------------------------:|
| chill  |      0.75 |                                  40 to 60 |                                          0 to 12 |
| sharp  |         1 |                                  65 to 85 |                                          7 to 25 |
| wicked |      1.15 |                                 88 to 100 |                                         50 to 70 |

### Later rounds are faster, and hold a catch for less time, up to the ninth

| given round | then pace | then a catch lasts |
|------------:|----------:|--------------------|
|           1 |         1 | ~ 10               |
|           2 |      1.05 | ~ 9.5              |
|           3 |       1.1 | ~ 9                |
|           4 |      1.15 | ~ 8.5              |
|           5 |       1.2 | ~ 8                |
|           9 |       1.4 | ~ 7                |
|          14 |       1.4 | ~ 7                |

## Rounds and endings

### A cleared room gives a heart back, up to seven

| given hearts | when           | then hearts |
|-------------:|----------------|------------:|
|            4 | clear the room |           5 |
|            5 | clear the room |           6 |
|            6 | clear the room |           7 |
|            7 | clear the room |           7 |

### The next round comes five seconds later, and the last one ends the game well

| given round | when           | wait | then round | then won |
|------------:|----------------|-----:|-----------:|----------|
|           1 | clear the room |  5.5 |          2 | no       |
|          14 | clear the room |  5.5 |         14 | yes      |

## Two dragons

### A second dragon may join at any time, with hearts and a score of its own

- given hearts = 2
- when second dragon joins
- then dragons = 2
- then second hearts = 5
- then hearts = 2

## Second chance

As in [other arcade games](../../shared/second-chance.md), in this game's words:

- shares: second chance
  - where place is round
  - where lose the game is given hearts = 1; given hat = no; when touch walker; wait 1.4
  - where full is 5
  - where lives is hearts
