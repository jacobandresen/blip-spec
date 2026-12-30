# Coast: drive an open car from town to town against the clock, through traffic, past five checkpoints and by whichever
# road you choose at each fork.
#
# The road has three lanes: two go the car's way, and in the left one the others come the other way. Distances along the
# road are metres, across it lanes; speeds are kilometres an hour. Damage goes from 0 to 1, and 1 is a wreck.
#
# A rule plays on the first stage with the car moving freely, on a straight and level road without traffic, unless the
# rule says otherwise.
# clock            the seconds left
# extra points     all but those for the distance
# aside            how far beside the car's middle a thing on the road lies
game Coast
goal score
risk damage rises
over trip is over
cute soft colours, gentle

rule A trip starts with the clock already short and one bottle of nitrous
  then stage = 1
  then clock ~ 45.8
  then bottles = 1
  then damage = 0
  then score = 0

rule Three lights count down before the car may go
  given at the lights
  when gas = 2.9
  then speed = 0
  then clock ~ 45.8
  when gas = 1
  then speed > 0

# ---- the car
# Gas, brake and a wheel. It is quick, and quicker than its tyres.

rule The car is at half its speed in two seconds and at its top in seven
  when gas = 2.3 | 8
  then speed ~ 145 | 290

rule The brake stops the car from top speed in two seconds, also with the gas down
  given speed = 290
  when brake | brake with the gas down = 1
  then speed ~ 145
  when brake = 1.2
  then speed = 0

rule Without gas the car rolls on, and slows little by little
  given speed = 290
  when let it roll = 2
  then speed ~ 249

rule The wheel does more at speed
  given speed = 290 | 48
  when right = 0.5
  then went across ~ 1.1 | 0.5

# ---- bends
# A bend pushes the car outward, and much harder at speed. Brake before it: too fast costs more than braking does.

rule Twice the speed pushes four times as hard
  given bend to the right = 3
  given speed = 145 | 290
  when keep the speed = 0.5
  then pushed left ~ 0.21 | 0.83

rule At top speed the wheel holds a bend of four, and in a sharper one the car runs wide and loses speed
  given bend to the right = 3 | 5
  given speed = 290
  when right with gas = 1
  then tyres squeal = no | yes
  then runs wide = no | yes
  then loses speed = no | yes

# ---- off the road
# The road forgives. What stands beside it does not.

rule The shoulder and the grass slow the car down
  given speed = 290
  given on the shoulder | on the grass
  when gas = 2
  then speed = 174 | 87

rule A crash into something solid damages the car
  given speed = 290
  when hit a tree
  then damage ~ 0.45

rule A crashed car spins for a second and a half, and is put back on the road
  given speed = 290
  when hit a tree
  wait 1.4
  then spins = yes
  then speed = 0
  wait 0.2
  then spins = no
  then on the road = yes

rule A slower crash does less harm
  given speed = 145
  when hit a tree
  then damage ~ 0.3

rule Along the water a rail keeps the car on the land, for a little paint and speed
  given speed = 290
  when scrape the rail
  then damage ~ 0.04
  then speed ~ 238
  then spins = no

# ---- damage
# A knocked car drives on, but worse.

rule Damage takes up to a quarter of the top speed
  given damage = 0.2 | 0.8
  when gas in its lane = 10
  then speed ~ 275 | 232

rule Damage also pulls the car to the side that was hit
  given damage = 0.8
  given speed = 290
  when keep the speed = 1
  then went across ~ 0.44

rule A wreck ends the trip where it stands
  given speed = 290
  given damage = 0.7
  when hit a tree
  wait 0.1
  then trip is over = yes
  then speed = 0

# ---- nitrous
# Twice the top speed for six seconds. Where to spend it is the question.

rule A bottle doubles the top speed for six seconds, and then the car eases back
  given speed = 290
  when nitrous
  when gas = 3
  then speed > 570
  when gas = 2.9
  then speed > 570
  when gas = 6
  then speed = 290

rule One bottle burns at a time, and the brake puts it out
  given bottles = 2
  when nitrous
  when nitrous
  then bottles = 1
  when brake = 0.1
  when gas = 0.1
  when nitrous
  then bottles = 0

