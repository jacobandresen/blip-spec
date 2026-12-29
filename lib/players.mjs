// The players that measure a game. None of them knows it: they press at random, or plan a few seconds ahead by trying
// moves on a copy (blip-ai's planner). They play any game that is given to them as this:
//
//   moves             everything the player can hold for one step
//   free              how many of them, the first, press no button
//   step              how long that is, in seconds
//   danger            whether there is a life to lose
//   start(seed, numbers)
//                     a new game, with any `numbers` (Map: a number the spec tunes, to its value), as a state: { score, lost: how many lives, over: whether it has ended, away: how far there is to go
//                     to the next thing, and to all after it: less with every step nearer, below 0 in the end, cell: the part of the field the player is in, if it says }
//   run(state, moves, { dice, stop, keep })
//                     the state after the moves, the old one untouched. With dice the game's own chances are not told; stop at a
//                     lost life; keep it if it will be played on from

import { planner } from './ai/index.mjs';

/** How far ahead a player plans, in moves, and how many plans it tries. A person weighs far fewer: hardly more than where to go next.
 * (LOG.md 6 and 12.) */
const AHEAD = 10, TRIES = { good: 100, person: 12 };
/** What a lost life weighs against a good moment. */
const LIFE = 4;
/** And the whole way to the next thing. (Serpent's good player scored 23 without, 337 at 1 and 107 at 4.) */
const NEARER = 1;
/** What a press of a button costs, so that nobody presses for nothing: ten of them less than what counts as a choice that matters.
 * (Rounds' good player threw all its papers in the gardens: 3333 points without, 5050 with it; LOG.md 31.) */
const EFFORT = 0.005;
/** How often a person's move comes a step too late. (Without it nobody lost a life in eleven of fourteen C64 games; at 0.15 the lives lost
 * a minute are nearest those of Blip's person, though no rate comes very near.) */
const SLIP = 0.15;
/** A person's reaction time (seconds), as in Blip's bots. */
const REACTION = 0.25;

function dice(seed) {
  let a = seed >>> 0;
  return () => { a = (Math.imul(a, 1664525) + 1013904223) >>> 0; return a / 4294967296; };
}

/**
 * `secs` seconds of a game by a player: 'good', 'person' (good, but late) or 'random'. A game that ends starts again, and the
 * scores add up. Returns what the measures need.
 *
 * Nobody tells a player what counts for much: a good moment is what one has `paid` on average, in this game and those before.
 * Coming nearer to the next thing is worth a little too, and going back takes as much, so that nothing is won by to and fro
 * (potential-based shaping: Ng, Harada & Russell 1999).
 */
export function play(game, kind, seed, secs, paid = { score: 0, times: 0 }) {
  const gain = (s, before) => (s.score - before.score) / (paid.times ? paid.score / paid.times : 1) + NEARER * (before.away - s.away);
  const roll = dice(seed * 31 + 7), late = kind === 'person' ? Math.round(REACTION / game.step) : 0;
  const said = { score: 0, deaths: 0, choices: 0, matter: 0, secs };
  const waiting = Array(late).fill(game.moves[0]);
  const player = TRIES[kind] && planner({ moves: game.moves.length, length: AHEAD, tries: TRIES[kind], seed });
  let s = game.start(seed), held = game.moves[0];
  for (let at = 0; at < secs; at += game.step) {
    if (player) {
      // A late player thinks from where the moves already on their way will lead.
      const from = late ? game.run(s, waiting, { stop: true, keep: true }) : s, chances = Math.floor(roll() * 2 ** 32);
      waiting.push(game.moves[player.next((plan) => {
        const end = game.run(from, plan.map((move) => game.moves[move]), { dice: chances, stop: true });
        const presses = plan.filter((move) => move >= game.free).length;
        return gain(end, from) - LIFE * (end.lost - from.lost) - EFFORT * presses;
      })]);
      said.choices++;
      said.matter += player.most - player.least > 0.1;
    } else waiting.push(game.moves[Math.floor(roll() * game.moves.length)]);
    // A person's hands slip too: now and then the last move is held a step too long.
    const move = waiting.shift();
    if (!late || roll() >= SLIP) held = move;
    const next = game.run(s, [held], { keep: true });
    if (next.score > s.score) { paid.score += next.score - s.score; paid.times++; }
    if (next.cell) (said.cells ??= new Map()).set(next.cell, (said.cells.get(next.cell) ?? 0) + 1);
    if (next.lost > s.lost) said.deaths++;
    s = next;
    if (s.over) { said.score += s.score; s = game.start(seed + 1000 + Math.round(at / game.step)); }
  }
  said.score += s.score;
  return said;
}
