# Brawler

Fight nine opponents one by one, best of three rounds, with punches, kicks, throws and three tricks of
your own.

Its fighters are in [levels.md](levels.md).

- goal: points
- risk: rounds lost rises
- cute: none

The rule of the game: a guard stops a blow, a throw goes through a guard, and a blow stops a throw. Everybody plays by
the same rules; they differ in speed, strength, size and tricks.

In a rule Ryuka meets Brutus, who stands still and within reach unless the rule says otherwise. Damage is health lost;
most have about a hundred. A quick blow is one thrown alone, a run is several with no pause.

| Word         | Means                                                                             |
|--------------|-----------------------------------------------------------------------------------|
| other        | the opponent                                                                      |
| close        | as near as two bodies get                                                         |
| apart        | from the middle of one to the middle of the other, in Ryuka's heights             |
| strong trick | a trick done with its own move of the stick; with both buttons at once it is weak |

## At the start

### A round starts with a bow, and then gives forty-five seconds

- given a new round
- when low punch at once
- then other health = 120
- wait 2.4
- then fighting = yes
- then seconds left ~ 45
- then health = 100

## Blows

The quick ones are weak. The strong ones can be seen coming, and cost you if they miss.

### The stronger the blow, the longer it takes

| when       | then damage | then hits after | then open after a miss |
|------------|------------:|-----------------|------------------------|
| low punch  |           5 | ~ 0.083         | ~ 0.15                 |
| low kick   |           7 | ~ 0.1           | ~ 0.167                |
| high punch |           9 | ~ 0.183         | ~ 0.267                |
| high kick  |          17 | ~ 0.233         | ~ 0.367                |

### The sweep, the uppercut and the throw put the other on the floor

| when     | then damage |
|----------|------------:|
| sweep    |          13 |
| uppercut |          15 |
| throw    |          18 |

- then other on the floor = yes

### A blow out of a jump hurts more than one from the ground

| when       | then damage |
|------------|------------:|
| jump punch |           9 |
| jump kick  |          13 |

### The harder the blow, the longer it leaves the other reeling

| when       | wait | then other reels for |
|------------|-----:|----------------------|
| low punch  |  0.4 | ~ 0.2                |
| low kick   |  0.4 | ~ 0.233              |
| high punch |  0.4 | ~ 0.267              |
| high kick  |  0.4 | ~ 0.367              |

### A blow that lands drives the two apart, and so does one that is guarded

- given a step apart

| given                  | when      | wait | then apart |
|------------------------|-----------|-----:|------------|
| other does nothing     | low punch |  0.3 | ~ 0.74     |
| other does nothing     | high kick |  0.3 | ~ 0.74     |
| other guards crouching | low kick  |  0.3 | ~ 0.7      |

### The flying kick crosses a third of the stage, and is no quicker than the other strong ones

- given distance = 0.33
- when flying kick
- then damage = 15
- then hits after ~ 0.233

### A flying kick is half a second in the air

- given nobody near
- when flying kick
- then was in the air ~ 0.5

### A jump lasts a little under a second, and cannot be steered on the way

- when jump and hold toward
- then was in the air ~ 0.8
- then crossed the stage by < 0.01

### A blow pressed a moment too soon comes as soon as it can, but is soon forgotten

- given nobody near

| when high kick with a low punch this long before its end | then another blow comes |
|---------------------------------------------------------:|-------------------------|
|                                                      0.1 | yes                     |
|                                                      0.3 | no                      |

## Two bodies

They take up room. A blow is thrown from arm's length, not from inside the other.

### Nobody walks through the other: two bodies stop two fifths of a height apart

- given a step apart
- when walk toward = 1
- then apart ~ 0.4

### A flying kick does not go through a body, guarded or not

- given close

| given                 |
|-----------------------|
| other does nothing    |
| other guards standing |

- when flying kick
- then is behind the other = no

### Whoever jumps toward somebody close goes over them and lands behind

- given close
- when jump toward
- then is behind the other = yes
- then apart >= 0.36

## Guard and throw

The guard is to hold away from the other. It has to be at the right height.

### Guard standing against high blows and crouching against low ones

| given                  | when      | then damage | when       |
|------------------------|-----------|------------:|------------|
| other guards standing  | high kick |           0 | low kick   |
| other guards crouching | sweep     |           0 | high punch |
| other guards crouching | low kick  |           0 | high kick  |

- then damage > 0