rule A bottle on the road is worth five hundred points, and the car holds three
  given bottles = 1 | 3
  when drive over bottle
  then bottles = 2 | 3
  then extra points = 500 | 0

# ---- traffic
# The others keep to their lanes and show what they mean to do. Passing close pays, touching costs.

rule A knock from behind slows the car below the other one's pace, and leaves it a moment without control
  given speed = 290
  given car ahead at = 116
  when drive into it
  then speed ~ 87
  then has control = no
  wait 0.6
  then has control = yes

rule The smaller the difference in speed, the smaller the harm
  given speed = 290
  given car ahead at = 116 | 261
  when drive into it
  then damage ~ 0.27 | 0.12

rule After a knock the car cannot be hit again for two seconds
  given speed = 290
  given car ahead at = 116
  when drive into it
  wait 1.9 | 2.3
  when another car is in the way
  then knocks = 1 | 2

rule Meeting a car head on is a crash, and the car comes back in its own lane
  given speed = 290
  given oncoming car ahead
  when drive into it
  then spins = yes
  then damage ~ 0.45
  wait 1.6
  then lane = 2

rule An oncoming driver who finds the car in the way warns, brakes and edges over
  given speed = 145
  given oncoming car ahead
  when keep the speed = 0.8
  then it warns = no
  when keep the speed = 0.8
  then it warns = yes
  then it edges over = yes
  then its speed < 100

rule A car signals for more than a second before it changes lanes
  given another car far ahead
  when it wants to change lanes
  wait 1.3
  then it signals = yes
  then it moves over = no
  wait 0.3
  then it moves over = yes

rule A car takes a second to change lanes
  given another car far ahead
  when it wants to change lanes
  wait 2.7
  then its lane = 3

rule The better their AI, the sooner drivers change lanes again
  given chill | sharp | wicked
  given lane = 2 | 2 | 3
  given another car far ahead
  when it wants to change lanes
  wait 2.7
  then it keeps to its lane for >= 4 | 2.6 | 1.2
  then it keeps to its lane for <= 12.3 | 8.2 | 4.1

rule No car drives through another: whoever comes up behind brakes in time, and nobody appears inside anybody
  given chill | sharp | wicked
  then cars that drive through one another = 0

rule CHILL drivers only get out of your way, SHARP ones change lanes as they like, and WICKED ones only get into it
  given chill | chill | sharp | sharp | wicked | wicked
  given lane = 2 | 3 | 2 | 3 | 2 | 3
  given another car far ahead
  when it wants to change lanes
  then it signals = yes | no | yes | yes | no | yes

rule A signalling car waits as long as you are beside it
  given another car far ahead
  when it wants to change lanes
  when stay beside it = 4
  then it signals = yes
  then it moves over = no

# ---- points
# Distance pays a little all the time. The big sums are for nerve, and for getting there.

rule Every metre is ten points
  when gas = 5
  then points for a metre ~ 10

rule Passing a car by less than a fifth of a lane pays three hundred, at speed
  given speed = 290 | 290 | 145
  when pass with room = 0.1 | 0.3 | 0.1
  then extra points = 300 | 0 | 0

rule Every three close passes without a knock are worth one more time, up to five
  given close passes in a row = 2 | 3 | 12 | 30
  given speed = 290
  when pass with room = 0.1
  then extra points = 300 | 600 | 1500 | 1500

rule A knock starts the close passes again
  given close passes in a row = 9
  given speed = 290
  given car ahead at = 116
  when drive into it
  then close passes in a row = 0

rule A postcard on the road is two thousand
  when drive over postcard
  then extra points = 2000

rule The car takes along what it drives over, and nothing half a lane and more to its side
  given aside =             0.4 |              0.56 |                 0.4 |                0.56
  when        drive over bottle | drive over bottle | drive over postcard | drive over postcard
  then extra points = 500 | 0 | 2000 | 0

rule The first quarter mile is timed, and under seven and a half seconds pays a thousand
  when drive the quarter mile | drive the quarter mile with nitrous
  then quarter mile took ~ 7.8 | 5.4
  then extra points = 0 | 1000

