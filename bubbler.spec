# Bubbler: a small dragon blows bubbles to catch the toy monsters that roam a room, then pops them, as many as it can
# at once, before the toys break out and the room turns against it.
#
# A room is twenty-six tiles wide and twenty-four high. Lengths are tiles, speeds tiles a second. Tiles are counted from 0
# at the left wall; the dragon starts on the floor at tile 1 and looks right.
#
# Without monsters of its own a rule plays in an empty room that does not end, and a monster put in it only does what
# its rule asks for.
# caught           in a bubble
# angry            faster, and harder to be near
# hat              the strawberry hat: it takes the first touch
game Bubbler
goal score
toward nearest monster, share away
risk hearts
over game over
cute round, big heads, big eyes, soft colours, gentle

rule A game starts with five hearts and a hat
  then hearts = 5
  then hat = yes
  then score = 0
  then round = 1

# ---- the dragon
# It runs and jumps well. The room does the rest: slopes, water, doors and pins.

rule The dragon runs nearly five tiles a second and jumps nearly five high
  when right = 1
  then went ~ 4.8
  when jump
  wait 1.2
  then jumped ~ 4.8

rule A platform holds from above and lets a jump through from below
  given tile = 5
  when jump
  wait 1.5
  then up = 4

rule Who falls through the hole in the floor comes back in at the ceiling
  given tile = 12
  wait 0.5
  then up > 15

rule A slope slides whoever stands on it
  given round = 2
  given on a slope down to the right
  wait 0.5
  then slides = right

rule Under a waterfall a jump is a third lower
  given round = 7
  given tile = 3 | 5
  when jump
  wait 1
  then jumped ~ 4.8 | 3.2

rule A trapdoor shakes for a moment, drops whoever is on it, and closes again
  given round = 4
  given on a trapdoor
  wait 0.5 | 0.8 | 3 | 3.4
  then trapdoor open = no | yes | yes | no

rule Pins show most of a second before they come
  given round = 4
  given pins just down
  wait 2.3 | 2.5
  then pins show = no | yes

rule Pins are up for one second in four and a half
  given round = 4
  given pins just down
  wait 2.5 | 3.3 | 4.3 | 4.5
  then pins up = no | yes | yes | no

# ---- bubbles
# A bubble catches only in the moment it is blown. After that it is a thing to pop, or to stand on.

rule A bubble flies a little over three tiles, then floats up
  when blow
  wait 0.5
  then bubble went ~ 3.6
  then bubble floats = yes

rule Four bubbles a second, no more
  when blow
  when blow
  then bubbles = 1
  wait 0.2
  when blow
  then bubbles = 2

rule A bubble catches the first monster it meets on the way out
  given walker ahead = 2 | 7
  when blow
  wait 0.5
  then caught = 1 | 0

rule A caught monster floats up faster than an empty bubble
  given floating bubble | floating catch
  wait 1
  then bubble rose ~ 1.83 | 2.58

rule Bubbles gather under the middle of the ceiling
  given bubble near the ceiling
  wait 8
  then bubble tile ~ 13

rule An empty bubble lasts nine seconds
  given floating bubble
  wait 8.8
  then bubbles = 1
  wait 0.4
  then bubbles = 0

rule Any touch pops a bubble, and a dragon that lands on it holding the jump is thrown up again
  given bubble below
  when fall holding jump | fall = 0.45
  then bubbles = 0
  then goes up = yes | no

# ---- popping
# One monster is worth a thousand. Waiting for a second, and a third, is worth far more: that is the whole game.

rule Every monster in one pop is worth twice the one before, up to the fifth
  when pop caught = 1 | 2 | 3 | 4 | 5 | 6
  then score = 1000 | 3000 | 7000 | 15000 | 31000 | 47000

rule Bubbles that touch pop together, ten points for each empty one
  when pop empty = 1 | 5
  then score = 10 | 50
  then bubbles = 0

rule Each popped monster drops a sweet, better for each one in the pop
  when pop caught = 3
  then sweets = 3
  then best sweet = 3

rule Two monsters or more in one pop let a letter of BLIP go
  when pop caught = 1 | 2 | 5
  then letters afloat = 0 | 1 | 1

rule Every room has a letter of its own, after twelve seconds
  given dragon cannot be hurt
  wait 11.8
  then letters afloat = 0
  wait 0.4
  then letters afloat = 1

rule A letter sinks through the other half of the room, waits on the floor, and is gone after some seventeen seconds
  given dragon cannot be hurt
  given tile = 20
  given seconds gone = 20
  when pop caught = 2
  wait 16 | 17.2
  then letters afloat = 1 | 0