### A throw goes through any guard, but only up close

| given                  | given        | when      | then damage |
|------------------------|--------------|-----------|------------:|
| other guards standing  | close        | low punch |          18 |
| other guards crouching | close        | low punch |          18 |
| other guards standing  | a step apart | low punch |           5 |

### Nobody can be thrown out of the air

- given other is in the air
- when throw
- then damage = 0

### Nobody can be thrown twice within two and a half seconds

- when throw

| wait | when  | then damage |
|-----:|-------|------------:|
|  1.2 | throw |           5 |
|  2.4 | throw |          18 |

### Tap toward the other just before the blow, and it is turned aside

| when tap toward this long before the blow | when                    | then health | then other is open |
|------------------------------------------:|-------------------------|------------:|--------------------|
|                                      0.05 | other's high kick lands |         100 | yes                |
|                                       0.2 | other's high kick lands |          78 | no                 |

### Holding away also walks backwards, slower than forwards

| when walk away | when walk toward | then crossed the stage by |
|---------------:|-----------------:|---------------------------|
|              1 |                0 | ~ 0.17                    |
|              0 |                1 | ~ 0.21                    |

### Whoever stands against the wall does not move, and the attacker is pushed back

- given other against the wall
- when low kick
- then other is against the wall = yes
- then was pushed back = yes

## Runs and combos

A quick blow that lands opens the next one. Three in a row is the most there is.

### A quick blow that lands can go straight on into a harder one; a guarded one cannot

| given                  | when                              | then second blow is under way |
|------------------------|-----------------------------------|-------------------------------|
| other does not guard   | low punch and at once a high kick | yes                           |
| other guards crouching | low punch and at once a high kick | no                            |

### The second blow of a combo is worth three quarters and the third half

| given other has taken blows in a row | when      | then damage |
|-------------------------------------:|-----------|-------------|
|                                    0 | high kick | ~ 17        |
|                                    1 | high kick | ~ 13        |
|                                    2 | high kick | ~ 9         |
|                                    5 | high kick | ~ 9         |

### The third punch of a run is a hook, the second kick a roundhouse and the third a spinning kick

- given nobody near

| when              | then strength of the blow |
|-------------------|--------------------------:|
| punch punch       |                         5 |
| punch punch punch |                        12 |
| kick kick         |                        12 |
| kick kick kick    |                        16 |

### Everybody has three buttons of their own that end in a great blow, worth a thousand points

| given   |
|---------|
| Ryuka   |
| Brutus  |
| Kestrel |

- when own combo
- then other on the floor = yes
- then points > 1000

## What blows do to you

Being hit is worse at the wrong moment.

### Hit in the middle of your own blow, you lose a quarter more

- given other is in the middle of a blow

| when      | then damage |
|-----------|------------:|
| low punch |           6 |
| sweep     |          16 |

### Two blows thrown at the same moment meet in the air and hurt nobody, and both gather spirit

- given other strikes the same way at the same moment

| given spirit | when       | then damage | then health | then spirit |
|-------------:|------------|------------:|------------:|------------:|
|            0 | high punch |           0 |         100 |          12 |
|           50 | high kick  |           0 |         100 |          62 |

### With a quarter of the health left you hit a fifth harder

| given health | when      | then damage |
|-------------:|-----------|------------:|
|           26 | high kick |          17 |
|           25 | high kick |          20 |

### A heavy blow leaves the other staggering, at half the pace, for a second and a half

| when      | then other staggers | wait | then other staggers |
|-----------|---------------------|-----:|---------------------|
| low kick  | no                  |  1.1 | no                  |
| high kick | yes                 |  1.1 | yes                 |

- wait 0.4
- then other staggers = no

### Many blows in a short time make the other dizzy and helpless, once a round

| given other has lately lost | given other has been dizzy | when      | then other is dizzy | wait | then other is dizzy |
|----------------------------:|----------------------------|-----------|---------------------|-----:|---------------------|
|                          20 | no                         | high kick | no                  |    1 | no                  |
|                          40 | no                         | high kick | yes                 |    1 | yes                 |
|                          40 | yes                        | high kick | no                  |    1 | no                  |

- wait 0.3
- then other is dizzy = no

### A fighter lies on the floor for a second, and cannot be hit there or while getting up

- when sweep

| wait | then other cannot be hit | wait |
|-----:|--------------------------|-----:|
|  0.2 | yes                      | 0.85 |
| 0.65 | yes                      |  0.4 |

