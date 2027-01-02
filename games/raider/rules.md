# Raider

Take off from a carrier, fight their aces one by one and then formation after formation, until the best of them comes
out alone; beat that one and then the giant bomber behind it, seven levels long.

Its giants are in [levels.md](levels.md).

- goal: score
- risk: lives
- over: game over
- cute: none

The sky is as high as it is wide, and lengths are shares of that; speeds are shares of it a second. The plane flies up
the screen. "Guns" is how well it is armed, from 1 to 5.

A rule begins in the air on the first level, and nothing comes by itself unless the rule says so.

| Word           | Means                                                                                                        |
|----------------|--------------------------------------------------------------------------------------------------------------|
| kills in a row | planes and targets shot down since the last hit                                                              |
| wingman        | a second player's plane                                                                                      |
| aside          | how far from the middle of the plane the next thing to hit it, or to be caught, is                           |

## At the start

### A game starts with three planes, the smallest guns and a full belt

- then lives = 3
- then health = 5
- then guns = 1
- then ammunition = 400
- then score = 0
- then level = 1

## Take-off

Every level starts on the deck of the carrier, and the sky is open for a while before the fight.

### Take-off lasts eleven seconds, or less than five with fire held

| when                  | then take-off took |
|-----------------------|--------------------|
| take off              | ~ 11               |
| take off holding fire | ~ 4.4              |

### Nobody is there yet: the first plane comes six seconds after take-off

- given the enemy is on its way
- wait 5.9
- then planes = 0
- wait 0.3
- then planes >= 1

### A new level repairs and rearms the plane, but takes back one step of its guns

- given health = 2
- given ammunition = 10

| given guns | when     | then guns |
|-----------:|----------|----------:|
|          1 | take off |         1 |
|          3 | take off |         2 |
|          5 | take off |         4 |

- then health = 5
- then ammunition = 400

## Flying

Sideways is quick. Forward and back are the throttle: the plane gains on the sea, or falls behind it.

### The plane slides across half the sky in a second

- when right = 0.8
- then went ~ 0.4

### The throttle changes its airspeed, which comes back to cruise by itself

| when          | then airspeed |
|---------------|---------------|
| forward = 0.3 | ~ 1.27        |
| back = 0.3    | ~ 0.73        |

- wait 1
- then airspeed = 1

### Throttle held back for a second and a half stalls the plane, and a stall loses it

- when back = 1.4
- then stalls = no
- when back = 0.3
- then stalls = yes
- wait 1.6
- then lives = 2

### A break throws the plane sideways

- when break
- wait 0.4
- then went ~ 0.15

### A plane can break once every four seconds

- when break

| wait | when  | wait | then went |
|-----:|-------|-----:|-----------|
|  0.4 | break |  0.4 | ~ 0.15    |
|  4.2 | break |  0.4 | ~ 0.3     |

## Guns and ammunition

Better guns fire more at once and faster, and empty the belt faster too.

### Each step of the guns fires more rounds, and more often

| given guns | when       | then rounds | when fire | then ammunition |
|-----------:|------------|------------:|----------:|-----------------|
|          1 | one volley |           2 |         2 | ~ 388           |
|          2 | one volley |           3 |         2 | ~ 388           |
|          3 | one volley |           5 |         2 | ~ 387           |
|          4 | one volley |           6 |         2 | ~ 384           |
|          5 | one volley |           8 |         2 | ~ 382           |

### An empty belt does not fire

- given ammunition = 1
- when fire = 0.5
- then rounds = 2
- then ammunition = 0

### A crate has a hundred and fifty volleys, and the belt holds four hundred

| given ammunition | when        | then ammunition |
|-----------------:|-------------|----------------:|
|              100 | catch crate |             250 |
|              300 | catch crate |             400 |

### A wing is enough to catch what comes down

- given ammunition = 100
- given health = 2