rule A letter pays two thousand, and the whole word ten thousand more and a heart
  given letters = 0 | 2 | 3
  when catch letter
  then score = 2000 | 2000 | 12000
  then hearts = 5 | 5 | 6
  then letters = 1 | 3 | 0

rule The whole word turns every monster into a sweet
  given walker ahead = 6
  given letters = 3
  when catch letter
  then sweets = 1

rule Sweets pay, and bring back the hat
  given hat = no
  when eat sweet = 1 | 2 | 3 | 4
  then score = 500 | 1000 | 2000 | 4000
  then hat = yes

rule A dragon eats the sweet it touches, and none a tile away
  given sweet ahead = 0.65 | 1.1
  wait 0.6
  then sweets = 0 | 1

rule A sweet left lying is gone after nine seconds
  given sweet ahead = 5
  wait 8.8
  then sweets = 1
  wait 0.4
  then sweets = 0

rule A monster caught too long breaks out, angry
  given floating catch
  wait 9.8
  then caught = 1
  wait 0.4
  then caught = 0
  then angry monsters = 1

# ---- the monsters
# Four toys with four ways to be in the way. None of them hunts without a warning.

rule Each kind of monster has its own pace
  given dragon cannot be hurt
  given walker ahead | hopper ahead | ghost ahead | clever ahead = 6
  wait 4
  then fastest ~ 1.93 | 2.83 | 2.07 | 1.73

rule A hopper crouches before it leaps
  given hopper ahead = 6
  when it wants to leap
  wait 0.15
  then leaps = no
  wait 0.1
  then leaps = yes

rule The clever one jumps over a bubble that comes at it
  given clever ahead = 4
  when blow
  wait 0.1
  then jumps the bubble = yes
  wait 0.4
  then caught = 0

rule The clever one finds its way down to a dragon right below it
  given round = 2
  given clever on the ledge above
  given dragon cannot be hurt
  wait 12
  then clever is level with the dragon = yes

rule From the fourth round a walker level with the dragon rolls a rock, after winding up
  given round = 3 | 4
  given walker ahead = 8
  when it wants to throw
  wait 0.5
  then shots = 0
  wait 0.2
  then shots = 0 | 1

rule It rolls one only at a dragon within twelve tiles
  given round = 4
  given walker ahead = 9 | 14
  when it wants to throw
  wait 0.7
  then shots = 1 | 0

rule Toys set out toward the middle of the room: one who just stands in the corner has ten seconds, and less with WICKED ones
  given chill | sharp | sharp | sharp | sharp | wicked
  given round =                                    1 |  1 |  2 |  5 |  7 |  5
  then seconds until you are touched standing still >= 15 | 13 | 11 | 10 | 10 |  8
  then seconds until you are touched standing still <= 22 | 19 | 17 | 17 | 15 | 14

rule From the fifth round an angry ghost sends a spark after the dragon
  given round = 4 | 5 | 5
  given ghost ahead | ghost ahead | calm ghost ahead = 8
  when it wants to throw
  wait 0.1
  then shots = 0 | 1 | 0

rule A rock and a spark from eight tiles away give a second and a half to get clear
  given round = 5
  given walker ahead | walker ahead | ghost ahead | ghost ahead = 8
  when it wants to throw
  wait 1.45 | 2 | 1.6 | 2
  then hat = yes | no | yes | no

rule A bubble stops a shot
  given rock coming = 3
  when blow
  wait 0.5
  then shots = 0
  then hat = yes

# ---- their moods
# Left alone they have lives of their own. Every one of them is a chance to catch something standing still.

rule A cheeky one teases the dragon for a second, runs off a few tiles, and teases again
  given cheeky walker ahead = 4
  wait 0.6
  then teases = yes
  wait 0.9
  then runs off = yes
  wait 1.2
  then teases = yes

rule Two that meet stop to play more often than not, for about two seconds
  given two about to meet
  then meetings that end in play, in a hundred >= 50
  then meetings that end in play, in a hundred <= 80
  when they play
  wait 1.4 | 2.7
  then playing = 2 | 0

rule A sleeper wakes with a start when the dragon comes near
  given sleeper ahead = 16
  wait 1
  then sleeps = yes
  when come near
  wait 0.1
  then gasps = yes

rule Three or more that are near each other meet and dance for four and a half seconds
  given flock
  when dance begins
  then dancers >= 3
  wait 4.3
  then dancers >= 3
  wait 0.4
  then dancers = 0

rule One caught at the dance sends the rest running
  given flock
  when dance begins
  when catch a dancer
  wait 0.1
  then dancers = 0
  then gasps = yes
  wait 1.1
  then runs off = yes

