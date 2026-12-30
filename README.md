# blip-spec: games as rules anyone can read, play and weigh

What each of thirteen arcade games does, as pages of Markdown: rules in words and numbers that every version keeps, and that players who
know nothing of the game can learn it from. A change to a game starts here, in its own spec.

| Step | Do |
|---|---|
| Promise | write the rule in `games/<game>/rules.md`: one promise, as an example with numbers |
| Build | make every version of the game keep it: its own tests play every rule |
| Weigh | `node tools/spec.mjs fun --games <module> <game>` plays the real game, before and after: is the fun worth what there is to learn? ([FUN.md](FUN.md)) |
| Tune | `node tools/spec.mjs tune --games <module> <game>` tries the values its `tune` lines name, and says which are the most fun; the rule then says the one chosen, for every version |

What we know so far is in [LEARNED.md](LEARNED.md), and every experiment in [LOG.md](LOG.md). The tools need Node and nothing else: `npm test`,
and `node tools/spec.mjs check`. The `<module>` belongs to a version of the games and says how to start one; the players then play it through a pipe, so
the same players weigh every version ([lib/pipe.mjs](lib/pipe.mjs) has the few lines the two speak).

## The games

This is the only copy of the files. Every version of a game, on any machine, takes them from a release (a tag) and plays every rule against
its own code; nothing here knows how a version is built.

A spec never mentions how a version is built: no pixels, key names, frame counts, sounds, colours or function names. Say
seconds, steps, cells, shares of the field, points, lives.

A spec is easy to read. It begins with one sentence that sums up the game; each part begins with one on what its rules are for; and the rules'
names alone, read in order, tell how the game is played. The levels are drawings in a file of their own, `levels.md`, which a version or an editor can take
them from.

To change a rule: change it here, make the versions keep it from your checkout, tag a release, and let them name it. To add a game: write
`games/<game>/rules.md`, then in each version the test that connects its words to the code.

## The format

```markdown
### A meal pays ten points for each level

| given level | when | then score |
|------------:|------|-----------:|
|           1 | eat  |         10 |
|           2 | eat  |         20 |
|           7 | eat  |         70 |
```

`given` sets the scene, `when` does something, `wait` lets time pass and `then` says what must now be so. Each row plays the rule once, from left to right; a rule
with one case is a list of the same steps. **[FORMAT.md](FORMAT.md) is the exact description**: the grammar, what it means, and what a version of a game must do.

A rule makes one promise, and no two rules promise the same. Look in `shared/` before writing a rule about something every arcade game has.

## Licence

[MIT](LICENSE).
