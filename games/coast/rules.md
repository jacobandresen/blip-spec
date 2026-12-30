# Coast

Drive an open car from town to town against the clock, through traffic, past five checkpoints and by whichever
road you choose at each fork.

Its roads are in [levels.md](levels.md).

- goal: score
- risk: damage rises
- over: trip is over
- cute: soft colours, gentle

The road has three lanes: two go the car's way, and in the left one the others come the other way. Distances along the
road are metres, across it lanes; speeds are kilometres an hour. Damage goes from 0 to 1, and 1 is a wreck.

A rule plays on the first stage with the car moving freely, on a straight and level road without traffic, unless the
rule says otherwise.

| Word         | Means                                                    |
|--------------|----------------------------------------------------------|
| clock        | the seconds left                                         |
| extra points | all but those for the distance                           |
| aside        | how far beside the car's middle a thing on the road lies |

## At the start

### A trip starts with the clock already short and one bottle of nitrous

- then stage = 1
- then clock ~ 45.8
- then bottles = 1
- then damage = 0
- then score = 0

### Three lights count down before the car may go

- given at the lights
- when gas = 2.9
- then speed = 0
- then clock ~ 45.8
- when gas = 1
- then speed > 0

## The car

Gas, brake and a wheel. It is quick, and quicker than its tyres.

### The car is at half its speed in two seconds and at its top in seven

| when gas | then speed |
|---------:|------------|
|      2.3 | ~ 145      |
|        8 | ~ 290      |

### The brake stops the car from top speed in two seconds, also with the gas down

- given speed = 290

| when                        |
|-----------------------------|
| brake = 1                   |
| brake with the gas down = 1 |

- then speed ~ 145
- when brake = 1.2
- then speed = 0

### Without gas the car rolls on, and slows little by little

- given speed = 290
- when let it roll = 2
- then speed ~ 249

### The wheel does more at speed

| given speed | when right | then went across |
|------------:|-----------:|------------------|
|         290 |        0.5 | ~ 1.1            |
|          48 |        0.5 | ~ 0.5            |

## Bends

A bend pushes the car outward, and much harder at speed. Brake before it: too fast costs more than braking does.

### Twice the speed pushes four times as hard

- given bend to the right = 3

| given speed | when keep the speed | then pushed left |
|------------:|--------------------:|------------------|
|         145 |                 0.5 | ~ 0.21           |
|         290 |                 0.5 | ~ 0.83           |

### At top speed the wheel holds a bend of four, and in a sharper one the car runs wide and loses speed

| given bend to the right | given speed | when right with gas | then tyres squeal | then runs wide | then loses speed |
|------------------------:|------------:|--------------------:|-------------------|----------------|------------------|
|                       3 |         290 |                   1 | no                | no             | no               |
|                       5 |         290 |                   1 | yes               | yes            | yes              |

## Off the road

The road forgives. What stands beside it does not.

### The shoulder and the grass slow the car down

- given speed = 290

| given           | when gas | then speed |
|-----------------|---------:|-----------:|
| on the shoulder |        2 |        174 |
| on the grass    |        2 |         87 |

### A crash into something solid damages the car

- given speed = 290
- when hit a tree
- then damage ~ 0.45

### A crashed car spins for a second and a half, and is put back on the road

- given speed = 290
- when hit a tree
- wait 1.4
- then spins = yes
- then speed = 0
- wait 0.2
- then spins = no
- then on the road = yes

### A slower crash does less harm

- given speed = 145
- when hit a tree
- then damage ~ 0.3

### Along the water a rail keeps the car on the land, for a little paint and speed

- given speed = 290
- when scrape the rail
- then damage ~ 0.04
- then speed ~ 238
- then spins = no

## Damage

A knocked car drives on, but worse.

### Damage takes up to a quarter of the top speed

| given damage | when gas in its lane | then speed |
|-------------:|---------------------:|------------|
|          0.2 |                   10 | ~ 275      |
|          0.8 |                   10 | ~ 232      |

### Damage also pulls the car to the side that was hit