# ---- getting hurt
# The hat forgives one touch. The heart after it does not.

rule A monster, a rock, a spark, the skull and the pins all knock the hat off
  when touch walker | touch rock | touch spark | touch skull | touch pins
  then hat = no
  then hearts = 5

rule A monster beside the dragon does not touch it: they must be within half a tile
  when walker this far off = 0.3 | 0.7
  then hat = no | yes

rule Nor does a rock that passes close by
  when rock this far off = 0.3 | 0.7
  then hat = no | yes

rule Without the hat the touch costs a heart, after a fall
  given hat = no
  when touch walker
  wait 1.3
  then hearts = 5
  wait 0.2
  then hearts = 4
  then hat = yes
  then tile = 1

rule A lost hat leaves nearly two seconds to get away
  given hat = yes
  when touch walker
  wait 1.7 | 1.9
  when touch walker
  then hat = no
  then falls = no | yes

rule A new heart comes with a hat, and three and a half seconds to get away
  given hat = no
  when touch walker
  wait 4.8 | 5
  when touch walker
  then falls = no
  then hat = yes | no

# ---- the clock
# A room is never safe for long.

rule In time every monster turns angry, and then the skull comes
  given round = 1 | 2 | 3 | 4 | 5 | 14
  then angry after ~ 70 | 67.5 | 65 | 62.5 | 60 | 60
  then skull after ~ 95 | 91.5 | 88 | 84.5 | 81 | 81

rule Anger makes a monster a third faster
  given dragon cannot be hurt
  given walker ahead = 6
  given seconds gone = 69.9
  wait 0.3
  then angry monsters = 1
  then fastest ~ 2.6

rule The skull goes straight through everything at the dragon, faster all the time
  given seconds gone = 94.9
  given dragon cannot be hurt
  wait 1.2
  then skull speed ~ 2.1
  wait 4
  then skull speed ~ 2.75
  wait 6
  then skull is at the dragon = yes

rule The better their AI, the faster the monsters, and the surer they come for the dragon
  given chill | sharp | wicked
  then pace = 0.68 | 0.8 | 0.96
  then leaps toward the dragon in a hundred >= 40 | 65 | 88
  then leaps toward the dragon in a hundred <= 60 | 85 | 100
  then walks turned toward the dragon in a hundred >= 0 | 7 | 50
  then walks turned toward the dragon in a hundred <= 12 | 25 | 70

rule Later rounds are faster, and hold a catch for less time, up to the fifth
  given round = 1 | 2 | 3 | 4 | 5 | 14
  then pace = 0.8 | 0.84 | 0.88 | 0.92 | 0.96 | 0.96
  then a catch lasts ~ 10 | 9.5 | 9 | 8.5 | 8 | 8

# ---- rounds and endings

rule A cleared room gives a heart back, up to seven
  given hearts = 4 | 5 | 6 | 7
  when clear the room
  then hearts = 5 | 6 | 7 | 7

rule The next round comes five seconds later, and the last one ends the game well
  given round = 1 | 14
  when clear the room
  wait 5.5
  then round = 2 | 14
  then won = no | yes

shares second chance
  where place is round
  where lose the game is given hearts = 1; given hat = no; when touch walker; wait 1.4
  where full is 5
  where lives is hearts

rule A second dragon may join at any time, with hearts and a score of its own
  given hearts = 2
  when second dragon joins
  then dragons = 2
  then second hearts = 5
  then hearts = 2

# ---- the rooms
# A is where the first dragon starts, B the second. The hole in floor and ceiling is always in the middle.

key = platform
key / slope down to the left
key \ slope down to the right
key _ trapdoor
key ^ pins
key ~ waterfall's top
key : waterfall
key A first dragon
key B second dragon
key w walker
key h hopper
key g ghost
key c clever

# Gentle classic warm-up where toys mingle and play.
scene Round 1: Cushion Nursery
  given round = 1
  |===========    ===========|
  |=                        =|
  |=                        =|
  |=                        =|
  |=                        =|
  |=                        =|
  |=                        =|
  |=        ========        =|
  |=                        =|
  |=                        =|
  |=  w                  w  =|
  |= =======        ======= =|
  |=                        =|
  |=                        =|
  |=        w      w        =|
  |=      ============      =|
  |=                        =|
  |=                        =|
  |=   w                w   =|
  |=  =======      =======  =|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Twin slippery slopes and the first clever toy with glasses.
