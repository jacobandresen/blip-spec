# blip-spec: the rules of Blip's games

Each `<game>.spec` says what a game does, in words and numbers that hold for any version of it. Blip's Rust games are the
original: a spec describes what they do today. Other versions (breadbin's C games for the C64) keep the same rules. This
is the only copy of the files: each version reads them from here, and its own tests play every rule against its own code.

A spec never mentions how a version is built: no pixels, key names, frame counts, sounds, colours or function names. Say
seconds, steps, cells, shares of the field, points, lives.

A spec is easy to read. Its first line is a comment that sums up the game in one sentence; each section starts with one
on what its rules are for; and the rules' names alone, read in order, tell how the game is played.

## Playing the rules

Blip names the release it keeps (`VERSION` in `crates/blip/src/spec.rs`) and fetches it when its tests first run. Breadbin
reads a checkout beside its own. With `BLIP_SPEC=<absolute path>` either plays the files in that directory instead.

```sh
cargo test --release -p kubo keeps_the_rules     # in blip
make -C docs/play/studio rules-kubo              # in breadbin; `rules` plays every game's
```

To change a rule: change it here, make Blip's test pass with `BLIP_SPEC` set to your checkout, tag a release and name it
in Blip; then breadbin's. To add a game: write `<game>.spec`, then the test that connects its words to the code
(`spec.rs` in the game's crate in blip, `docs/play/studio/examples/<game>/test/rules.c` in breadbin).

## Format

```
# Anything after a hash is a comment.
game Serpent

rule A meal pays ten points for each level
  given level = 1 | 2 | 7
  when eat
  then score = 10 | 20 | 70
```

| Line | Means |
|---|---|
| `rule <sentence>` | starts a rule, named by what it promises |
| `given <fact>`, `given <fact> = <value>` | sets the scene; what is not set is as at the start of a new game |
| `when <act>`, `when <act> = <value>` | the player or the game does something |
| `wait <seconds>` | the game runs on |
| `then <fact> <op> <value>` | what must now be so: `=` `!=` `<` `<=` `>` `>=`, or `~` for within a tenth |

Steps run in the order written, and `when` may follow `then`. A value is a number or one of `yes` (1), `no` and `none` (0),
`up` (1), `right` (2), `down` (3), `left` (4). Values set apart by `|` play the rule once for each; a line with one value
keeps it every time. Words go by case the same way: `when hit wall | hit rock`. Every case is played with three random
seeds, so a rule about something random must hold always.

A fact left to chance, such as the seconds to the next danger, is tried many times: `then` holds for the least and the
most of it, so two lines with `>=` and `<=` say what it may be.

## Scenes

What only one level, stage, round or place has is a scene: which one it is, what is true of it, and its map.

```
key @ start
key o cube
key L lamp

scene Lamplight
  given stage = 2
  |       @       |
  |      o o      |
  |     o L o     |
```

A scene takes the same steps as a rule. A map is drawn between bars, after them: each character is a word of the file's
`key`, a space is "nothing", and round the map there is nothing either. A `key` line stands before the first map that uses
it; `#` and `|` cannot be keys. Every place of the map is compared with the game's own, where the map stands among the
steps: a scene can show its map and then play on it.

A version must know every fact and act in the file: one it does not know fails the rule. Where a word is not plain, a
comment in the spec says what it means.

## Licence

[MIT](LICENSE).