- then other on the floor = no

## Tricks

Three each. With its own move of the stick a trick is strong; with both buttons at once only the first, at half strength.

### Down then toward with a punch is the first trick, down then back with a kick the second, and back, down, toward the third

| when                        | then trick |
|-----------------------------|-----------:|
| stick down toward punch     |          1 |
| stick down back kick        |          2 |
| stick back down toward kick |          3 |

### Both buttons at once give the first trick at half strength

| when           | then damage |
|----------------|------------:|
| strong trick 1 |          16 |
| weak trick     |           8 |

### A trick within two seconds of the last is a tired one

- when strong trick 1

| wait | when           | then damage |
|-----:|----------------|------------:|
|  0.1 | strong trick 1 |           8 |
|  1.6 | strong trick 1 |          16 |

### A guarded trick still costs a sixth

- given other guards standing
- when strong trick 1
- then damage = 2

### A bolt flies across the stage, and two that meet put each other out

- given distance = 0.7

| given                   | when           | then damage |
|-------------------------|----------------|------------:|
| other does nothing      | strong trick 1 |          16 |
| other throws a bolt too | strong trick 1 |           0 |

### A counter waits for a blow, turns it and floors whoever threw it

- when strong trick 3
- when other's high kick lands
- then health = 100
- then other on the floor = yes
- then damage = 16

### A rising fist, a charge and a grab floor the other

| given  | when           | then damage |
|--------|----------------|------------:|
| Ryuka  | strong trick 2 |          17 |
| Brutus | strong trick 1 |          20 |
| Brutus | strong trick 2 |          23 |

- then other on the floor = yes

### Only a grab goes through a guard

| given  | given                 | when           | then other on the floor |
|--------|-----------------------|----------------|-------------------------|
| Ryuka  | other guards standing | strong trick 2 | no                      |
| Brutus | other guards standing | strong trick 2 | yes                     |

### A quake and a slide are low: jump, or guard crouching

| given   | given                 |
|---------|-----------------------|
| Brutus  | other does not guard  |
| Kestrel | other guards standing |

- when strong trick 3
- then other on the floor = yes

### A flurry is six blows, and the last one floors

- given Kestrel
- when strong trick 2
- then blows landed = 6
- then other on the floor = yes

### A step ends behind the other's back

- given Regent
- when strong trick 3
- then is behind the other = yes

### The first opponent takes over a quarter of a minute to beat somebody who just stands there, at every level

- given fight = 1

| given  |
|--------|
| chill  |
| sharp  |
| wicked |

- then seconds you last standing still = 15 to 20

### The others take six seconds or more for it

| given fight |
|------------:|
|           2 |
|           4 |
|           6 |
|           8 |

- then seconds you last standing still = 6 to 20

### Drake meets a blow with half as much again

- given Drake
- given other is in the middle of a blow
- when low punch
- then damage = 8

## Spirit

A gauge under the health. It fills by fighting well, and full it pays for the super. It is kept from round to round.

### A blow unlike the last fills the gauge, the same one again hardly does, and one at nothing empties it a little

- given spirit = 50

| given                     | when      | then spirit |
|---------------------------|-----------|------------:|
| last blow was a low kick  | low punch |          58 |
| last blow was a low punch | low punch |          51 |
| nobody near               | low punch |          42 |

### A turned blow fills a quarter of it

- given spirit = 0
- when tap toward this long before the blow = 0.05
- when other's high kick lands
- then spirit = 25

### With a full gauge both buttons give the first trick at double strength, and it is empty again

| given spirit | when       | then damage |
|-------------:|------------|------------:|
|           50 | weak trick |           8 |
|          100 | weak trick |          32 |

- then spirit < 100

### A super cannot be stopped on its way out

- given other is in the middle of a blow
- given spirit = 100
- when weak trick
- then health = 100

### A super's bolt breaks an ordinary one and flies on

- given spirit = 100
- given other throws a bolt too
- when weak trick
- then damage = 32
- then health = 100

### Whoever is thrown into the wall loses five more

- given Kestrel

| given                  | when  | then damage |
|------------------------|-------|------------:|
| other does nothing     | throw |          17 |
| other against the wall | throw |          22 |

### Whoever an uppercut sends up can be hit once more on the way down

- when uppercut and a low kick on the way down
- then blows landed = 2
- then other on the floor = yes

## The round

Two rounds win the fight. What you have left is worth points.