- given damage = 0.8
- given speed = 290
- when keep the speed = 1
- then went across ~ 0.44

### A wreck ends the trip where it stands

- given speed = 290
- given damage = 0.7
- when hit a tree
- wait 0.1
- then trip is over = yes
- then speed = 0

## Nitrous

Twice the top speed for six seconds. Where to spend it is the question.

### A bottle doubles the top speed for six seconds, and then the car eases back

- given speed = 290
- when nitrous
- when gas = 3
- then speed > 570
- when gas = 2.9
- then speed > 570
- when gas = 6
- then speed = 290

### One bottle burns at a time, and the brake puts it out

- given bottles = 2
- when nitrous
- when nitrous
- then bottles = 1
- when brake = 0.1
- when gas = 0.1
- when nitrous
- then bottles = 0

### A bottle on the road is worth five hundred points, and the car holds three

| given bottles | when              | then bottles | then extra points |
|--------------:|-------------------|-------------:|------------------:|
|             1 | drive over bottle |            2 |               500 |
|             3 | drive over bottle |            3 |                 0 |

## Traffic

The others keep to their lanes and show what they mean to do. Passing close pays, touching costs.

### A knock from behind slows the car below the other one's pace, and leaves it a moment without control

- given speed = 290
- given car ahead at = 116
- when drive into it
- then speed ~ 87
- then has control = no
- wait 0.6
- then has control = yes

### The smaller the difference in speed, the smaller the harm

- given speed = 290

| given car ahead at | when          | then damage |
|-------------------:|---------------|-------------|
|                116 | drive into it | ~ 0.27      |
|                261 | drive into it | ~ 0.12      |

### After a knock the car cannot be hit again for two seconds

- given speed = 290
- given car ahead at = 116
- when drive into it

| wait | when                      | then knocks |
|-----:|---------------------------|------------:|
|  1.9 | another car is in the way |           1 |
|  2.3 | another car is in the way |           2 |

### Meeting a car head on is a crash, and the car comes back in its own lane

- given speed = 290
- given oncoming car ahead
- when drive into it
- then spins = yes
- then damage ~ 0.45
- wait 1.6
- then lane = 2

### An oncoming driver who finds the car in the way warns, brakes and edges over

- given speed = 145
- given oncoming car ahead
- when keep the speed = 0.8
- then it warns = no
- when keep the speed = 0.8
- then it warns = yes
- then it edges over = yes
- then its speed < 100

### A car signals for more than a second before it changes lanes

- given another car far ahead
- when it wants to change lanes
- wait 1.3
- then it signals = yes
- then it moves over = no
- wait 0.3
- then it moves over = yes

### A car takes a second to change lanes

- given another car far ahead
- when it wants to change lanes
- wait 2.7
- then its lane = 3

### The better their AI, the sooner drivers change lanes again

| given  | given lane | given                 | when                     | wait | then it keeps to its lane for |
|--------|-----------:|-----------------------|--------------------------|-----:|------------------------------:|
| chill  |          2 | another car far ahead | it wants to change lanes |  2.7 |                     4 to 12.3 |
| sharp  |          2 | another car far ahead | it wants to change lanes |  2.7 |                    2.6 to 8.2 |
| wicked |          3 | another car far ahead | it wants to change lanes |  2.7 |                    1.2 to 4.1 |

### No car drives through another: whoever comes up behind brakes in time, and nobody appears inside anybody

| given  |
|--------|
| chill  |
| sharp  |
| wicked |

- then cars that drive through one another = 0

### CHILL drivers only get out of your way, SHARP ones change lanes as they like, and WICKED ones only get into it

| given  | given lane | given                 | when                     | then it signals |
|--------|-----------:|-----------------------|--------------------------|-----------------|
| chill  |          2 | another car far ahead | it wants to change lanes | yes             |
| chill  |          3 | another car far ahead | it wants to change lanes | no              |
| sharp  |          2 | another car far ahead | it wants to change lanes | yes             |
| sharp  |          3 | another car far ahead | it wants to change lanes | yes             |
| wicked |          2 | another car far ahead | it wants to change lanes | no              |
| wicked |          3 | another car far ahead | it wants to change lanes | yes             |

