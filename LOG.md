# Log of experiments

What was asked, what was done, what came of it. Newest last. What is settled moves to [LEARNED.md](LEARNED.md).

## 2026-12-28

1. **Do more things on screen make a game more fun?** More and more rocks, then hunters, in one sketch; things counted in Blip's fourteen
   games. No connection between games; within one, a single hunter is best and about eight harmless movers. → LEARNED
2. **Which measures fight?** 41 small changes in four sketches. Pressure raises skill and costs calm and fair difficulty. → LEARNED
3. **Can cute be measured from pixels?** No: the background decides. Five signs instead. → LEARNED
4. **Is Brawler as bad as its 0.46?** Its random and slow players were the bot itself. Mended in Blip (`bot::turn`). Counted in rounds won
   against each of the first four opponents, six seeds:

   | Opponent | Bot | Random | Bot 0.25 s late |
   |---|---|---|---|
   | 1 | 12-0 | 11-2 | 8-6 |
   | 2 | 11-3 | 12-1 | 1-12 |
   | 3 | 12-1 | 10-3 | 5-8 |
   | 4 | 12-2 | 3-12 | 3-11 |

   The first stays easy (the owner's decision). The last column was wrong: see 15.
5. **Can the sketches' player play a real game?** breadbin's C games also build for this computer, and all their state is 150 KB of memory. Saved,
   played on and rewound, a game can be planned in like a sketch. Yes: with no bot written for any of them.
6. **How should it search?** Good player, mean score of three games of 60 s:

   | Moves ahead, tries, change | Serpent | Meteors | Defender | Kubo | sketch Serpent | sketch Dodge |
   |---|---|---|---|---|---|---|
   | 10, 24, single moves | 17 | 11060 | 44217 | 5667 | 827 | 587 |
   | 10, 24, a stretch | 50 | 12573 | 48623 | 4373 | 820 | 837 |
   | 10, 100, single moves | 77 | 11663 | 47110 | 6417 | 1310 | 1073 |
   | **10, 100, a stretch** | 107 | 17653 | 56120 | 8293 | 963 | 1107 |
   | 16, 100, a stretch | 90 | 10490 | 57003 | 5617 | 577 | 397 |
   | 16, 300, a stretch | 80 | 10853 | 47693 | 6027 | 710 | 707 |
   | 24, 300, a stretch | 140 | 11357 | 56880 | 4417 | 460 | 290 |

   One move held over a stretch, 100 tries, 10 moves ahead: into blip-ai's `ai_plan`, which now plays for sketches and C64 games alike.
   Open: Serpent stays far below Blip's own bot (over 2000). A move of 0.24 s is nearly two cells there, too coarse to turn on the right one.
7. **Do Blip and breadbin agree on which games are fun?** Fourteen games each, three seeds of 60 s, on the measures both have for a game (skill 3,
   busy, calm and difficulty 1). Blip plays with the bot written for each game, breadbin with the one planner that knows none.

   | Game | Blip | C64 | skill Blip | skill C64 |
   |---|---|---|---|---|
   | warlock | 0.99 | 0.26 | 1.00 | 0.00 |
   | rounds | 0.90 | 0.42 | 0.83 | 0.11 |
   | serpent | 0.95 | 0.51 | 1.00 | 0.18 |
   | coast | 0.97 | 0.60 | 1.00 | 0.47 |
   | kubo | 0.98 | 0.70 | 1.00 | 0.57 |
   | meteors | 0.94 | 0.70 | 0.89 | 0.40 |
   | adder | 0.90 | 0.71 | 1.00 | 0.49 |
   | bouncer | 0.86 | 0.67 | 0.73 | 0.43 |
   | rally | 0.46 | 0.34 | 0.30 | 0.23 |
   | defender | 0.71 | 0.61 | 0.44 | 0.41 |
   | bubbler | 0.58 | 0.49 | 0.21 | 0.14 |
   | orbit | 0.67 | 0.60 | 0.39 | 0.38 |
   | raider | 0.64 | 0.61 | 0.32 | 0.42 |
   | brawler | 0.49 | 0.52 | 0.02 | 0.29 |

   Hardly: rank correlation 0.17, skill alone 0.28 (with 14 games, below 0.53 is chance). The widest gaps are games where one must travel before
   anything scores. In Warlock every C64 player shoots the first chamber's two monsters (200) and then finds nothing. (First put down to the
   stairs being farther than the 2.4 s it looks ahead. Wrong: see 11.) So skill, as measured, is also the skill of the measuring player, and these C64 numbers are a
   floor. The two tools also work skill out differently, which is not yet separated from this.
   Next: let games tell where the player is. That gives the planner new places to want, and gives close and variety to real games.
8. **One library for thinking: blip-ai**, in C, for Blip (Rust), breadbin (cc65) and blip-spec (WebAssembly). First use: finding the way.
   The C64 Warlock searched anew for every step of every hunter; now they share one distance map. Cycles on a simulated 6502, a
   15 x 13 maze (a frame is 19,656):

   | | Cycles |
   |---|---|
   | Warlock's own search, one hunter, far goal | 450,935 |
   | the same as a shared map, first version | 254,469 |
   | walls kept in the map itself, pointers for indexes | 64,570 |
   | then each hunter's step | 2,027 |

   All 67 of Warlock's rules still hold. In Blip, Serpent's bot, Warlock's monsters and its bot now use the same C: fun unchanged on the same three seeds.
   Caught on the way by the rules: breadbin's test build has 16-bit `int`s in the game and 32-bit ones in the runtime, so a shared struct
   must not use `int`.
9. **A measure that is missing must not count as a good one.** A Warlock run where nothing ever came near had no `close` measure, and so scored 0.99
   where its neighbours scored 0.90. Such a run now counts 0.5 in Blip's report. That showed Meteors and Coast at exactly 0.5: see 10.
10. **Who should be asked about danger?** Blip's nine games with hit boxes, three seeds of 60 s: the bot met 72 close passes and hits, the player with a
    person's reaction time 154. In Meteors and Coast the bot met none: it shoots or leaves every danger in time. Calm (are lives lost one at a
    time?) was 1.00 for all games in both runtimes, asked of players who hardly die. Both tools now take close, calm and difficulty from the
    person, and Blip counts never dying as half a difficulty, as blip-spec did. Spread over Blip's games, before and after:

    | | close | calm | difficulty | fun |
    |---|---|---|---|---|
    | from the bot | 0.50-0.85 | 1.00-1.00 | 0.72-1.00 | 0.47-0.94 |
    | from the person | 0.37-0.85 | 0.75-1.00 | 0.50-1.00 | 0.42-0.87 |

    So all fun numbers above this entry are on the older scale. Raider's person takes 22 hits and loses no life in its first minute: the energy bar
    takes them, and 0.50 (too easy) is a fair word for that minute.