| given aside | when          | then ammunition | then guns | then health | then score |
|------------:|---------------|----------------:|----------:|------------:|-----------:|
|        0.06 | catch crate   |             250 |         1 |           2 |          0 |
|       0.085 | catch crate   |             100 |         1 |           2 |          0 |
|        0.06 | catch gun     |             100 |         2 |           2 |         60 |
|       0.085 | catch gun     |             100 |         1 |           2 |          0 |
|        0.06 | catch repair  |             100 |         1 |           4 |          0 |
|       0.085 | catch repair  |             100 |         1 |           2 |          0 |
|        0.06 | catch medal   |             100 |         1 |           2 |        100 |
|       0.085 | catch medal   |             100 |         1 |           2 |          0 |
|        0.06 | fly over raft |             100 |         1 |           2 |        150 |
|       0.085 | fly over raft |             100 |         1 |           2 |          0 |

### Crates come every fourteen to twenty-two seconds, and much sooner when the belt is nearly empty

| given ammunition | when             | then shortest wait | then longest wait |
|-----------------:|------------------|--------------------|-------------------|
|              200 | many crates come | ~ 14               | ~ 22              |
|               50 | many crates come | ~ 5                | ~ 8               |

### Another gun is one step up and pays thirty points for each step, or a hundred and fifty at the top

| given guns | when      | then guns | then score |
|-----------:|-----------|----------:|-----------:|
|          1 | catch gun |         2 |         60 |
|          4 | catch gun |         5 |        150 |
|          5 | catch gun |         5 |        150 |

### A repair gives back two health

| given health | when         | then health |
|-------------:|--------------|------------:|
|            1 | catch repair |           3 |
|            4 | catch repair |           5 |

## Points

Planes pay little one by one. Whole formations, chains and a long time without a hit pay much more.

### A fighter pays twenty and an ace fifty, times the level

| given level | when               | then score |
|------------:|--------------------|-----------:|
|           1 | shoot down fighter |         20 |
|           1 | shoot down ace     |         50 |
|           3 | shoot down fighter |         60 |

### Every five kills without a hit are worth one more time, up to ten

| given kills in a row | when               | then score |
|---------------------:|--------------------|-----------:|
|                    0 | shoot down fighter |         20 |
|                    4 | shoot down fighter |         20 |
|                    5 | shoot down fighter |         40 |
|                   10 | shoot down fighter |         60 |
|                   45 | shoot down fighter |        200 |
|                   99 | shoot down fighter |        200 |

### A hit starts the count again

- given kills in a row = 30
- when a round hits
- then kills in a row = 0

### Every fifteen kills without a hit win a medal, which comes down on the far side

| given kills in a row | when               | wait | then medal |
|---------------------:|--------------------|-----:|------------|
|                   13 | shoot down fighter |  0.1 | no         |
|                   14 | shoot down fighter |  0.1 | yes        |
|                   29 | shoot down fighter |  0.1 | yes        |

### A medal caught pays a hundred, times the square of the kills' worth, times the level

| given kills in a row | when        | then score |
|---------------------:|-------------|-----------:|
|                   14 | catch medal |        900 |
|                   29 | catch medal |       3600 |
|                    0 | catch medal |        100 |

### A whole formation pays fifty more for each plane in it

| when shoot down formation | then score |
|--------------------------:|-----------:|
|                         2 |        140 |
|                         3 |        210 |
|                         4 |        280 |
|                         5 |        350 |

### A burning plane takes along any plane it falls through, for more and more points

| given level | given kills in a row | given planes in the chain | when                            | then score |
|------------:|---------------------:|--------------------------:|---------------------------------|-----------:|
|           1 |                    0 |                         1 | a burning plane meets a fighter |        420 |
|           1 |                    0 |                         2 | a burning plane meets a fighter |        920 |
|           1 |                    0 |                         3 | a burning plane meets a fighter |       1620 |
|           3 |                   12 |                         3 | a burning plane meets a fighter |      14580 |

- then planes = 0

### A burning plane only does so in the first part of its fall

| given share of the fall gone | when                            | then planes |
|-----------------------------:|---------------------------------|------------:|
|                          0.5 | a burning plane meets a fighter |           0 |
|                          0.7 | a burning plane meets a fighter |           1 |

### An ace leaves a gun one time in three, and any plane that does not, a repair one time in seven

| when               | then guns left in a hundred | then repairs left in a hundred |
|--------------------|----------------------------:|--------------------------------|
| many aces fall     | ~ 33                        | ~ 10                           |
| many fighters fall |                           0 | ~ 15                           |

## The enemy

They shoot only where they point, so there is always somewhere to be.