### A signalling car waits as long as you are beside it

- given another car far ahead
- when it wants to change lanes
- when stay beside it = 4
- then it signals = yes
- then it moves over = no

## Points

Distance pays a little all the time. The big sums are for nerve, and for getting there.

### Every metre is ten points

- when gas = 5
- then points for a metre ~ 10

### Passing a car by less than a fifth of a lane pays three hundred, at speed

| given speed | when pass with room | then extra points |
|------------:|--------------------:|------------------:|
|         290 |                 0.1 |               300 |
|         290 |                 0.3 |                 0 |
|         145 |                 0.1 |                 0 |

### Every three close passes without a knock are worth one more time, up to five

| given close passes in a row | given speed | when pass with room | then extra points |
|----------------------------:|------------:|--------------------:|------------------:|
|                           2 |         290 |                 0.1 |               300 |
|                           3 |         290 |                 0.1 |               600 |
|                          12 |         290 |                 0.1 |              1500 |
|                          30 |         290 |                 0.1 |              1500 |

### A knock starts the close passes again

- given close passes in a row = 9
- given speed = 290
- given car ahead at = 116
- when drive into it
- then close passes in a row = 0

### A postcard on the road is two thousand

- when drive over postcard
- then extra points = 2000

### The car takes along what it drives over, and nothing half a lane and more to its side

| given aside | when                | then extra points |
|------------:|---------------------|------------------:|
|         0.4 | drive over bottle   |               500 |
|        0.56 | drive over bottle   |                 0 |
|         0.4 | drive over postcard |              2000 |
|        0.56 | drive over postcard |                 0 |

### The first quarter mile is timed, and under seven and a half seconds pays a thousand

| when                                | then quarter mile took | then extra points |
|-------------------------------------|------------------------|------------------:|
| drive the quarter mile              | ~ 7.8                  |                 0 |
| drive the quarter mile with nitrous | ~ 5.4                  |              1000 |

## Forks and checkpoints

At the end of each stage the road splits. Left is the gentler way, right the harder one.

### The side the car is on chooses the next stage

| when                | then stage |
|---------------------|-----------:|
| take the left fork  |          2 |
| take the right fork |          3 |

### Whoever cannot choose hits the sign between the roads

- given speed = 100
- when drive at the sign
- then spins = yes

### A checkpoint adds its stage's seconds, and ten thousand points for each stage passed

| given stage | when               | then clock gained | then extra points |
|------------:|--------------------|-------------------|------------------:|
|           1 | take the left fork | ~ 44.9            |             10000 |
|           3 | take the left fork | ~ 46.6            |             20000 |
|           8 | take the left fork | ~ 45.8            |             40000 |

### A checkpoint also mends some of the damage

| given damage | when               | then damage |
|-------------:|--------------------|-------------|
|          0.5 | take the left fork | ~ 0.2       |
|          0.2 | take the left fork | ~ 0         |

## The end of the trip

### When the clock runs out, the car rolls to a stop and the trip is over

- given clock = 1
- when gas = 0.9
- then trip is over = no
- when gas = 0.2
- then trip is over = yes
- wait 4.1
- then results are up = yes

### At the destination every second left is a thousand points

- given stage = 11
- given clock = 19.5
- when reach the goal
- then arrived = yes
- then extra points = 20000
- wait 5.1
- then results are up = yes

### Five stages make a trip, and a clean drive makes every one of them in time

| when drive the trip with right turns | then stage |
|-------------------------------------:|-----------:|
|                                    0 |         11 |
|                                    1 |         12 |
|                                    2 |         13 |
|                                    3 |         14 |
|                                    4 |         15 |

- then arrived = yes
- then stages driven = 5
- then clock > 0
- then the queen of the road passed = yes

### Whoever only holds the gas has wrecked the car within about a kilometre

- then kilometres with only the gas down = 0.8 to 1.1