11. **Why does nobody get anywhere in Warlock?** Two guesses, each tried on all fourteen C64 games (good player, three seeds of 60 s):

    - *It does not see far enough.* The program now finds the player's sprite by itself: the one that goes where the stick says (12 of 14 games; not
      Coast and Raider). A place seldom visited was then worth up to 0.3 of a good moment. Bubbler doubled (18,513 to 36,827) and Rounds gained half,
      Bouncer and Kubo lost about 30 %; on average +3 %, and Warlock stayed at 200 though the wizard now went to 41 places of 64. Dropped.
    - *It cannot do what is needed.* Every press of the button lasted six frames; the light that cleans the stones wants it held for sixteen. With one more
      move, the button held, Warlock went from 200 to 6,800. The other thirteen: -5 % on average, within chance. Kept.

    A player can only show the fun it has the moves for. Before saying that a game is dull, see that the player can do everything its rules name.
12. **The same comparison as in 7, with 10 and 11 in place** (and variety, now that places are known):

    | Game | Blip | C64 | skill Blip | skill C64 |
    |---|---|---|---|---|
    | serpent | 0.86 | 0.49 | 1.00 | 0.14 |
    | bouncer | 0.85 | 0.58 | 0.73 | 0.38 |
    | defender | 0.67 | 0.59 | 0.44 | 0.36 |
    | rally | 0.46 | 0.29 | 0.30 | 0.14 |
    | meteors | 0.91 | 0.71 | 0.89 | 0.47 |
    | brawler | 0.43 | 0.58 | 0.02 | 0.41 |
    | bubbler | 0.56 | 0.60 | 0.21 | 0.37 |
    | raider | 0.56 | 0.63 | 0.32 | 0.44 |
    | adder | 0.85 | 0.56 | 1.00 | 0.35 |
    | warlock | 0.99 | 0.63 | 1.00 | 0.61 |
    | rounds | 0.90 | 0.42 | 0.83 | 0.21 |
    | kubo | 0.96 | 0.78 | 1.00 | 0.75 |
    | coast | 0.97 | 0.62 | 1.00 | 0.49 |
    | orbit | 0.58 | 0.53 | 0.39 | 0.27 |

    Rank correlation of fun 0.42 (it was 0.17), of skill 0.27: better, and still no more than chance could give. Open: on the C64 the person
    hardly loses a life (difficulty 0.50 in 13 of 14), so it is late but not clumsy enough; and Serpent's planner still finds few apples.
13. **Can Brawler's opponents learn what beats you?** From the second on, each tried its ways to fight (pressure, spacing, zoning, jump-in) for four seconds
    at a time and went by damage dealt less damage taken (`ai_learn`, `ai_pick`). Rounds won-lost against each, six seeds, before and after:

    | Opponent | Random | Bot 0.25 s late | Bot |
    |---|---|---|---|
    | 1 (does not learn) | 11-2, 11-2 | 8-6, 8-6 | 12-0, 12-0 |
    | 2 | 12-1, 10-2 | 1-12, 0-12 | 11-3, 12-0 |
    | 3 | 10-3, 10-3 | 5-8, 4-10 | 12-1, 12-1 |
    | 4 | 3-12, 7-8 | 3-11, 2-12 | 12-2, 11-5 |

    No: mashing works as well as before, and at the fourth better. Early opponents follow their plan in about one decision of eight, so a better plan
    changes little. Taken out. If tried again: learn the answer to a blow (guard, strike back, step away), which decides far more.
    (The first two runs gave exactly the old table: `cargo test` does not build the game that is played. Results that are identical where
    something changed are a sign of an old build.)
14. **Is it who the second opponent is?** Each of the fourteen fighters in the second place, three seeds of 60 s, rounds won-lost in all: random 61-25, bot
    0.25 s late 22-64. Only GAMMA and ZENITH beat the random player, and nobody loses to the late one. So it is not the fighter. In the two late runs
    looked at closely the player did nothing for 67 and 69 % of the time. Suspected: the late player itself, not the game. Until that is settled, nothing in
    this log about Brawler's slow player (4, 13) says anything of people.
15. **What is a slow person?** The late player sent each of its moves 0.25 s late. Its bot strikes when its fighter is free; by the time the blow
    arrived it often was not, and the blow was lost. But nobody is late in knowing what they do themselves, only in seeing the other. Now it acts at once and
    sees the foe as it was 0.25 s ago, as in the FightingICE competition (15 frames of 60). Rounds won-lost, six seeds:

    | Opponent | 1 | 2 | 3 | 4 |
    |---|---|---|---|---|
    | moves late | 8-6 | 1-12 | 5-8 | 3-11 |
    | sees late | 11-2 | 10-5 | 9-8 | 5-11 |
    | random keys | 11-2 | 12-1 | 10-3 | 3-12 |

    A fair climb, with no cliff at the second opponent: it needs no change, and 4's "hard for the slow" and 14's question fall away. What stands: up to the third
    opponent random keys do as well as a slow person who thinks. Open: the other thirteen games still send the slow player's moves late.