An ace comes alone and stays to fight: at the player, a hard turn back, a climb, and in again. As it climbs away it can be
caught by the tail. A formation flies one of
four paths, and shows which as it appears. A V dives straight down at where the player is, or crosses from a top corner on
a slant. Planes in line come down and turn back up the sky, or go once round a circle and on down.

### A level begins with aces and ends in formations

| given share of the planes down | when              | then formations in ten |
|-------------------------------:|-------------------|------------------------|
|                              0 | many attacks come | ~ 1                    |
|                            0.5 | many attacks come | ~ 5.5                  |
|                              1 | many attacks come | 10                     |

### An ace fights for fourteen seconds before it flies off

- given plane cannot be hurt
- when ace comes
- wait 13.9
- then planes = 1
- wait 14
- then planes = 0

### An ace takes more hits against better guns

| given guns | when      | when               | then hits it took |
|-----------:|-----------|--------------------|------------------:|
|          1 | ace comes | shoot the ace down |                 8 |
|          3 | ace comes | shoot the ace down |                16 |
|          5 | ace comes | shoot the ace down |                24 |

### From close behind an ace falls to a quarter of the rounds, and pays ten times as much

| given                | when               | then hits it took | then score |
|----------------------|--------------------|------------------:|-----------:|
| ace leaving = 0.3    | shoot the ace down |                 2 |        500 |
| ace leaving = 0.5    | shoot the ace down |                 8 |         50 |
| ace coming = 0.3     | shoot the ace down |                 8 |         50 |

### An ace from close behind counts for five kills in a row

- given ace leaving = 0.3
- when shoot the ace down
- then kills in a row = 5

### An ace comes in on the side of the sky the plane is not on

| when        | when      | then ace on the right |
|-------------|-----------|-----------------------|
| left = 0.4  | ace comes | yes                   |
| right = 0.4 | ace comes | no                    |

### Nobody waits for the next attack: it comes a second after the sky is empty

- given the enemy is on its way
- wait 6.2
- when shoot them all down
- wait 1
- then planes = 0
- wait 0.4
- then planes >= 1

### More aces fight at once on later levels

| given level | then aces at once |
|------------:|------------------:|
|           1 |                 1 |
|           3 |                 2 |
|           6 |                 3 |

### A plane fires when the player is in front of it, in longer bursts on later levels

| given level | given                 | when                | wait | then enemy rounds |
|------------:|-----------------------|---------------------|-----:|------------------:|
|           1 | fighter coming = 0.5  | it is ready to fire |  0.6 |                 6 |
|           1 | fighter leaving = 0.5 | it is ready to fire |  0.6 |                 0 |
|           3 | fighter coming = 0.5  | it is ready to fire |  0.6 |                 8 |
|           7 | fighter coming = 0.5  | it is ready to fire |  0.6 |                12 |

### A plane's round takes nearly a second to come half the sky's width

- given fighter coming = 0.5
- when it is ready to fire

| wait | then health |
|-----:|------------:|
|  0.7 |           5 |
|  1.1 |           4 |

### New attacks come sooner on later levels

| given level | when              | then shortest wait | then longest wait |
|------------:|-------------------|--------------------|-------------------|
|           1 | many attacks come | ~ 2.6              | ~ 4               |
|           4 | many attacks come | ~ 2.15             | ~ 3.34            |
|           7 | many attacks come | ~ 1.7              | ~ 2.68            |

### The second and third level bring bigger formations

| given level | when              | then largest formation |
|------------:|-------------------|-----------------------:|
|           1 | many attacks come |                      3 |
|           2 | many attacks come |                      4 |
|           3 | many attacks come |                      5 |
|           7 | many attacks come |                      5 |

### A formation keeps its shape, and no plane of it flies through another

A wing is 0.065 long.

| given level |
|------------:|
|           1 |
|           2 |
|           3 |
|           7 |

- given share of the planes down = 1
- when many attacks fly past
- then planes of a flight come within >= 0.09

### Whoever just flies straight on is shot down within half a minute, and sooner on later levels

| given level | then seconds you last standing still |
|------------:|-------------------------------------:|
|           1 |                             20 to 32 |
|           4 |                             14 to 24 |
|           7 |                             11 to 21 |

### The better their AI, the sooner a plane's guns are ready again

