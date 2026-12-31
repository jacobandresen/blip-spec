# What we have learned about the measures

What was tried, what works and what does not, with the numbers. [FUN.md](FUN.md) says how each measure is taken. Add to this file when
something is learnt, also when it failed; correct what turns out to be wrong. Last changed 2026-12-31.

Until that day some of this was tried on four small invented games, called sketches. They are gone (LOG 21): what was learnt on them alone is marked
*sketches*, and counts less.

**What we are after: few rules, much skill.** A game that is easy to learn and hard to master. When measures pull apart, skill
decides, then simplicity; and a change must grow from the game as it is.

## In short

| Question | Answer so far | How sure |
|---|---|---|
| Are games with more on screen more fun? | No. Over the fourteen games there is no connection (-0.13) | fair: 14 games, 3 seeds, played by bots |
| Does the number of things matter within one game? | Yes, and what they do matters more: one hunter is best, about eight harmless movers | *sketches* |
| Are games with more rules more fun? | No sign of it (-0.20, could be chance) | weak |
| Which measures fight each other? | Skill against fair difficulty, when the pressure goes up | *sketches* |
| Can one player that knows no game measure them all? | Yes, 14 C64 games. It must have every move the rules name, and it sees only 2.4 s ahead | fair: 3 seeds |
| Do Blip and breadbin agree on which games are fun? | Yes: 0.90 when the same players play both (LOG 29, 38), so the measures see the game, not the program | good: 14 games, 3 seeds |
| Can a tool see that a game is cute? | Not from its pixels. Five signs a person can check do it | the signs are one judgement each |

## Things on screen

A thing is what the player may have to act on at once: an opponent, a danger, a prize, a target. A formation that moves as one is one.

**The same game with more and more of one thing** (*sketches*; 8 seeds, 120 s). The two differ only in
whether the thing paces to and fro or comes after you:

| At the start | 0 | 1 | 2 | 4 | 8 | 12 | 16 | 24 |
|---|---|---|---|---|---|---|---|---|
| fun with rocks that pace | 0.59 | 0.79 | 0.82 | 0.84 | 0.90 | 0.89 | 0.88 | 0.91 |
| fun with hunters | 0.59 | **0.97** | 0.89 | 0.87 | 0.75 | 0.75 | 0.70 | 0.73 |

- The first danger is worth the most: 0.20 of fun for a rock, 0.37 for a hunter. No later one comes near.
- One thing that wants you beats twenty-four that do not. It is also simpler to learn and to draw.
- Hunters soon cost calm (0.97 to 0.28) and fair difficulty (0.95 to 0.11). Rocks gain until about eight, then nothing is sure.