# ---- forks and checkpoints
# At the end of each stage the road splits. Left is the gentler way, right the harder one.

rule The side the car is on chooses the next stage
  when take the left fork | take the right fork
  then stage = 2 | 3

rule Whoever cannot choose hits the sign between the roads
  given speed = 100
  when drive at the sign
  then spins = yes

rule A checkpoint adds its stage's seconds, and ten thousand points for each stage passed
  given stage = 1 | 3 | 8
  when take the left fork
  then clock gained ~ 44.9 | 46.6 | 45.8
  then extra points = 10000 | 20000 | 40000

rule A checkpoint also mends some of the damage
  given damage = 0.5 | 0.2
  when take the left fork
  then damage ~ 0.2 | 0

# ---- the end of the trip

rule When the clock runs out, the car rolls to a stop and the trip is over
  given clock = 1
  when gas = 0.9
  then trip is over = no
  when gas = 0.2
  then trip is over = yes
  wait 4.1
  then results are up = yes

rule At the destination every second left is a thousand points
  given stage = 11
  given clock = 19.5
  when reach the goal
  then arrived = yes
  then extra points = 20000
  wait 5.1
  then results are up = yes

rule Five stages make a trip, and a clean drive makes every one of them in time
  when drive the trip with right turns = 0 | 1 | 2 | 3 | 4
  then arrived = yes
  then stages driven = 5
  then stage = 11 | 12 | 13 | 14 | 15
  then clock > 0
  then the queen of the road passed = yes

rule Whoever only holds the gas has wrecked the car within about a kilometre
  then kilometres with only the gas down >= 0.8
  then kilometres with only the gas down <= 1.1

rule Whoever steers but neither brakes nor passes anybody does not reach the first checkpoint
  given chill | sharp | wicked
  then kilometres down the middle without the brake >= 1.5 | 1.5 | 0.7
  then kilometres down the middle without the brake <= 3.1 | 3.1 | 1.5

# ---- the stages
# Fifteen, in five rows: one to begin, then two to choose from, up to five destinations.
#
# The maps show the road from left to right, a mark for each stretch. Above the middle line it bends right and below it
# left, farther out for a sharper bend: gentle, middling, and sharp enough for the brake.

rule Harder stages have more and faster cars, and seconds to match
  given stage =                   1 |    2 |    3 |    4 |    5 |    6 |    7 |    8 |    9 |   10 |   11 |   12 |   13 |   14 |   15
  then kilometres ~            3.04 | 3.27 | 3.22 | 3.52 | 3.40 | 3.02 | 3.05 | 3.37 | 3.08 | 3.68 | 3.11 | 3.50 | 3.48 | 3.55 | 3.79
  then seconds for the clock ~ 45.8 | 44.9 | 44.9 | 50.2 | 46.6 | 42.2 | 42.2 | 52.8 | 44.9 | 53.7 | 39.6 | 45.8 | 45.8 | 47.5 | 51.0
  then cars in a kilometre ~    6.0 |  7.4 |  8.2 |  7.4 |  8.9 | 11.2 | 13.4 | 10.4 | 10.4 | 11.9 | 10.4 | 11.2 | 11.9 | 11.9 | 14.9
  then slowest car ~            110 |  116 |  116 |  110 |  116 |  110 |  116 |  104 |  116 |  122 |  110 |  110 |  116 |  116 |  122
  then fastest car ~            160 |  168 |  168 |  160 |  168 |  162 |  174 |  151 |  168 |  174 |  162 |  160 |  168 |  168 |  180
  then postcards =                2 |    3 |    3 |    3 |    3 |    3 |    3 |    3 |    3 |    3 |    3 |    3 |    3 |    3 |    3

rule Two stages meet in the next one, and the last five are the ends
  given stage =         1 | 2 | 3 | 4 | 5 |  6 |  7 |  8 |  9 | 10 |   11 |   12 |   13 |   14 |   15
  then left leads to =  2 | 4 | 5 | 7 | 8 |  9 | 11 | 12 | 13 | 14 | none | none | none | none | none
  then right leads to = 3 | 5 | 6 | 8 | 9 | 10 | 12 | 13 | 14 | 15 | none | none | none | none | none