| given  | then a fighter's guns rest |
|--------|---------------------------:|
| chill  |                 1.6 to 3.4 |
| sharp  |               1.18 to 2.48 |
| wicked |               0.88 to 1.86 |

### An ace sees some of the bursts coming, the more the better its AI, and rolls out of the way

| given  | when                  | then dodges in ten |
|--------|-----------------------|--------------------|
| chill  | many bursts at an ace | ~ 3                |
| sharp  | many bursts at an ace | ~ 5.5              |
| wicked | many bursts at an ace | ~ 8                |

### An ace never sees fire from behind

- given wicked
- when many bursts at its tail
- then dodges in ten = 0

### An ace that has rolled needs a second and a half before the next

- given wicked

| given seconds since the ace rolled | when                  | then dodges in ten |
|-----------------------------------:|-----------------------|--------------------|
|                                1.4 | many bursts at an ace | ~ 0                |
|                                1.6 | many bursts at an ace | ~ 8                |

### A roll takes an ace a seventh of the sky aside in under half a second

- when ace rolls
- wait 0.45
- then it slid ~ 0.14

## Getting hit

### A round, a flak burst and a plane each cost one health

| when         |
|--------------|
| a round hits |
| a burst hits |
| a plane hits |

- then health = 4
- then lives = 3

### A laser costs the whole plane

- when a laser hits
- then lives = 2

### Only what touches the plane hits it

| given aside | when         | then health |
|------------:|--------------|------------:|
|        0.03 | a round hits |           4 |
|       0.055 | a round hits |           5 |
|        0.04 | a burst hits |           4 |
|        0.06 | a burst hits |           5 |
|       0.045 | a plane hits |           4 |
|       0.085 | a plane hits |           5 |

### A laser burns a narrow lane, and there is room beside it

| given aside | when         | then lives |
|------------:|--------------|-----------:|
|        0.02 | a laser hits |          2 |
|       0.045 | a laser hits |          3 |

### A hit takes one step of the guns, but never below two

| given guns | when         | then guns |
|-----------:|--------------|----------:|
|          1 | a round hits |         1 |
|          2 | a round hits |         2 |
|          3 | a round hits |         2 |
|          5 | a round hits |         4 |

### After a hit the plane is safe for a little over a second

- when a round hits
- wait 1
- when a round hits
- then health = 4
- wait 0.2
- when a round hits
- then health = 3

### A plane that cannot be hit cannot shoot either

| given health | when         | wait |
|-------------:|--------------|-----:|
|            5 | a round hits |    0 |
|            1 | a round hits |  1.7 |

- when fire = 0.9
- then ammunition = 400
- when fire = 0.8
- then ammunition < 400

### The next plane comes after a second and a half

- given health = 1
- when a round hits

| wait | then flying |
|-----:|-------------|
|  1.5 | no          |
|  1.7 | yes         |

- then lives = 2

### The next plane is whole and rearmed, and keeps the guns

- given health = 1
- given guns = 3
- given ammunition = 5
- when a round hits
- wait 1.7
- then health = 5
- then ammunition = 400
- then guns = 3

### The next plane is safe for a second and a half

- given health = 1
- when a round hits

| wait | when         | then health |
|-----:|--------------|------------:|
|  2.9 | a round hits |           5 |
|  3.3 | a round hits |           4 |

## Second chance

As in [other arcade games](../../shared/second-chance.md), in this game's words:

- shares: second chance
  - where place is level
  - where lose the game is given lives = 1; given health = 1; when a round hits
  - where full is 3
  - where press is fire

## The sea

Boats are a gift. Islands have flak cannons.

### A boat pays forty times the level

| given level | when       | then score |
|------------:|------------|-----------:|
|           1 | shoot boat |         40 |
|           2 | shoot boat |         80 |

### The bigger the island, the more guns, the more it takes and the more it pays

| when                | then flak guns | then hits it took | then score |
|---------------------|---------------:|------------------:|-----------:|
| shoot small island  |              1 |                16 |        150 |
| shoot middle island |              2 |                28 |        260 |
| shoot large island  |              3 |                44 |        420 |

### A flak shell bursts where the plane was when it was fired: do not stay there

- given flak gun away = 0.5
- when it fires