**The real games** (Blip's fun report, 3 seeds, 60 s, on the scale before LOG 10; rules count shared ones as one):

| Game | Things at once | Most | Rules | Fun | Skill | Variety |
|---|---|---|---|---|---|---|
| Serpent | 1.2 | 2 | 27 | 0.94 | 1.00 | 0.92 |
| Brawler | 1.1 | 2 | 74 | 0.47 | 0.02 | 0.34 |
| Meteors | 5.8 | 13 | 40 | 0.90 | 0.89 | 0.63 |
| Rounds | 7.5 | 15 | 43 | 0.81 | 0.83 | 0.36 |

- **Serpent and Brawler** have the same few things on screen and score worlds apart, so the number of things is not the reason.
  Brawler has nearly three times the rules. But its low score is mostly the measure's fault: see "points" below.
- **Meteors and Rounds** have nearly as many things and as many rules, and score nearly alike. What sets them apart is variety: the ship
  goes everywhere, the bicycle keeps to its road.
- Over all fourteen, things at once against fun is -0.13 and against skill -0.22; rules against fun -0.20. With fourteen games
  anything weaker than about 0.53 can be chance. Fun scores are made to compare a game with itself, so read this as "no
  sign of a connection", not as a ranking.

**On the C64** the number of hardware sprites is not a limit on a game's things: a multiplexer uses each sprite again further down the
screen, and characters can draw things too. What is scarce is things side by side at the same height. So a spec says what the
game needs, never "at most eight". One good hunter instead of six is a gain there as well, but for the fun first.

## What pulls against what

*Sketches*: 41 small changes to their numbers and counts, and which measures moved together. For the real games, `node tools/spec.mjs fun` shows it
below its table.

- **Pressure is the great trade.** Faster or more frequent danger makes good play count for more, and costs calm and fair difficulty:
  Serpent half as fast again gives skill +0.14 and takes calm 0.14, difficulty 0.5; wolves twice as often in Sheepdog give skill +0.15 and
  take calm 0.17, difficulty 0.25.
- **Ease is the same trade backwards.** Fewer sheep, or a bigger pen: calm up to +0.11, skill down as much as 0.22.
- Most changes trade nothing: 32 of the 41 did not give in one measure and take in another by 0.05 or more. Skill and close calls
  rise together (0.55), as do close calls and fair difficulty (0.71).
- The best changes were tuning, and cost no rule: sheep that run half as fast again from the dog, fun +0.06; rocks half as fast again, +0.05.
- **Fun and simple seldom fight.** The simplest sketch, Chase with 8 things to learn, is the most fun (0.96). Leaving Serpent's mouse out
  made it simpler and no less fun (+0.03).

## What works

- **Three players instead of one.** Random, good, and a person who is late. The gap between them is what skill means.
- **Taking a mechanic out** says more than putting one in. It found a fence in Sheepdog that cost more than it brought.
- **"run lasts"**, more points for quick successes, was worth keeping in both sketches where it was tested. In Serpent good play beat
  a person's 2.2 times with it and 1.5 times without.
- **Cutting what the numbers say, when the idea does not need it.** The Serpent sketch had a mouse that came by now and then. It cost four things
  to learn and brought no fun (worth 0.07 more without it), so it is gone.
- **The same seeds before and after.** Differences then come from the change.
- **Cute as five signs**, set apart from fun, from 0.00 to 1.00. Bubbler is 1.00 and Brawler 0.00, and neither is better for it.

- **Asking a person about danger.** Close calls, calm and difficulty come from the player who reacts after 0.25 s. The good player avoids
  so much that Meteors had no close call at all and calm was 1.00 for every game (LOG 10). A measure that is the same for all says nothing.
- **A person who sees late, not one who moves late.** Moves sent 0.25 s late arrive when they no longer fit and are lost; that made Brawler's second
  opponent look like a cliff (1-12) where a person who sees late wins 10-5 (LOG 15).
- **A person who slips now and then.** Late but exact, it lost no life in eleven of fourteen C64 games, and difficulty said the same of all (LOG 16).
- **Saying what to go toward.** One line in a spec gave the good player 15 times the score in Serpent and 3 times in Warlock (LOG 18). Having got there must not count
  as being far from the next: the snake would not eat (LOG 31).
- **Counting over all minutes, not judging each.** With one or two lives lost a minute, three minutes judged one by one are mostly chance; counted together the versions agree on
  difficulty (LOG 38).
- **Comparing a measure with chance.** Calm (are lives lost one at a time?) gave what lives lost at any moment would give, so it said no more than difficulty, and is gone (LOG 38).
- **Watching a player that does badly.** Four times the numbers that looked wrong were the player's fault, not the game's (LOG 11, 18, 31, 37). A spec that says what to go `toward`
  helps most where the next thing is farther off than the player looks ahead: Bubbler's good player scores half as much again.
- **Making a press cost a trifle**, 0.005 of a good moment: a plan of 2.5 s does not see that the papers run out. Rounds' good player scores half as much again or more, and no
  other game changes for certain (LOG 31). Twice as much took a third from Warlock (LOG 19).
- **Making a danger come after you, to make a game harder.** Orbit's shots that bend toward the ship halved how far a quick player got. More shots, more divers, better aim and
  up to half as much speed again had hardly shown (LOG 40). It is the hunter against the rocks once more, now in a real game.
- **Measuring in the real games.** A number counts when the game itself was played.
- **Trying whole stretches of one move.** The planner changes a stretch of its plan at a time, not single moves: better in five of six games (LOG 6).
- **Changing the game's numbers to test the rules.** A rule that still holds with its number a quarter off does not guard that number. Asking just before and just after the moment does, where both versions
  leave room for it (LOG 41).

- **Letting the whole game play itself.** How long does whoever does nothing last, or only one dumb thing? One question that fits every game, and the numbers of both versions side by side show what no rule of a single step sees: opponents that
  circle for good, waves that never come, a laser a second into the round (LOG 42).
- **Asking what goes through what**, over a whole day, flight or trip (LOG 51), and **how near is a hit, and a catch**, with something just inside and just outside (LOG 43).
- **Standing where a warning points, and then beside it.** A line that showed for the right time in the wrong place kept every rule about it (LOG 54).
- **The same seed at each level of AI.** If the game comes out the same, the level is not in it (LOG 52).
- **Counting each move for each player.** Warlock's lance was in the rules, in a test and in the good player's hands, and the late player hardly cast one, nine in 32 minutes: it had 0.45 s for it. With 0.8 s
  it cast over 40 (LOG 62). A move that only the quick can make is a move most people do not have.

## What does not work

- **A harness that answers for the game.** "A round hits" that takes the health itself holds whatever the game does. It must put the thing there and let the game say (LOG 45).
- **The rules as the only check.** They are played on a computer with room for everything: all held in a program that no longer fitted a C64 (LOG 50).
- **Making everybody worse at once.** One kind of WICKED road user who does not look is a danger to learn; two leave no safe side (LOG 52).

- **Looking further ahead with the same number of tries.** 16 or 24 moves were worse than 10 in most games: more plans, each looked at less.
- **A player without all the moves.** Nobody got past Warlock's first chamber until the player could hold the button: 200 points, then 6,800 (LOG 11).
- **An opponent that learns which plan to follow.** Brawler's follow theirs too seldom for it to matter; mashing worked as before (LOG 13).
- **Opponents that simply play better.** They cost the good player as much as the masher; set back to the same difficulty, mashing
  won more than before (LOG 28). What helps skill is an answer to one cheap trick, tried against that trick.
- **Trusting one level of AI.** Twelve seeds at SHARP said Warlock's late player scored two and a half times as much after a change; ten at CHILL and ten at WICKED said nothing of the kind (LOG 62).
- **Trusting three seeds for one game.** Small changes to the player move a single game's score by a third; the fourteen together are steady. The table says how
  sure each fun is (±), and two that differ by less than both of theirs do not differ (LOG 32).
- **Paying the player for going to new places.** It doubled one game's score and cost others a third: +3 % over fourteen.

- **Averaging the colours of the picture to measure cute.** It saw the background: Raider's blue sea scored as high as Bubbler
  (0.40 and 0.41), a war game beside a plush toy. Dropped for the signs.
- **Leaving out a measure a game lacks.** Taking the danger away then raised the fun. It now counts 0. Blip's fun report
  still leaves it out: Meteors has no "close" because its bot never lets a rock near.
- **Points as skill in a fight.** Every fight pays for each blow, so a masher's points are near a good player's whatever the
  outcome. Rounds won tell more. Over seven rungs of Brawler's ladder and three seeds: the bot won 33 and lost 27, random mashing 22
  and 33, the bot a quarter of a second late 11 and 37.
- **Trusting a player without checking it plays.** Until 2026-12-28 the random and the slow player in Brawler were the bot itself, as
  its fight does not read the keys. Skill came out as 0 and difficulty as perfect.
- **The score as the only judge.** They said to cut the tail from Serpent: without it the sketch was simpler and no less fun. It is
  also no longer Serpent. The idea of the game outranks the numbers, always.
- **A planner that sees the dice, or never errs.** Both made every game look like pure skill.

## Open

- Is mashing too good early in Brawler? On the first rung it wins as much as the bot. That is a matter for the game, not the measure.
- The good player scores much the same at every level in Coast and Raider, where a late one sees the difference (LOG 52, 53). Is that right for WICKED?
- Serpent's person scores next to nothing (70 to 87, where a good player has over 500): 12 plans are too few to find a meal.
- Blip's fun report and this one define skill, close and difficulty a little differently. There should be one definition.
- A minute or two of play says nothing about the hundredth game.
- Nobody has yet compared any of this with people playing.