### Whoever steers but neither brakes nor passes anybody does not reach the first checkpoint

| given  | then kilometres down the middle without the brake |
|--------|--------------------------------------------------:|
| chill  |                                        1.5 to 3.1 |
| sharp  |                                        1.5 to 3.1 |
| wicked |                                        0.7 to 1.5 |

## The stages

Fifteen, in five rows: one to begin, then two to choose from, up to five destinations.

### Harder stages have more and faster cars, and seconds to match

| given stage | then kilometres | then seconds for the clock | then cars in a kilometre | then slowest car | then fastest car | then postcards |
|------------:|-----------------|----------------------------|--------------------------|------------------|------------------|---------------:|
|           1 | ~ 3.04          | ~ 45.8                     | ~ 6.0                    | ~ 110            | ~ 160            |              2 |
|           2 | ~ 3.27          | ~ 44.9                     | ~ 7.4                    | ~ 116            | ~ 168            |              3 |
|           3 | ~ 3.22          | ~ 44.9                     | ~ 8.2                    | ~ 116            | ~ 168            |              3 |
|           4 | ~ 3.52          | ~ 50.2                     | ~ 7.4                    | ~ 110            | ~ 160            |              3 |
|           5 | ~ 3.40          | ~ 46.6                     | ~ 8.9                    | ~ 116            | ~ 168            |              3 |
|           6 | ~ 3.02          | ~ 42.2                     | ~ 11.2                   | ~ 110            | ~ 162            |              3 |
|           7 | ~ 3.05          | ~ 42.2                     | ~ 13.4                   | ~ 116            | ~ 174            |              3 |
|           8 | ~ 3.37          | ~ 52.8                     | ~ 10.4                   | ~ 104            | ~ 151            |              3 |
|           9 | ~ 3.08          | ~ 44.9                     | ~ 10.4                   | ~ 116            | ~ 168            |              3 |
|          10 | ~ 3.68          | ~ 53.7                     | ~ 11.9                   | ~ 122            | ~ 174            |              3 |
|          11 | ~ 3.11          | ~ 39.6                     | ~ 10.4                   | ~ 110            | ~ 162            |              3 |
|          12 | ~ 3.50          | ~ 45.8                     | ~ 11.2                   | ~ 110            | ~ 160            |              3 |
|          13 | ~ 3.48          | ~ 45.8                     | ~ 11.9                   | ~ 116            | ~ 168            |              3 |
|          14 | ~ 3.55          | ~ 47.5                     | ~ 11.9                   | ~ 116            | ~ 168            |              3 |
|          15 | ~ 3.79          | ~ 51.0                     | ~ 14.9                   | ~ 122            | ~ 180            |              3 |

### Two stages meet in the next one, and the last five are the ends

| given stage | then left leads to | then right leads to |
|------------:|--------------------|---------------------|
|           1 | 2                  | 3                   |
|           2 | 4                  | 5                   |
|           3 | 5                  | 6                   |
|           4 | 7                  | 8                   |
|           5 | 8                  | 9                   |
|           6 | 9                  | 10                  |
|           7 | 11                 | 12                  |
|           8 | 12                 | 13                  |
|           9 | 13                 | 14                  |
|          10 | 14                 | 15                  |
|          11 | none               | none                |
|          12 | none               | none                |
|          13 | none               | none                |
|          14 | none               | none                |
|          15 | none               | none                |

### Water lies beside the coast stages

| given stage | then water on the left | then water on the right |
|------------:|------------------------|-------------------------|
|           1 | yes                    | no                      |
|           2 | yes                    | no                      |
|           3 | no                     | no                      |
|           4 | no                     | yes                     |
|           5 | no                     | no                      |
|           6 | no                     | no                      |
|           7 | yes                    | yes                     |
|           8 | yes                    | no                      |
|           9 | no                     | no                      |
|          10 | no                     | no                      |
|          11 | yes                    | yes                     |
|          12 | no                     | yes                     |
|          13 | yes                    | no                      |
|          14 | no                     | no                      |
|          15 | no                     | yes                     |