16. **Why does the C64 person never die?** It was late but never clumsy (Isaksen et al. 2015 give a player both). Now a share of its moves slips: the last
    one is held a step, 0.24 s, too long. Person's score and lives lost a minute, three seeds of 60 s:

    | Game | none | 0.15 | 0.3 | 0.5 |
    |---|---|---|---|---|
    | adder | 2867, 0.33 | 2350, 2 | 1967, 3 | 1783, 3 |
    | bouncer | 7277, 0 | 6150, 0.67 | 4730, 2 | 1077, 2.33 |
    | brawler | 43243, 0.33 | 50603, 0.33 | 36667, 0.67 | 34023, 0.33 |
    | bubbler | 17607, 0 | 9203, 0 | 13620, 0 | 9130, 0 |
    | coast | 76627, 0 | 56620, 1.33 | 47423, 1.67 | 31967, 4.33 |
    | defender | 45910, 0 | 41133, 0 | 28283, 0 | 17587, 1 |
    | kubo | 3457, 0 | 1923, 3.33 | 1473, 4 | 1337, 7 |
    | meteors | 12680, 1.33 | 10493, 1.33 | 6843, 1.33 | 6463, 0.67 |
    | orbit | 85700, 0 | 67650, 0 | 66650, 0 | 56967, 0 |
    | raider | 44430, 0 | 23070, 0 | 17313, 1 | 13027, 0 |
    | rally | 4, 0 | 3, 1.33 | 3, 2 | 2, 3.33 |
    | rounds | 3133, 0 | 3617, 1.67 | 1917, 3.67 | 2283, 4.33 |
    | serpent | 63, 0 | 33, 0.67 | 17, 1.67 | 17, 3.33 |
    | warlock | 3067, 0 | 2900, 0 | 2000, 0 | 1100, 0.33 |

    0.15 is taken: over the eleven games that count lives in both runtimes it is nearest to what Blip's person loses (off by 1.29 a minute; 1.35 with none, 1.50 at 0.3).
    That is a weak reason: no rate comes near, and the order of the games agrees no better (0.31). The sketches move with it: Serpent's calm falls
    to 0.42, Dodge's skill rises to 0.99, so sketch numbers from before this entry are on the older scale.
17. **The comparison of 7 and 12 once more.** Rank correlation of fun between Blip and the C64: 0.17, then 0.42, now 0.49; skill 0.35, difficulty 0.21.
    Each time the players were made better, the runtimes agreed more, though 0.53 is still what chance could give. Difficulty on the C64 now runs from 0.50 to
    1.00 and calm from 0.64. The widest gap that is left: Rounds (0.90 and 0.48), Warlock and Serpent, where the good player (17) does worse than the person (63).
18. **Why does the good player do worse than the person in Serpent?** It was blind: a meal is one cell of 720 and mostly farther off than the 2.4 s it sees, so all plans
    looked alike and it wandered. A spec may now say what to go toward (`toward food share away`; in Warlock the walk to the nearest thing left to
    do, by blip-ai's map). Coming nearer is worth a little and going back takes the same away, so the best play stays the best (potential-based shaping:
    Ng, Harada & Russell 1999). Score, three seeds of 60 s, by what the whole way is worth in good moments:

    | | 0 | 1 | 4 |
    |---|---|---|---|
    | Serpent, good | 23 | 337 | 107 |
    | Serpent, person | 33 | 140 | 73 |
    | Warlock, good | 6,800 | 22,550 | 22,317 |
    | Warlock, person | 2,900 | 11,000 | 10,200 |

    1 is taken. Fun on the C64: Serpent 0.57 to 0.83, Warlock 0.64 to 0.77. Rank correlation with Blip over all fourteen: fun 0.7, skill 0.63 (0.53
    is the most chance would give), after 0.49 and 0.35. Unlike paying for new places (11), it says where to go. (Serpent and Warlock
    were taken because they stood out most, which by itself raises the agreement; the games still to come will show if it holds.) Next: Rounds, Kubo and Adder.