### The round goes to the last one standing, or to the healthier when time is up

- given health = 50

| given other health | given seconds left | wait | then rounds won | then rounds lost |
|-------------------:|-------------------:|-----:|----------------:|-----------------:|
|                  0 |                 20 |  0.1 |               1 |                0 |
|                 40 |                  0 |  0.1 |               1 |                0 |
|                 60 |                  0 |  0.1 |               0 |                1 |

### A draw counts for both

- given health = 50
- given other health = 50
- given seconds left = 0
- wait 0.1
- then rounds won = 1
- then rounds lost = 1

### Fruit falls once a round, with thirty-three seconds left, and gives back an eighth of the health

- given health = 50
- given seconds left = 33.1
- then fruit lies there = no
- wait 0.2
- then fruit lies there = yes
- when eat the fruit
- then health = 62
- then points = 100

### Fruit not eaten is gone after nine seconds

- given seconds left = 33.1
- wait 8.9
- then fruit lies there = yes
- wait 0.5
- then fruit lies there = no

### Damage is ten points each, and the first blow of the round five hundred more

| given round has had its first blow | when     | then points |
|------------------------------------|----------|------------:|
| no                                 | low kick |         570 |
| yes                                | low kick |          70 |

### A round won quickly and unhurt is worth the most

| given health | given seconds left | given other health | wait | then points |
|-------------:|-------------------:|-------------------:|-----:|------------:|
|          100 |               40.5 |                  0 |  0.1 |       13000 |
|           50 |               40.5 |                  0 |  0.1 |        7500 |
|           10 |               40.5 |                  0 |  0.1 |        6500 |

## The ladder

Nine fights, each a little harder, always at the opponent's home.

### Everybody else is met once, and Lancer and Drake come last

| given fight | then                     |
|------------:|--------------------------|
|           1 | opponent is Brutus = yes |
|           8 | opponent is Lancer = yes |
|           9 | opponent is Drake = yes  |

- then fights = 9
- then each is met once = yes

### Two fights in a row are never in the same place

- then same place twice running = no

### The opponents think faster and guard better the higher up they are

| given fight | then other thinks again after | then heavy blows guarded in a hundred |
|------------:|------------------------------:|---------------------------------------|
|           1 |                   0.45 to 0.6 | ~ 22                                  |
|           8 |                  0.23 to 0.45 | ~ 88                                  |

### Whoever does nothing is hit before long

| given fight | given          |
|------------:|----------------|
|           1 | a step apart   |
|           5 | a step apart   |
|           9 | a step apart   |
|           5 | other far away |
|           9 | other far away |

- given other thinks
- wait 10
- then was hit = yes

### The first opponent leaves whoever stays away alone for a while

- given other far away
- given other thinks
- wait 4
- then was hit = no

### No guard holds for long: the others have high blows, low ones and throws

| given fight | given        | when                 |
|------------:|--------------|----------------------|
|           5 | other thinks | guard standing = 10  |
|           9 | other thinks | guard standing = 10  |
|           5 | other thinks | guard crouching = 10 |
|           9 | other thinks | guard crouching = 10 |

- then was hit = yes

### The better their AI, the more the opponents gain on the way up; the first is as easy at every level

| given  | given fight | then heavy blows guarded in a hundred |
|--------|------------:|---------------------------------------|
| chill  |           1 | ~ 22                                  |
| wicked |           1 | ~ 22                                  |
| chill  |           9 | ~ 73                                  |
| wicked |           9 | ~ 99                                  |

### Two rounds won lead to the next fight, and two lost to an offer to go on

| given rounds won | given rounds lost | given other health | given health | wait | then fight | then asks to go on |
|-----------------:|------------------:|-------------------:|-------------:|-----:|-----------:|--------------------|
|                1 |                 0 |                  0 |           10 |    7 |          2 | no                 |
|                0 |                 1 |                 10 |            0 |    7 |          1 | yes                |

### Going on gives the same fight again, from zero points and against a slightly easier opponent

- given fight = 5
- given points = 5000
- when lose the fight
- when go on
- then fight = 5
- then points = 0
- then opponent is easier = yes

### After nine seconds without an answer the game is over

- when lose the fight
- wait 8.5
- then game is over = no
- wait 1
- then game is over = yes

### The ninth win is the ending

- given fight = 9
- when win the fight
- then is champion = yes

### Whoever gets there without going on meets their own shadow, and stays champion whoever wins