| when        | then health |
|-------------|------------:|
| stay = 0.9  |           5 |
| stay = 1.5  |           4 |
| right = 1.5 |           5 |

### A burst is over in a moment: whoever comes back a second later flies through its smoke

- given flak gun away = 0.5
- when it fires
- when right = 1
- when left = 1
- then health = 5

### A flak gun holds its fire at a plane that is close

| given flak gun away | when     | then shells |
|--------------------:|----------|------------:|
|                 0.5 | it fires |           1 |
|                 0.2 | it fires |           0 |

### Flying over a pilot in a raft pays by the square of the kills in a row

| given kills in a row | when          | then score |
|---------------------:|---------------|-----------:|
|                    1 | fly over raft |        150 |
|                    6 | fly over raft |        600 |
|                   11 | fly over raft |       1350 |

### Boats, islands and rafts come each in their own time

| when              | then shortest wait | then longest wait |
|-------------------|--------------------|-------------------|
| many boats come   | ~ 4                | ~ 8               |
| many islands come | ~ 24               | ~ 42              |
| many rafts come   | ~ 40               | ~ 60              |

## The ace and the giant

A level ends with two fights: one quick and alone, one long.

### When enough planes are down an ace comes alone

- given enough planes are down
- wait 0.1
- then planes = 1
- then duel = yes
- wait 5
- then planes = 1

### The lone ace takes more hits against better guns, and pays six hundred more times the level

| given level | given guns | given                  | wait | when               | then hits it took | then score |
|------------:|-----------:|------------------------|-----:|--------------------|------------------:|-----------:|
|           1 |          1 | enough planes are down |  0.1 | shoot the ace down |                16 |        650 |
|           1 |          3 | enough planes are down |  0.1 | shoot the ace down |                32 |        650 |
|           2 |          5 | enough planes are down |  0.1 | shoot the ace down |                48 |       1300 |

### Beaten or not, after the ace comes the giant

- given enough planes are down
- given plane cannot be hurt
- wait 0.1

| when               | wait | then giant |
|--------------------|-----:|------------|
| shoot the ace down |  0.2 | yes        |
| let it fly         |   19 | no         |

- wait 16
- then giant = yes

### The giant comes in slowly and does not shoot until it is there

- given plane cannot be hurt
- when giant comes
- wait 3.5
- then enemy rounds = 0
- wait 2
- then enemy rounds > 0

### The giant's guns fire longer bursts on later levels, and reload after five

| given level | when        | then rounds in a burst |
|------------:|-------------|-----------------------:|
|           1 | giant comes |                      2 |
|           2 | giant comes |                      2 |
|           3 | giant comes |                      3 |
|           4 | giant comes |                      3 |
|           5 | giant comes |                      4 |
|           6 | giant comes |                      4 |
|           7 | giant comes |                      5 |

- then bursts before it reloads = 5
- then reloading takes = 2.6

### The giant's gunners learn new ways to aim

| given level | when        | then fans | then aims | then sweeps | then curtains |
|------------:|-------------|-----------|-----------|-------------|---------------|
|           1 | giant comes | yes       | no        | no          | no            |
|           2 | giant comes | yes       | no        | no          | no            |
|           3 | giant comes | yes       | yes       | no          | no            |
|           4 | giant comes | yes       | yes       | yes         | no            |
|           5 | giant comes | no        | yes       | yes         | no            |
|           6 | giant comes | no        | yes       | yes         | yes           |
|           7 | giant comes | yes       | yes       | yes         | yes           |

### The giant's guns and lasers can be shot off, for points of their own

- given level = 6
- when giant comes

| when            | then hits it took | then score |
|-----------------|------------------:|-----------:|
| shoot gun off   |                16 |        300 |
| shoot laser off |                30 |        900 |

### A laser shows its line for a second before it burns, and burns for most of one

- given level = 6
- given laser is charging

| wait | then laser burns |
|-----:|------------------|
| 1.25 | no               |
|  1.4 | yes              |
|  1.9 | yes              |
| 2.15 | no               |

### A laser burns where its line showed: whoever stays in it is lost, and there is time to fly out

- given level = 6
- given laser is charging at the plane
- when stay = 1

| when        | wait | then lives |
|-------------|-----:|-----------:|
| stay = 0.4  |  0.9 |          2 |
| right = 0.4 |  0.9 |          3 |