scene Round 2: Frosting Slides
  given round = 2
  |===========    ===========|
  |=                        =|
  |=                        =|
  |=           c            =|
  |=                        =|
  |=                        =|
  |=                        =|
  |======\            /======|
  |=      \          /      =|
  |=       \        /       =|
  |=         w    w         =|
  |=       ==========       =|
  |=                        =|
  |=                        =|
  |=  h                  h  =|
  |======\            /======|
  |=      \          /      =|
  |=       \        /       =|
  |=        w      w        =|
  |=      ============      =|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# A shimmering central waterfall pouring through tiered platforms.
scene Round 3: Pastel Falls
  given round = 3
  |===========    ===========|
  |=           ~~           =|
  |=           ::           =|
  |=     g     ::     g     =|
  |=           ::           =|
  |=           ::           =|
  |=        w  ::  w        =|
  |=     ======::======     =|
  |=           ::           =|
  |=           ::           =|
  |=  h        ::        h  =|
  |=========   ::   =========|
  |=           ::           =|
  |=           ::           =|
  |=     w     ::     w     =|
  |=   ========::========   =|
  |=           ::           =|
  |=           ::           =|
  |=  w        ::        w  =|
  |=======     ::     =======|
  |=           ::           =|
  |=           ::           =|
  |=A          ::          B=|
  |===========    ===========|

# Timed pop-up pin traps, wobbly trapdoors, and a clever hunter.
scene Round 4: Pin Cushion Parlor
  given round = 4
  |===========    ===========|
  |=                        =|
  |=           g            =|
  |=                        =|
  |=                        =|
  |=                        =|
  |=  h        c         h  =|
  |========___====___========|
  |=                        =|
  |=                        =|
  |=      w    ^     w      =|
  |=   ==================   =|
  |=                        =|
  |=                        =|
  |=  w        h        w   =|
  |=======___======___=======|
  |=                        =|
  |=                        =|
  |=    w   ^      ^  w     =|
  |=  =========  =========  =|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Twin waterfalls splashing right onto slippery candy slides.
scene Round 5: Waterslide Park
  given round = 5
  |===========    ===========|
  |=      ~          ~      =|
  |=      :    g     :      =|
  |=      :          :      =|
  |=      :          :      =|
  |=      :          :      =|
  |=  w   :          :   w  =|
  |=====\ :   ====   : /=====|
  |=     \:          :/     =|
  |=      \          /      =|
  |=        w  h   w        =|
  |=       ==========       =|
  |=                        =|
  |=                        =|
  |=  h                  h  =|
  |=====\     ____     /=====|
  |=     \            /     =|
  |=      \          /      =|
  |=       w        w       =|
  |=     ==============     =|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Stepped shelves, trapdoor shortcuts, side slides, and two clever toys.
scene Round 6: Study Hall
  given round = 6
  |===========    ===========|
  |=                        =|
  |=                        =|
  |=    c              c    =|
  |=                        =|
  |=                        =|
  |=         w    w         =|
  |=    =====______=====    =|
  |=                        =|
  |=                        =|
  |=  h                  h  =|
  |======\            /======|
  |=      \          /      =|
  |=       \        /       =|
  |=         w    w         =|
  |=      ===______===      =|
  |=                        =|
  |=                        =|
  |=    w   ^      ^  w     =|
  |=  ========    ========  =|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Flanking waterfalls, central trap island, and drifting pandas.
scene Round 7: Twin Cascades
  given round = 7
  |===========    ===========|
  |=    ~              ~    =|
  |=    :      g       :    =|
  |=    :              :    =|
  |=    :              :    =|
  |=    :              :    =|
  |=    :   w      w   :    =|
  |==== : ============ : ====|
  |=    :              :    =|
  |=    :              :    =|
  |=  h :      ^       : h  =|
  |==== :  ==========  : ====|
  |=    :              :    =|
  |=    :              :    =|
  |=    :   w      w   :    =|
  |==== : ====____==== : ====|
  |=    :              :    =|
  |=    :              :    =|
  |=    :   ^      ^   :    =|
  |==== : ============ : ====|
  |=    :              :    =|
  |=    :              :    =|
  |=A   :              :   B=|
  |===========    ===========|

# Long slippery runs criss-crossing down the room.
scene Round 8: Zig-Zag Ski Run
  given round = 8
  |===========    ===========|
  |=                        =|
  |=                        =|
  |=           c            =|
  |=                        =|
  |=                        =|
  |=  h                  w  =|
  |=====\               =====|
  |=     \                  =|
  |=      \                 =|
  |=       \     w    h     =|
  |=        ===========     =|
  |=                        =|
  |=                        =|
  |=  w            h     w  =|
  |=               /=========|
  |=              /         =|
  |=             /          =|
  |=   w    ^   /        w  =|
  |= ===========     ========|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Central cascade with trapdoor balconies and timed pin cushions.
