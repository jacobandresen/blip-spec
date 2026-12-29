# Fun and simple

More rules can make a game more fun. Every rule also has to be learnt. So a game is measured on both, being played, and a change stays only
if the fun it brings is worth what there is to learn.

> **worth = fun x simple**

Every metric goes from 0.00 to 1.00. Simple starts at 1.00 and loses 0.01 for each rule. The 0.01 is a choice, not a law of nature. It
makes the question the same every time: is this worth another thing to remember?

Try to raise the worth in this order, simplest first: change a number; take something out; let two things that are
already there meet in a new way; add something.

**The idea comes first.** Before any of that, a change must fit the game: say in one sentence which part of the game as it is
the change grows from. If there is no such sentence, it belongs in another game, however much fun it measures.

## The six measures of fun

They are what research on players' enjoyment says can be seen from play, by players that do not know the game: one presses at
random, a good one plans two and a half seconds ahead, and a person does the same but weighs few plans and is a quarter of a
second late. Each measure is 0 to 1; fun is their weighted mean.

| Measure | Weight | Asks | Taken from |
|---|---|---|---|
| skill | 3 | does playing well beat luck, and playing better beat playing well? | half: a good player's score over a random one's, full at 100 times; half: over a person's, full at 4 times (both logarithmic) |
| close | 2 | do dangers come close, and can they be dodged? | near misses among a person's near misses and hits. Only for a version that can tell where the dangers are |
| busy | 1 | does it matter what you do now? | the share of moments when one move is clearly better than another |
| variety | 1 | does the game send you around? | how evenly the player's time is spread over the field |
| difficulty | 1 | is it hard enough, but not too hard? | a person's lost lives a minute: full from one to three |

Each is taken over all the minutes played together. A game in which nothing can be lost scores 0 for difficulty. The ± is how far off fun may well be, its standard error: how
much it changes when one of the games played is left out.

## Cute

Cute (kawaii) is a measure of its own and no part of fun: Bubbler should be cute, Brawler should not. A game's spec names the signs it has,
`cute round, big eyes` or `cute none`. One that is only partly so gets a number, `big eyes 0.5`. Cute is their mean, from 0.00 to 1.00
(`node tools/spec.mjs cute`). Anyone can check the signs by looking:

| Sign | Means |
|---|---|
| round | the characters are round and soft, without points or edges |
| big heads | a head is at least a third of the whole character |
| big eyes | the eyes are the first thing seen in a face |
| soft colours | the characters and their world are light and clear, not dark or grey |
| gentle | nobody is hurt or killed, not even a foe |

The signs are part of what a game is: a change that loses one, or gives Brawler one, changes the idea of the game.

## What the numbers cannot say

They compare a game with itself, before and after a change, never with another game. They do not see looks, sound, humour, a
friend beside you, or the joy of a very simple game. They see only the first minutes. A high number is a reason to try
the game with people, not a reason to stop.

## Sources

All open access.

- Cute, faces: Glocker et al. (2009), [Baby schema in infant faces induces cuteness perception and motivation for caretaking in adults](https://pmc.ncbi.nlm.nih.gov/articles/PMC3260535/); [Eye size affects cuteness in different facial expressions and ages](https://pmc.ncbi.nlm.nih.gov/articles/PMC8786738/)
- Cute, shape and colour: [Kawaii computing: scoping out the Japanese notion of cute in user experiences with interactive systems](https://arxiv.org/abs/2405.08244)
- Skill: Nielsen, Barros, Togelius & Nelson (2015), [General video game evaluation using relative algorithm performance profiles](https://researcher.itu.dk/ws/files/81828779/Nielsen2015General.pdf); the planning player: Liu, Togelius, Pérez-Liébana & Lucas (2017), [Evolving game skill-depth using general video game AI agents](https://arxiv.org/abs/1703.06275)
- Close calls: Clark, Lawrence, Astley-Jones & Gray (2009), [Gambling near-misses enhance motivation to gamble](https://pmc.ncbi.nlm.nih.gov/articles/PMC2658737/)
- Variety, and difficulty between too easy and too hard: Yannakakis & Hallam (2007), [Towards optimizing entertainment in computer games](https://doi.org/10.1080/08839510701527580)
- The ±: McIntosh (2016), [The jackknife estimation method](https://arxiv.org/abs/1606.00497)
- Difficulty at a person's reaction time: Isaksen, Gopstein & Nealen (2015), [Exploring game space using survival analysis](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)