rule Water lies beside the coast stages
  given stage =               1 |   2 |  3 |   4 |  5 |  6 |   7 |   8 |  9 | 10 |  11 |  12 |  13 | 14 |  15
  then water on the left =  yes | yes | no |  no | no | no | yes | yes | no | no | yes |  no | yes | no |  no
  then water on the right =  no |  no | no | yes | no | no | yes |  no | no | no | yes | yes |  no | no | yes

key - level
key / uphill
key \ downhill

# Along the harbour, to learn the car.
scene Stage 1: Salthaven
  given stage = 1
  |               |
  |     /         |
  | -      / -    |
  |- / - \  \  \ -|
  |   \       / - |
  |       -       |
  |               |

# Through the dunes: long, easy bends.
scene Stage 2: Dune Road
  given stage = 2
  |              |
  |          /   |
  |   -  -       |
  |- \ /  /\  \ -|
  | /       -  - |
  |     \        |
  |              |

# Over the hills among the wind turbines, quicker and blinder.
scene Stage 3: Windmoor
  given stage = 3
  |               |
  |  /   -      \ |
  |          \    |
  |/\  /\ / /  / -|
  |               |
  |   \    \  -   |
  |               |

# Where the cliff road starts to want the brake.
scene Stage 4: Gull Cliffs
  given stage = 4
  |     \      -  |
  | -       \     |
  |               |
  |/ \ -   -  \ - |
  |      -       -|
  |          /    |
  |   /   /       |

# Short bends, one after the other, between the pines.
scene Stage 5: Pinewood
  given stage = 5
  |           /    |
  | / -  -  \      |
  |              - |
  |-    \  /    -  |
  |               -|
  |  \ /  -  -     |
  |            \   |

# Orchards and crests, and more cars.
scene Stage 6: Apple Vale
  given stage = 6
  |               |
  |       -       |
  |  /        \   |
  |/\ \ /\ / / - \|
  |    -        / |
  |         \     |
  |               |

# Almost straight over the water, with nowhere to leave the road.
scene Stage 7: Seven Bridges
  given stage = 7
  |             |
  |             |
  | \   -   /   |
  |/ - \ / - \ -|
  |   /   \   - |
  |             |
  |             |

# The tightest bends of all, through a small town.
scene Stage 8: Lantern Bay
  given stage = 8
  | -   /      /    |
  |         \     - |
  |                 |
  |- / - \ /  -  - -|
  |                 |
  |          -      |
  |   \   -     \   |

# The highest crests: cars come up out of nothing.
scene Stage 9: Chalk Downs
  given stage = 9
  |               |
  |  /   -   \    |
  |               |
  |/\ \ \ /\  /\ -|
  |               |
  |    /    /   - |
  |               |

# Long bends that never let go.
scene Stage 10: Heather Ridge
  given stage = 10
  |       \    |
  | \  /     \ |
  |            |
  |/  \  /  / -|
  |            |
  |  /         |
  |     \  -   |

# The gentlest end: palms on both sides.
scene Stage 11: Sunset Isle
  given stage = 11
  |            |
  |          - |
  |   -   /    |
  |- \ / - \  -|
  | /       -  |
  |     \      |
  |            |

# Out along the cliffs to the lighthouse.
scene Stage 12: Lighthouse Point
  given stage = 12
  | \  -      \   |
  |        /      |
  |               |
  |/  \   -  / - -|
  |     /         |
  |         \   - |
  |  /   \        |

# Round the lake and through the woods.
scene Stage 13: Silver Lake
  given stage = 13
  |         /    |
  |  \  -        |
  |            - |
  |-  /  / -  - -|
  |              |
  | /  \  \      |
  |          \   |

# Up one side of a mountain and down the other.
scene Stage 14: Skylark Peak
  given stage = 14
  |    /  \       |
  | /        \  \ |
  |               |
  |/  \  \  /  / -|
  |               |
  |           \   |
  |  /  /  \      |

# The hardest end: into town among all the others.
scene Stage 15: Golden Marina
  given stage = 15
  |    /  \  \    |
  | /             |
  |             \ |
  |-  -  /  /  / -|
  |               |
  |  \        -   |
  |     \  -      |