scene Round 9: Misty Terraces
  given round = 9
  |===========    ===========|
  |=           ~~           =|
  |=     g     ::     g     =|
  |=           ::           =|
  |=           ::           =|
  |=           ::           =|
  |=  w        ::        w  =|
  |=====___====::====___=====|
  |=           ::           =|
  |=           ::           =|
  |=     h  ^  ::  ^  h     =|
  |=   ========::========   =|
  |=           ::           =|
  |=           ::           =|
  |=  w        ::        w  =|
  |=====___====::====___=====|
  |=           ::           =|
  |=           ::           =|
  |=      w    ::    c      =|
  |=   ========::========   =|
  |=           ::           =|
  |=           ::           =|
  |=A          ::          B=|
  |===========    ===========|

# Icy slopes funneling toward platforms guarded by pin traps.
scene Round 10: Slide & Trap Funnel
  given round = 10
  |===========    ===========|
  |=                        =|
  |=     g            g     =|
  |=                        =|
  |=                        =|
  |=                        =|
  |=  h                  h  =|
  |=====\              /=====|
  |=     \            /     =|
  |=      \          /      =|
  |=        w  ^   w        =|
  |=       ==========       =|
  |=                        =|
  |=                        =|
  |=  c                  w  =|
  |=====\     ____     /=====|
  |=     \            /     =|
  |=      \          /      =|
  |=        ^      ^        =|
  |=     ==============     =|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Central fountain, wing slides, and trapdoor hops.
scene Round 11: Rainbow Fountain
  given round = 11
  |===========    ===========|
  |=           ~~           =|
  |=           ::           =|
  |=    g      ::      g    =|
  |=           ::           =|
  |=           ::           =|
  |=  h        ::        h  =|
  |=====\      ::      /=====|
  |=     \     ::     /     =|
  |=      \    ::    /      =|
  |=        w  ::  w        =|
  |=      =====::=====      =|
  |=           ::           =|
  |=           ::           =|
  |=  w        ::        w  =|
  |=====___    ::    ___=====|
  |=           ::           =|
  |=           ::           =|
  |=      h    ::    h      =|
  |=   ========::========   =|
  |=           ::           =|
  |=           ::           =|
  |=A          ::          B=|
  |===========    ===========|

# Clever toys stalking across trapdoor bookshelves.
scene Round 12: Library Labyrinth
  given round = 12
  |===========    ===========|
  |=                        =|
  |=                        =|
  |=    c              c    =|
  |=                        =|
  |=                        =|
  |=         h    h         =|
  |=  ======___==___======  =|
  |=                        =|
  |=                        =|
  |=  w     ^      ^     w  =|
  |==========      ==========|
  |=                        =|
  |=                        =|
  |=         w    c         =|
  |=    =====______=====    =|
  |=                        =|
  |=                        =|
  |=  w   ^          ^   w  =|
  |==========      ==========|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Double waterfalls, crossing slides, and snappy traps.
scene Round 13: Avalanche Falls
  given round = 13
  |===========    ===========|
  |=       ~        ~       =|
  |=       :   g    :       =|
  |=       :        :       =|
  |=       :        :       =|
  |=       :        :       =|
  |=  w    :        :    w  =|
  |======\ :  ====  : /======|
  |=      \:        :/      =|
  |=       \        /       =|
  |=  h     w  ^   w     h  =|
  |====    ==========    ====|
  |=                        =|
  |=                        =|
  |=      w          c      =|
  |=    ====\      /====    =|
  |=         \    /         =|
  |=          \  /          =|
  |=  w    ^        ^    w  =|
  |=========        =========|
  |=                        =|
  |=                        =|
  |=A                      B=|
  |===========    ===========|

# Slopes, waterfall, trapdoors, pin cushions, and the full cast.
scene Round 14: Grand Plushie Finale
  given round = 14
  |===========    ===========|
  |=           ~~           =|
  |=    g      ::      g    =|
  |=           ::           =|
  |=           ::           =|
  |=           ::           =|
  |=  w        ::        w  =|
  |=====\      ::      /=====|
  |=     \     ::     /     =|
  |=      \    ::    /      =|
  |=        h  ::  c        =|
  |=      =====::=====      =|
  |=           ::           =|
  |=           ::           =|
  |=  w        ::        h  =|
  |=====___====::====___=====|
  |=           ::           =|
  |=           ::           =|
  |=      ^    ::    ^      =|
  |=   ========::========   =|
  |=           ::           =|
  |=           ::           =|
  |=A          ::          B=|
  |===========    ===========|