### A laser burns again some four seconds after it goes out

- given level = 6
- given laser is charging

| wait | then laser burns |
|-----:|------------------|
| 5.75 | no               |
| 6.45 | yes              |

### The last giant fires twice as often when half its strength is gone

- given level = 7
- when giant comes

| given strength left | then seconds between bursts |
|--------------------:|-----------------------------|
|                 0.6 | ~ 0.47                      |
|                 0.5 | ~ 0.235                     |

### A giant down pays five hundred times the level, and the next level begins

| given level | when        | when                  | then score | wait | then level |
|------------:|-------------|-----------------------|-----------:|-----:|-----------:|
|           1 | giant comes | last hit on the giant |        500 |  2.3 |          2 |
|           6 | giant comes | last hit on the giant |       3000 |  2.3 |          7 |

- then taking off = yes

### The last giant pays two thousand more, and the game is won

- given level = 7
- when giant comes
- when last hit on the giant
- then score = 5500
- then won = yes

## Over land

Only the last level leaves the sea.

### The coast comes into sight after twenty-five seconds, and flak guns line it

- given level = 7
- given plane cannot be hurt
- wait 25
- then over land = no
- wait 1.5
- then over land = yes
- then guns along the coast = 16

### A gun on the coast takes four hits and pays eighty times the level

- given level = 7
- when shoot gun on land
- then hits it took = 4
- then score = 560

## The wingman

A second player flies on the leader's wing. Staying there is the game within the game.

### A wingman may join at any time, with three planes of their own

- when wingman joins
- then wingman flies = yes
- then wingman lives = 3
- then wingman health = 5
- then lives = 3

### Kills pay twice while the wingman holds the place beside and behind, and three times after ten seconds of it

- when wingman joins

| given wingman in place | given seconds in place | when               | then score |
|------------------------|-----------------------:|--------------------|-----------:|
| no                     |                      0 | shoot down fighter |         20 |
| yes                    |                      0 | shoot down fighter |         40 |
| yes                    |                     10 | shoot down fighter |         60 |

### Holding the place pays forty points every two seconds by itself

- when wingman joins
- wait 5
- then score = 80

### Half a second out of the place is forgiven, longer starts the ten seconds again

- when wingman joins
- given seconds in place = 10

| when wingman slips out | when               | then score |
|-----------------------:|--------------------|-----------:|
|                    0.5 | shoot down fighter |         60 |
|                    0.7 | shoot down fighter |         40 |

### A gun caught arms both, a hit costs only the one who took it

- when wingman joins
- when catch gun
- wait 1.6
- when a round hits
- then guns = 2
- then wingman guns = 2
- then health = 4
- then wingman health = 5

### A pair that breaks together cannot be hit for a moment

- when wingman joins
- wait 1.6

| when           | when         | then health |
|----------------|--------------|------------:|
| wingman breaks | a round hits |           4 |
| break          | a round hits |           4 |
| both break     | a round hits |           5 |

### A wingman shot down is back after three seconds

- when wingman joins
- when wingman is shot down

| wait | then wingman flies |
|-----:|--------------------|
|  2.9 | no                 |
|  3.1 | yes                |

- then wingman lives = 2

### A wingman shot down three times stays away

- when wingman joins
- when wingman is shot down
- wait 3.1
- when wingman is shot down
- wait 3.1
- when wingman is shot down
- wait 4
- then wingman lives = 0
- then wingman flies = no

## The levels

Each ends with a bigger aeroplane. The maps show where its guns sit, tail at the top, nose and the player below.

### Each level asks for more planes, and its giant takes more

| given level | then planes to shoot down | when        | then hits the giant takes | then fighters come with it |
|------------:|--------------------------:|-------------|--------------------------:|----------------------------|
|           1 |                        30 | giant comes |                        80 | no                         |
|           2 |                        36 | giant comes |                       130 | no                         |
|           3 |                        42 | giant comes |                       190 | no                         |
|           4 |                        48 | giant comes |                       260 | no                         |
|           5 |                        54 | giant comes |                       340 | yes                        |
|           6 |                        60 | giant comes |                       430 | yes                        |
|           7 |                        72 | giant comes |                       560 | yes                        |