19. **What holds the good player back in Rounds?** It has thrown all 29 papers after twelve seconds and then rides 40 s without one: a wasted throw costs nothing
    it can see. Tried on all games: each press of the button costs a little (in good moments). Good player, three seeds of 60 s:

    | Game | 0 | 0.01 | 0.03 |
    |---|---|---|---|
    | adder | 2850 | 3867 | 3867 |
    | bouncer | 11637 | 9860 | 8797 |
    | brawler | 52537 | 55563 | 48537 |
    | bubbler | 23667 | 26190 | 22873 |
    | coast | 90047 | 90187 | 92927 |
    | defender | 44883 | 49103 | 16260 |
    | kubo | 7653 | 6930 | 6900 |
    | meteors | 18533 | 15923 | 16147 |
    | orbit | 88950 | 87600 | 91033 |
    | raider | 35003 | 22647 | 49090 |
    | rally | 4 | 5 | 5 |
    | rounds | 3667 | 7133 | 7133 |
    | serpent | 337 | 333 | 360 |
    | warlock | 22550 | 14567 | 14850 |

    Rounds doubles; over all fourteen it is +0.6 % and -3 %, and Warlock loses a third, where shooting ahead pays. Left out: what helps one game
    and harms another is not for the shared player. So Rounds on the C64 is still measured too low (its skill 0.20 is the player's fault).
    Single games move by a third between runs that differ this little: three seeds are enough for the fourteen together, not for one game.
20. **The tuner on a C64.** blip-ai holds only what a C64 can run, so `ai_tune` lost its floating point: means in 1/128, and one whole-number square root for a
    value and a pair. On a noisy game with 400 ways to choose, it found the best way 198, 293 and 300 times of 300 after 100, 200 and 400 games; the
    old one 154, 239 and 273. The gain is mostly from being more curious (80 of 255; at 60 it is 174, 261 and 289), so that is the first number to try.
21. **No more invented games.** The four sketches, the engine that played them and the commands around it (`play`, `worth`, `many`, `pulls` on sketches) are gone, half
    of this repository's code. Fun is measured only on the real games, from their own specs. Lost with them: taking one mechanic out and measuring again. In a real game
    that is a change to its code, tried with `fun <game>` before and after. `real` is now called `fun`. The last version with sketches is commit 802189b.
22. **The tuner stopped at the first good thing.** On its first real game it played the same settings twelve times: they had scored high, and what was never tried
    counted as nothing. It now counts as the average so far. On the noisy game of entry 20 it finds the best way 237, 297 and 300 times of 300 after 100, 200 and 400
    games (198, 293 and 300 before); with high scores all round, 190, 268 and 298. Test games that begin badly had hidden it.
23. **One tuning for every version.** A spec names the numbers worth trying (`tune mouse stays = 4 | 6 | 8 | 10`), a version answers for them as for any other word, and
    `tune` searches them on whichever version is given to it. The rule says the one chosen, so all versions follow.
24. **Is Serpent well tuned?** Yes, as far as this can see. Quick steps 16 to 34, the mouse's stay 4 to 10 s, meals a level 3 to 7: after 100 games of a minute on the C64 it chose
    22, 4 and 5, against the game's 22, 6 and 5. On ten fresh games that was no better: fun 0.81 against 0.84, where one game's fun varies by 0.08. Nothing changed.
    A first search said otherwise and was wrong: asking for a number also moved the food, and skill fell from 0.86 to 0.31 with the very numbers the game has. So a
    tuned number must change nothing else, and the check is to ask for what is already there.
25. **The way to the egg.** Told to go for the egg (`toward egg from you`), Adder's good player scored 3,800 against 3,755 over ten games, and the person died more: fun
    0.66 against 0.68. It eats eggs well enough unasked. Left out.
26. **Is Adder well tuned?** The tuner said no: after 100 games it promised 0.70 against 0.62 for faster turns, more gaps and earlier eggs. On ten other games it was
    0.69 ± 0.02 against 0.72 ± 0.03, so nothing changed. Ten games for each side are one throw of the dice, too: `tune` now says how sure it is, and a gain
    smaller than both errors together is none. That makes two games of two that were tuned by hand as well as this can tell.
27. **Adder's rivals think with blip-ai** (`ai_steer`: of five ways, the nearest to where they want to go that is clear), in both versions, in place of three rays and rules
    of thumb on the C64, and thirteen weighed ways in Blip. Six rivals alone, 200 rounds each, seconds a rival lasts:

    | Round | C64 before | C64 now | Blip before | Blip now |
    |---|---|---|---|---|
    | 1 | 3.9 | 4.5 | 3.3 | 4.1 |
    | 3 | 5.8 | 6.9 | 6.2 | 7.3 |

    For the player, ten games: fun 0.74 ± 0.02 against 0.72 ± 0.03, skill 0.59 ± 0.04 against 0.58 ± 0.05, a harder game (0.97 against 0.89). Better opponents at no
    cost in fun, and less code. Three ways instead of five gave no gain: what counts is that it can turn a little.
    Looking five ways each time, the C64 fell to 33 frames a second. Looking where it wants to go first, then outward until a way is clear, gives the same answer
    at 50, with no more work than the old three rays (67 % of the processor, 68 before). So `ai_steer` does the looking itself now. The rivals last 4.4 and 6.6 s.
28. **Opponents that see a habit coming.** Brawler, one button over and over, rounds won of 200 against fight 7 on the C64: quick punches 96, more than mixing
    blows and guarding (55). Three ways to answer, from the third fight on, by how often you did that blow lately (`ai_notice`): guard it more often, no better, the
    opponent only hits back less; strike in the gap after it, harder for everybody; **react to it sooner**, 59 for the punches and 51 for the mix. The last is taken, on the C64.

    In Blip the same thing taught nothing: its opponents think faster and already knew what to do with punches (8 at fight 5). With it the bot won 63 and random mashing 40 of 100,
    without it 65 and 41, and guarding more made the special over and over win 49 instead of 24. Left out there, so it is no rule of the game, only how the C64's
    opponents make up for thinking slowly. Better reactions of every kind (guard low blows low, strike in every gap) made the bot weaker by as much as the
    masher, and with the difficulty set back to match, mashing won *more* (49 against 42). **An opponent that plays better is not one that rewards skill more.**

    Looking for why sweeps won 97 of 100 against Aurelia found a fault: somebody lying down could be hit. The rule only asked about getting up; it asks about both now.
    Giotto had lived off it, a tenth of his blows, so his health went from 88 to 96 and his strength from 1 to 1.2, in both versions (rounds won 38, 20 without, 36 now).
29. **The same players in both versions.** Until now Blip's fun came from its own bots, written for each game, and the C64's from the players here. Blip's games now
    speak the same lines (`lib/pipe.mjs`; a state is a process that waits, to go on from it is a fork), so the same three players play all fourteen games twice, in Rust and in C.
    3 seeds of 60 s. How far the two versions agree (1 is wholly), and the mean difference:

    | fun | skill | busy | variety | calm | difficulty | a person's score | a good player's score |
    |---|---|---|---|---|---|---|---|
    | 0.89 | 0.85 | 0.94 | 0.68 | 0.85 | 0.57 | 0.99 | 0.99 |
    | 0.05 | 0.10 | 0.04 | 0.09 | 0.03 | 0.13 | | |

    Two programs that share only their spec are as much fun as each other. So the measures measure the game, a change can be tried in whichever version is quicker, and where
    the two disagree there is something to look at. The widest gaps: Adder's skill (0.39 in Blip, 0.64), Bouncer's and Bubbler's variety (0.48 against 0.87, 0.80 against 0.43),
    Coast's difficulty (0.67 against 1.00). In both, Rounds pays a good player no better than a person, and Brawler hardly.
30. **Should a small saucer in Meteors aim ahead of the ship?** `ai_lead` can do it, in one line. Blip, from wave 5 with 6000 points (small saucers come from 5000), 5 seeds of 60 s:

    | Small saucer | fun | skill | busy | variety | calm | difficulty | a person's score | a good player's score |
    |---|---|---|---|---|---|---|---|---|
    | aims at the ship | 0.61 | 0.36 | 0.18 | 0.98 | 0.86 | 0.88 | 17992 | 24504 |
    | aims ahead of it | 0.55 | 0.32 | 0.10 | 0.96 | 0.84 | 0.90 | 19104 | 21366 |

    No. Nothing got better but difficulty, by 0.02, and what gets a player out of the way of a shot, to keep moving, would no longer do. Five seeds make this a lean and not a proof, but a
    change has to show that it helps. Not kept, in either version.
31. **Three faults in the players, found by watching them play.** A good player did no better than a person in Rounds, and once scored 10 in Serpent where a person got 450.

    - *It would not eat.* Coming nearer to the food is worth a little (18). But once it was eaten the next one lay far away, and that counted as going back. When quick meals had
      paid well, an ordinary one was worth less than that jump, and the snake circled beside its food. How far there is to go is now added up frame by frame in the game's program,
      and a jump that comes with a score is left out. Serpent's fun went from 0.76 ± 0.13 to 0.88 ± 0.03, and its good player from 440 to 570. On the C64 it is 0.89 ± 0.03, and 530.
    - *It threw its papers away* (19). A press now costs 0.005 good moments, less than in 19. Rounds' good player: 3333 to 5050 in Blip, 3667 to 7133 on the C64, and on three fresh
      seeds 3100 to 5117. Over the other games it is ×1.05, which is chance, but Warlock no longer pays for it: ×1.14 in Blip, ×0.84 on the C64. Kept.
    - *It decides every quarter of a second*, and a letterbox goes by in a tenth. Deciding every 0.133 s, twelve moves ahead, a person scores ×1.65 and a good player ×1.08 (with the
      snake that eats), for 60 % more time; every 0.167 s, ×1.26 and ×1.02. Not kept: what it helps most is the person, who should not be that exact.

    How far the two versions agree now, over all fourteen: fun 0.86, skill 0.82, busy 0.93. Before: 0.89, 0.85, 0.94; so nothing moved there.
32. **How sure is one row of the table?** Raider's good player gained a third by a change on seeds 1 to 3 and lost 0.4 by the same change on seeds 4 to 6. So `fun` now has a ± beside it, the
    standard error over its seeds: between 0.00 and 0.12 with three. A difference smaller than both together is none.
33. **What is a good moment?** What a player was paid on average. In Bubbler on the C64 that made the good player stand in a corner and blow bubbles at the wall, ten points each, for a
    minute: 11,140 points on seed 1, where Blip's earns 61,520 by catching monsters. Weighed by size instead (the sum of the squares over the sum), thirty pops of ten and one catch of 1,500 make
    a good moment 1,250 points and not 58. Over all fourteen the good player lost by it: ×0.83 in Blip, ×0.94 on the C64, Defender there ×0.41, and the versions agreed less (fun 0.86 to
    0.79, difficulty 0.61 to 0.34). What is small but sure keeps a player going between what is large and rare. Not kept. The corner is still there: Bubbler's C64 numbers are too low.
34. **What does nobody use?** blip-ai had a part to turn toward something by so much at the most, and one to aim ahead. No spec has anything that homes in, and the one game that might have aimed
    ahead was no better for it (30). Both are gone before they were released. A part belongs in blip-ai when a game, or a player that measures games, calls it.
35. **Better opponents are a change of the game.** Blip's own report, bots and all, said of Adder with the rivals of 27: the score 19 % lower, and in six games 8 rivals crashed where
    22 did. The players here had not seen it (fun 0.72 ± 0.03 against 0.74 ± 0.02). What a rival is worth to a person is that it makes mistakes. How far it sees decides
    how good it is, and is now set so that it lasts as long as it did before; seconds, six rivals alone, in rounds 1, 2 and 3:

    | | sees (pixels) | before 27 | with 27 | now |
    |---|---|---|---|---|
    | Blip | 24, 27, 41 (were 28, 42, 70) | 3.3, 3.9, 6.2 | 4.0, 6.3, 7.1 | 3.5, 4.1, 6.2 |
    | C64 | 16, 20, 32 (were 18, 26, 44) | 3.9, 5.5, 5.8 | 4.4, 6.0, 6.6 | 3.6, 5.0, 6.3 |

    The score is back (+0.03 ± 0.02 fun in Blip's report; here 0.61 ± 0.01 and 0.73 ± 0.02). When an opponent gets a new head, first measure how long it lasts against its own kind.
36. **Who is the player?** On the C64 the players' program looks for the sprite that heeds the stick. It took the one that went farthest, and in Bouncer that was the ball, thrown off the
    paddle. Now it takes the first that is somewhere else after left than after right, or after up than after down. Bouncer's variety went from 0.89 to 0.46, and Blip's is 0.47. Over the
    twelve games that show their player as a sprite that moves, the two versions agree on variety at 0.85 (0.66 before), eleven of them within 0.10. The twelfth is Bubbler: 0.81 against 0.48 (33).
37. **Out of the corner (33).** A player that sees two and a half seconds ahead does not see that a monster across the room is worth walking to. Bubbler's spec says so now: `toward nearest monster,
    share away`, loose or in a bubble, as the crow flies. The game is the same; those who play it are better:

    | | fun | skill | variety | a person's score | a good player's score |
    |---|---|---|---|---|---|
    | Blip before | 0.75 ± 0.04 | 0.67 | 0.81 | 21707 | 61110 |
    | Blip now | 0.72 ± 0.03 | 0.62 | 0.79 | 44467 | 94370 |
    | C64 before | 0.64 ± 0.10 | 0.51 | 0.48 | 8783 | 26190 |
    | C64 now | 0.64 ± 0.03 | 0.43 | 0.71 | 22183 | 40017 |

    Kept. What a game is measured by is only as good as who plays it: when a good player does something silly, first ask whether the spec says what to go toward.

    Adder the same way: `toward egg from you`, a fact its rules had already. In Blip a good player had earned no more than a person (2700 against 2650); now 3917 against 2317, and on the
    C64 5033 against 2400 (was 3833 and 1817). Skill went from 0.25 to 0.46 in Blip and is 0.61 on the C64, and fun is 0.73 ± 0.02 in both.
38. **Two measures of danger, looked at closely.** The versions agreed least on difficulty (0.47) and calm (0.19). Both rest on the lives a person loses, one or two a minute. So the person played nine
    minutes of every game instead of three.

    - *Difficulty is a rate, and was judged a minute at a time.* A game that takes three lives in two minutes is fair, but was "too easy" in every minute without a loss. Over nine minutes the versions agree
      at 0.95. Over three they agree at 0.48, 0.60 and 0.78, and with the lives of the three minutes counted together at 0.73, 0.90 and 0.80. All measures are now taken over all the minutes together, and the ±
      by leaving out one game at a time.
    - *Calm said nothing new.* The person lost 186 lives in the eight games that take some, 32 of them within ten seconds of another. The same number of lives lost at any moments gives 32.9. No game
      strikes a person who is down, so calm only said once more how many lives were lost. (Pedersen, Togelius & Yannakakis 2010 found clustered deaths to matter, in levels where they do cluster.) Dropped:
      without it the versions agree on fun at 0.90 (0.88 with it), and the order of the games is the same but for Coast and Warlock, which change places.

    The games as they are now, fun and what it is made of, Blip / C64:

    | | fun | skill | busy | variety | difficulty |
    |---|---|---|---|---|---|
    | serpent | 0.90 / 0.97 | 0.86 / 1.00 | 1.00 / 1.00 | 0.82 / 0.83 | 1.00 / 1.00 |
    | kubo | 0.90 / 0.94 | 0.93 / 1.00 | 0.99 / 0.95 | 0.62 / 0.67 | 1.00 / 1.00 |
    | coast | 0.72 / 0.81 | 0.67 / 0.68 | 0.98 / 1.00 | 0.31 / - | 1.00 / 1.00 |
    | warlock | 0.72 / 0.79 | 0.65 / 0.85 | 0.89 / 0.93 | 0.80 / 0.79 | 0.67 / 0.50 |
    | meteors | 0.75 / 0.69 | 0.58 / 0.46 | 0.94 / 0.92 | 0.85 / 0.85 | 1.00 / 1.00 |
    | adder | 0.68 / 0.73 | 0.46 / 0.62 | 0.88 / 0.90 | 0.81 / 0.81 | 1.00 / 0.83 |
    | bubbler | 0.68 / 0.58 | 0.63 / 0.43 | 0.91 / 1.00 | 0.79 / 0.71 | 0.50 / 0.50 |
    | bouncer | 0.65 / 0.58 | 0.65 / 0.39 | 0.83 / 0.83 | 0.47 / 0.46 | 0.67 / 1.00 |
    | raider | 0.60 / 0.61 | 0.53 / 0.53 | 0.86 / 0.94 | 0.67 / - | 0.50 / 0.50 |
    | defender | 0.61 / 0.54 | 0.58 / 0.43 | 0.96 / 0.95 | 0.44 / 0.48 | 0.50 / 0.50 |
    | orbit | 0.57 / 0.50 | 0.44 / 0.34 | 0.90 / 0.89 | 0.67 / 0.61 | 0.50 / 0.50 |
    | rounds | 0.46 / 0.56 | 0.33 / 0.55 | 0.59 / 0.60 | 0.36 / 0.26 | 0.83 / 0.83 |
    | brawler | 0.39 / 0.47 | 0.22 / 0.39 | 0.74 / 0.73 | 0.46 / 0.42 | 0.50 / 0.50 |
    | rally | 0.48 / 0.34 | 0.25 / 0.15 | 0.81 / 0.69 | 0.32 / 0.41 | 1.00 / 0.50 |
39. **The players see a game's first minute.** Six games took no life from a person in it, and so count as too easy. The person played on for five minutes, three times (lives lost a minute, first minute / the four
    after it):

    | | Blip | C64 |
    |---|---|---|
    | defender | 0.0 / 1.3 | 0.3 / 1.1 |
    | brawler | 0.0 / 0.0 | 0.0 / 0.6 |
    | orbit | 0.0 / 0.2 | 0.0 / 0.0 |
    | raider | 0.3 / 0.4 | 0.0 / 0.3 |
    | bubbler | 0.0 / 0.0 | 0.0 / 0.3 |
    | warlock | 0.3 / 0.2 | 0.0 / 0.3 |

    Defender only begins gently, as it should. Orbit, Raider, Bubbler and Warlock stay easy for a person who sees a quarter of a second late; Bubbler is meant to. The eight others take 0.5 to 2.5 a minute all along.
    The versions agree no better on five minutes (0.82), as their later levels differ, so a minute stays the rule, and `--secs 300` asks about the rest.
40. **Three levels of AI, CHILL, SHARP and WICKED, in every game.** The person played Blip's games for two minutes, three times (lives lost a minute / points a minute; three seeds, so half a life is nothing):

    | | chill | sharp | wicked |
    |---|---|---|---|
    | adder | 0.83 / 4767 | 1.17 / 4358 | 0.67 / 3017 |
    | bouncer | 0.33 / 10067 | 0.50 / 12643 | 1.50 / 6583 |
    | defender | 0.17 / 59388 | 0.17 / 41310 | 0.50 / 36122 |
    | meteors | 0.83 / 5320 | 1.33 / 9148 | 1.50 / 7920 |
    | serpent | 1.67 / 253 | 2.17 / 90 | 1.83 / 63 |
    | kubo | 1.33 / 1987 | 1.83 / 1723 | 1.83 / 2557 |
    | warlock | 0.17 / 6883 | 0.50 / 6592 | 0.33 / 8250 |
    | bubbler | 0.00 / 39960 | 0.00 / 66962 | 0.00 / 63605 |
    | raider | 0.17 / 74720 | 0.00 / 44433 | 0.17 / 40895 |
    | rounds | 1.17 / 2558 | 0.67 / 3533 | 0.33 / 2633 |
    | coast | 1.33 / 59697 | 1.67 / 56934 | 0.50 / 69866 |
    | brawler | 0.00 / 46790 | 0.00 / 46833 | 0.00 / 42875 |

    Bouncer, Defender and Serpent get harder as they should, and Adder pays less. **Warlock, Raider, Rounds, Coast and Brawler show no difference this player can see**: either two minutes are too short, or their WICKED is
    too mild. Not settled.

    Rally's new bat (SHARP) costs it 0.04 in Blip's own fun report (0.52 to 0.48): a better opponent gives fewer points away, and points are what skill is measured by.

    Orbit was the lesson. On WICKED its foes first dived more often, one more at a time, with an extra bolt, aimed at where the ship would be: a bot of 150 ms reaction still got home in three runs of four. A quarter to a half
    more speed and fans of three or five bolts changed no more for the person. Bolts that bend toward the ship, a radian a second where the ship flies 3.2, did: the bot now ends at wave 12 of 24 (24 on SHARP), one of 250 ms at
    the fifth (20). At 1.6, with four more bolts, that slow one ended at the third.
41. **What do the rules not notice?** Every number in Blip's game code was changed by a quarter, one at a time, and the rules and tests played. In eleven games 312 of 665 changes went unnoticed; with the rules
    sharpened it is 271. Brawler went from 98 to 94 of 160 and Raider from 121 to 116 of 190. Coast takes 45 s a change and was not measured. By their names most of what is left is layout, drawing, sound and feel;
    nobody has checked them one by one.

    What was loose in the rules:
    - Waits far from the moment they were about: a stagger of 1.4 s was only looked at after 1.9.
    - One side only: "dizzy no more after 1.7 s" holds for any shorter time too.
    - Seven overlaps in six games that the checker missed, as a case without a level is at SHARP. It sees them now.
    - Words of the test harness that no spec used, and a C64 `stay` that always lasted a second and a half, whatever the rule said.

    Two faults in the games came out of it. Blip's Warlock drew his aim shorter than his fire reaches. On the C64 the two rounds of a fighter exactly dead ahead of Raider's plane passed on either side of it.

## 2026-12-30

Eight hours on the rules and how real three games look. Every game got a rule that plays the whole of it, and most a rule of how near is a hit; where Blip and breadbin differed, one of them was brought to the other.

42. **How long does whoever does nothing last?** A rule plays one step. What a game does by itself (its opponents choosing, its waves going on) is seen by nobody. So the whole game is played, over many seeds, with somebody
    who does nothing or only one dumb thing. SHARP:

    | game | who, and what is counted | at | Blip | C64 |
    |---|---|---|---|---|
    | raider | flies straight on, s | level 1, 4, 7 | 13 / 10 / 9.5 | 17.5 / 15 / 14.5 |
    | meteors | stands still, s | wave 1, 3, 6 | 27 / 16 / 12 | 24 / 18 / 12 |
    | defender | stands still, s | wave 1, 3, 5 | 13 / 7.5 / 5.3 | 13 / 7.8 / 6.0 |
    | orbit | stays in one place, s | wave 1, 10, 22 | 18 / 14 / 10 | within a tenth |
    | kubo | stands at the start, s | stage 11, 14 | 21 / 18 | 19 / 17.5 |
    | brawler | stands there, s | fight 1, 2, 5, 13 | 18 / 17 / 13 / 7.4 | 16 / 14 / 9 / 4.5 |
    | rounds | just rides on, houses | four places across | 4.1 / 5.6 / 6.6 / 6.2 | 4.5 / 5.8 / 6.9 / 6.2 |
    | coast | only holds the gas, km | stage 1 | 0.99 | 0.96 |
    | serpent | makes straight for the food, meals | level 1, 2, 4, 8 | 8.1 / 3.5 / 3.8 / 4 | 10.4 / 4.6 / 2.7 / 4.1 |
    | adder | steers as the rivals do, s a round | round 1, 2, 3, 5 | 3.8 / 6.4 / 9.0 / 7.5 | 6.2 / 6.9 / 8.8 / 7.8 |
    | bouncer | never misses, s a wall | level 1, later | 72 / 43 to 60 | 81 / 44 to 60 |
    | rally | never misses, returns for a point | chill, sharp, wicked | 6 / 11 / 20 | 6 / 10 / 17 |

    Warlock (12 to 16 s in the first chamber) and Bubbler (ten seconds before a toy may touch) have theirs too. No single step had shown any of what this turned up:
    - Brawler: Zenith's laser ended the round a second in, and never came at a guard, which held for good. It waits four seconds now and answers the guard.
    - Warlock: monsters set out toward the entrance, an imp on the wizard within two seconds. WICKED ones, always turning toward the wizard, circled for good in chambers 3 and 5; they turn so at every other wall.
    - Rounds: a rider stood for good behind a parked van, and on the C64 crossing at red was safe, as one car a lane had passed before a rider could be there.
    - Bubbler: C64 toys walked straight to the dragon, half of Blip's time. The clever toy stood on the ledge above for good.
    - Raider's C64 attacks that found no room were lost, so the sky stayed emptier.
43. **How near is a hit?** Asked with something put just inside and just outside. It was wrong in Bubbler and Defender, for the C64's flak in Raider, and most in the C64's Orbit, where a bolt hit from 17 pixels beside the ship. A
    catch is the same question: the C64's Raider had to fly through a crate with its body, where a wing does in Blip. Orbit's star, Coast's bottles, Bouncer's prizes, Adder's egg and Meteors' rocks agreed already.
44. **Which way do things set out?** Counted over many starts. Wrong in Warlock and in the C64's Bubbler, and seen by no rule of one step.
45. **Do the harnesses ask the game?** Not always. Raider's "a round hits" took the health itself, Warlock's "touch imp" the life, Defender's said whether divers come. Those rules held whatever the game did. A harness puts the thing there; the game
    says what comes of it.
46. **Brawler as a fight.** Bodies take up room (two fifths of a height apart), blows stop at the body they meet and drive the two apart, a floored one flies back. The flying kick had won nearly every round; it is slow, stops at a body and can be guarded.
    A child's mashing now wins 97, 99, 71, 49 and 21 rounds in a hundred of the first five fights on the C64 (84, 27, 63, 67 and 19 before): a slope where there was a zigzag.
47. **What of the code do the rules play?** Blip's rules reach 80 to 99 % of the lines of most logic files; least in Brawler's `cpu.rs` (52) and `plan.rs` (45), Raider's `land.rs` (29), `rescue.rs` (64) and `medals.rs` (67), Bubbler's `toys.rs` (64), Kubo's
    `heroes.rs` (66) and Rounds' `hazard.rs` (67). On the C64 it is 90 to 99 %.
48. **The players spent their minute in Brawler choosing a fighter.** On the C64, so its figures until now were partly luck. They are put into the fight now.
49. **Adder's sights, tried and put back.** The C64's rivals see farther than Blip's. With a shorter sight the C64 went from 0.73 to 0.61, and Blip with a longer one from 0.68 to 0.63. Two programs need not have the same numbers to be the same game.
50. **All rules held, and the program did not link.** The rules are played by a build for this computer, which has room for everything. A game is finished when its real program is built and plays.
51. **Does anything go through anything else?** Asked of whole days, trips and chambers, in every game where bodies share a road. It was the best question of the night: five of the answers were yes.

    | game | what went through what | before, Blip / C64 | cause |
    |---|---|---|---|
    | raider | planes in line astern, in a circle | a fifth of the circle / never | each held its place beside the leader, not behind him on the arc |
    | rounds | cars into buses, in a week | 0 / 5 | nobody on the C64 looked ahead |
    | rounds | riders through cars and dogs, in a week | 0 / 5 | the same, and dogs that zigzagged at full pace looked past a rider |
    | coast | cars through cars, in half an hour | 10 / 3 | a street racer at twice the others' pace braked at three lengths; the C64's queen of the road appeared inside a car |
    | warlock | monsters on one tile, in twenty minutes of chamber 10 | 30 / 0 | all chose from the same picture of who stood where |

    All are 0 now. Coast's own test for it had passed: it let the traffic run 40 seconds from the start, and the street racer comes near the last fork. Once everybody gives way, ask also **who stands for good**: a cyclist in a crossing and the car at its line
    waited for each other.
52. **A level of AI that changed nothing.** Rounds, same seed, at CHILL, SHARP and WICKED: for two seeds of four the same round, crash for crash. Only dogs knew the level, and dogs threw nobody. Coast's drivers only changed lanes more or less often, and its test driver made
    8 of 16 routes at CHILL, 16 at SHARP, 8 at WICKED. Now it is about you. Rounds: CHILL cyclists make way when they ring and CHILL drivers let the bike by before they back out; WICKED cyclists who come toward you do not look and drift into your line. Coast: CHILL
    drivers only change lanes out of your way, WICKED ones only into it. Bells, lights and indicators come as early as ever.

    | | CHILL | SHARP | WICKED |
    |---|---|---|---|
    | rounds, houses by the left kerb, doing nothing (Blip / C64) | 11.8 / 11.7 | 4.2 / 4.6 | the same as SHARP |
    | rounds, the good player's points | 6967 / 5983 | 5050 / 5550 | 4517 / 4883 |
    | coast, km down the middle without the brake | 3.0 / 2.4 | 1.8 / 2.6 | 0.9 / 1.3 |
    | coast, routes of 16 made by Blip's test driver | 16 | 16 | 7 |

    First the WICKED drivers in Rounds drifted too. Then no side of the left half was safe, and the good player had 1,850 points: one thing at a time.
53. **The other games' levels.** Doing nothing lasts shorter with each level in Meteors (wave 3: 20 / 16 / 15 s), Defender (8.4 / 7.5 / 4.2), Kubo (stage 11: 25 / 21 / 17) and Warlock (12 to 16 s at SHARP, 8 to 11 at WICKED), on the C64 as in Blip. In Raider it lasts as long
    at each, but the late player sees them: 55,927 / 37,817 / 27,700 points. In Brawler points say nothing about it, as ever; its rules count rounds.
54. **Stand where the warning points, and then beside it.** Raider's laser shows its line for 1.3 seconds before it burns, and in both versions the line drifted off with the giant: whoever stayed in it was safe, and on the C64 it burned eight times its own width beside where it had first shown.
    Every rule about the laser held (how long it shows, how long it burns, how wide it is). Now the line stays where it showed: Blip's gunner keeps to the place, the C64's giant holds its course. The Warlock's fire, Kubo's comet and Defender's ray were right, and have
    the rule now too. Coast's cars signal without saying to which side on the C64, but there are only two lanes to go to.
55. **Toys with plans.** Bubbler was too easy for whoever could run. Now a few toys whisper, tiptoe to the ways out of where the dragon stands, whistle, and come together; and a bait runs off to where the others wait. They find their way through all 14 rooms.
    Every step of a plan is told, and catching one in time spoils it. The fun report has Blip's Bubbler at 0.57 ± 0.03, against 0.54 ± 0.03 before: no loss for the nine rules of their plans.
56. **Rounds is gone.** It had the most to learn of any game (streets, papers, dogs, lights, weather, days) and nobody could say in one sentence what to do. Fun per rule is what the measures ask for; this one never had it.
57. **Specs as pages.** The rules had been written for a parser, with cases in columns set apart by `|`. They are Markdown now: a rule is a heading, a case is a row that is read as a sentence, and levels are drawings in a file of their own. Every case of every rule was compared with
    the old files by a program: the same. One thing came of it: Adder's "seconds a round lasts among rivals" was asked for twice, once for each end of its range, and each time measured anew; the first had been past the end all along.
58. **One file of levels for everybody.** The studio paints a game's `levels.md` itself, and the tiles are named for what the signs mean, so it needed no table of its own. Bubbler's border was drawn with the ledges' sign, and nobody could tell which was which: a wall is `#` now.
59. **Ten fighters.** Fourteen fighters and thirteen fights were more than anybody met on one coin, and four of them (a small one with brothers, a web, a giant, a boss who was not fair) had a rule or two each that no other fighter used. Without them Brawler has twelve rules fewer (90), and nine fights:
    barrels after the second and fourth, the car after the sixth, Lancer and Drake last.
60. **Warlock shows, and does not tell.** Nobody found out by themselves that a stone wants the light, that it has to be cast beside it, and that the stairs stay shut until all is done. The Zelda games teach such things without a page of text: the button's sign
    says what it would do just here, a fairy flies to what matters, and a shut door opens with a sound for what you did. So the way down has a number now, and the light of every deed flies there and takes one off; a wisp goes from the wizard to what is next; and beside a stone
    the game shows what to press. The number and the button are columns in rules that were there, so all of it is two rules more.
    The wisp waits ten seconds after the first chamber: a player a quarter of a second late gets something done every 2.8 seconds, and in 95 of 100 cases within 7.8. The measuring players read no signs, so fun says nothing about it (0.85); people will have to.
    Two more things came of looking with a newcomer's eyes. The Warlock's first line in each chamber now gives its lesson away ("Only light shows my ghosts."). And Blip's spell circle asked for a button on each stone, the C64's only for a step: a step is enough.
61. **Blows that meet.** Two blows thrown at the same moment both landed, and it looked as if each fighter had let the other through. Now they meet in the air: "CLASH!", nobody is hurt, both are thrown back a step and gather spirit. It happens about once in a round, and asks for nothing:
    whoever sees it knows what it was. Fun 0.40 ± 0.05 (0.39 ± 0.06 before), worth the same 0.08. Blows at different heights still trade. On the C64 two blows meet only when they are the same one: there is no memory for more.
62. **A lance for everybody.** Warlock's lance had to be cast within 0.45 seconds of the reveal, and the player who sees everything a quarter of a second late cast about nine in 32 minutes. Now it has 0.8 seconds, and each monster it goes through pays double the last (100, 200, 400): wait until two
    stand in line, and the light that calls the hounds becomes the way to deal with them. The Kennels have a second hound for that, in the imp's place. The late player casts more than 40 in as many minutes; mashing gets 300 points instead of 230.
    Whether the late player gets farther is not shown. With Blip's more forgiving corners in as well: SHARP 3,180 -> 8,120 (12 seeds), CHILL 7,420 -> 4,880 and WICKED 5,170 -> 5,220 (10 each), together 5,130 -> 6,200 ± 1,190. SHARP alone looked like a triumph. That the lance is ready shows on the staff, and the line it would take shows on the floor.
    Tried and left out: SHARP monsters that turn toward the wizard at every third or fourth wall, as WICKED ones do at every other. Fun 0.84 and 0.83 against 0.82 ± 0.03 without: nothing anybody could tell apart, for a rule more and bytes the C64 has not got.
    Standing still in the WICKED Kennels lasts 14 to 40 seconds now (22 to 40 before): with two hounds asleep there is one roaming monster less, and it is luck when one comes by.
63. **Raider with one kind of enemy.** Three fighters in nine formations on eleven paths were more than anybody could tell apart, and a beam, a coughing engine, a glancing round and aces from behind each came a few times in a flight, with a rule or two of their own.
    Now there is a fighter and a red ace, a V and a line, and four paths whose shape shows as they appear: 76 rules instead of 83. Fun 0.62 ± 0.05 in Blip's report (0.57 ± 0.05 before, the same six seeds): the good player gains on mashing (0.35 to 0.43), and more of what comes near misses (0.48 to 0.60).
    Fewer planes come a minute, so the last level asks for 275 instead of 350, to last as long. The giants are named for what is new about them.