- given fight = 9
- when win the fight
- wait 9
- then fighting own shadow = yes

| when           |
|----------------|
| win the fight  |
| lose the fight |

- then is champion = yes
- then fighting own shadow = no

### Whoever went on on the way there does not

- given fight = 9
- when lose the fight
- when go on
- when win the fight
- wait 9
- then is champion = yes

## Between the fights

### After the second and fourth fights there are barrels to break for twenty seconds

| given fight | when          | then barrels |
|------------:|---------------|-------------:|
|           1 | win the fight |            0 |
|           2 | win the fight |            5 |
|           3 | win the fight |            0 |
|           4 | win the fight |           10 |

### The first five barrels stand in a row and take three light blows or two heavy ones

- given fight = 2
- when win the fight
- then seconds left ~ 20

| when                     | then barrels broken | when                     |
|--------------------------|--------------------:|--------------------------|
| hit a barrel lightly = 1 |                   0 | hit a barrel lightly = 2 |
| hit a barrel hard = 1    |                   0 | hit a barrel hard = 1    |

- then barrels broken = 1

### The other ten barrels fall one at a time, take one blow, and roll away if nobody stops them

- given fight = 4
- when win the fight
- wait 2
- then barrels left = 10
- wait 18.1
- then barrels left < 5
- then barrels broken = 0

### A barrel is a thousand points, and all of them three thousand more and a hundred a second

- given fight = 2
- when win the fight

| when                                        | then points |
|---------------------------------------------|------------:|
| break a barrel                              |        1000 |
| break the last barrel with ten seconds left |        5000 |

### After the sixth fight there is a car to wreck, in three parts that take nine light blows each

- given fight = 6
- when win the fight
- then parts of the car = 3

| when hit a barrel lightly | then barrels broken |
|--------------------------:|--------------------:|
|                         8 |                   0 |
|                         9 |                   1 |

### In survival it is one round each on one bar, and a round won gives some of it back

- given survival
- given health = 40
- when win the fight
- then has beaten = 1
- then health > 40
- then health < 100
- then fighting next = yes

### In survival a lost round is the end

- given survival
- when lose the fight
- then game is over = yes

### In training every trick and the combo are done once, and then the ladder begins

- given training
- when do three tricks
- then lessons left = 1
- when own combo
- then lessons left = 0
- wait 2.7
- then training is over = yes
- then fight = 1

### Somebody else can join in the middle of a fight, and then both choose again

- when another player joins
- wait 2.5
- then players = 2
- then both choose = yes

### Two players cannot choose the same fighter, and play one fight without a ladder

- given two players
- when both choose the same
- then same fighter twice = no
- when win the fight
- then game is over = yes

## The fighters

Ten to choose from. Time across the stage is seconds; strength, reach and size are against Ryuka's.

### What each has to fight with

| given   | then health | then crosses the stage in | then jumps higher than Ryuka by | then strength | then reach | then size |
|---------|------------:|---------------------------|---------------------------------|---------------|------------|-----------|
| Ryuka   |         100 | ~ 4.2                     | ~ 1.00                          | ~ 1           | ~ 1.00     | ~ 1       |
| Brutus  |         120 | ~ 5.7                     | ~ 0.77                          | ~ 1.28        | ~ 0.88     | ~ 1       |
| Kestrel |         108 | ~ 3.3                     | ~ 1.25                          | ~ 0.96        | ~ 1.12     | ~ 1       |
| Jade    |          96 | ~ 3.1                     | ~ 1.39                          | ~ 0.94        | ~ 1.14     | ~ 1       |
| Regent  |         106 | ~ 4.9                     | ~ 0.92                          | ~ 1.06        | ~ 1.02     | ~ 1       |
| Kite    |          98 | ~ 2.7                     | ~ 1.35                          | ~ 0.98        | ~ 1.12     | ~ 1       |
| Aurelia |         106 | ~ 6.2                     | ~ 0.74                          | ~ 1.08        | ~ 1.02     | ~ 1.08    |
| Mack    |         108 | ~ 3.9                     | ~ 1.04                          | ~ 1.05        | ~ 1.00     | ~ 1       |
| Drake   |         110 | ~ 2.8                     | ~ 1.30                          | ~ 1.08        | ~ 1.06     | ~ 1       |
| Lancer  |         112 | ~ 3.7                     | ~ 1.17                          | ~ 1.1         | ~ 1.08     | ~ 1.02    |
