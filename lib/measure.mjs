// The measures of a game: how much fun it is, how simple, and whether the one is worth the other. FUN.md explains them.

import { play } from './players.mjs';

/** What each measure weighs in the fun score. (Close calls, 2, need the dangers' places, which no game gives here yet.) */
export const WEIGHTS = { skill: 3, busy: 1, variety: 1, difficulty: 1 };
/** Deaths a minute that are still fair at a person's reaction time: three lives a minute. */
export const FAIR_DEATHS = 3;

const mean = (xs) => xs.reduce((a, b) => a + b, 0) / Math.max(1, xs.length);
const within = (x) => Math.max(0, Math.min(1, x));

/** 0 to 1: the weighted mean of the measures a game has. */
export function fun(measures) {
  const has = Object.entries(measures).filter(([k, v]) => WEIGHTS[k] && v !== undefined);
  return has.reduce((sum, [k, v]) => sum + WEIGHTS[k] * v, 0) / has.reduce((sum, [k]) => sum + WEIGHTS[k], 0);
}

/** Fewer deaths a minute than this, at a person's reaction time, and the game asks too little. */
const EASY_DEATHS = 1;

/** How well the game asks as much as a person can do: 1 between too easy and too hard. */
function asks(deaths) {
  if (deaths < EASY_DEATHS) return 0.5 + 0.5 * deaths / EASY_DEATHS;
  return deaths <= FAIR_DEATHS ? 1 : within(1 - Math.log10(deaths / FAIR_DEATHS));
}

/** How many times luck's score, and a person's, a good player's has to be for a full measure of skill. */
const OVER_LUCK = 100, OVER_PERSON = 4;
const times = (score, other, full) => within(Math.log((score + 1) / (other + 1)) / Math.log(full));

const total = (games, of) => games.reduce((sum, g) => sum + of(g), 0);
const score = (games) => total(games, (g) => g.score) / games.length;

/** How evenly a player spreads over the screen's 64 places in a game: 1 is everywhere alike. */
function spread({ cells }) {
  const all = [...cells.values()], sum = all.reduce((a, b) => a + b, 0);
  return within(-all.reduce((so, n) => so + (n / sum) * Math.log(n / sum), 0) / Math.log(64));
}

/** The measures of a game, from all that each player played of it together: judged a minute at a time, a game that takes three lives in two minutes
 * would be too easy whenever a minute goes by without a loss. A game without a life to lose is not hard at all: 0. */
function measures({ random, person, good }, danger) {
  const seen = good.filter((g) => g.cells);
  return {
    skill: (times(score(good), score(random), OVER_LUCK) + times(score(good), score(person), OVER_PERSON)) / 2,
    busy: total(good, (g) => g.matter) / Math.max(1, total(good, (g) => g.choices)),
    ...(seen.length && { variety: mean(seen.map(spread)) }),
    // Asked of a person: a good player lets no danger come near, and hardly dies.
    difficulty: danger ? asks(total(person, (g) => g.deaths) / total(person, (g) => g.secs) * 60) : 0,
  };
}

/** Everything there is to learn in a spec: its rules, and those it shares with other games as one. */
export const load = (spec) => spec.rules.filter((r) => r.file === 'rules').length + spec.shares.length;

/** What one thing to learn takes from how simple a game is: at a hundred, nothing is left. */
const LESS_SIMPLE = 0.01;
/** How simple a game is, 0 to 1. */
export const simple = (spec) => within(1 - LESS_SIMPLE * load(spec));

/** A `game` that keeps the spec, played: { fun, simple, worth and each measure, all 0 to 1; sure: how far off fun may well be, when there are
 * seeds to compare (its standard error, by leaving out one at a time: McIntosh 2016); load; scores: { random, person, good } }. */
export function measure(spec, game, { seeds, secs }) {
  const paid = { score: 0, times: 0 };
  const played = Object.fromEntries(['random', 'person', 'good'].map((player) => [player, seeds.map((seed) => play(game, player, seed, secs, paid))]));
  const each = (of) => Object.fromEntries(Object.entries(played).map(([player, games]) => [player, of(games)]));
  const all = measures(played, game.danger), joy = fun(all), easy = simple(spec);
  const without = seeds.map((_, i) => fun(measures(each((games) => games.toSpliced(i, 1)), game.danger)));
  const sure = seeds.length > 1 ? Math.sqrt((seeds.length - 1) * mean(without.map((f) => (f - mean(without)) ** 2))) : undefined;
  return { ...all, fun: joy, sure, simple: easy, worth: joy * easy, load: load(spec), scores: each(score) };
}

/** Which measures go together or pull apart over many games: [{ a, b, r: their correlation }]. */
export function pulls(rows, names) {
  const of = (k) => rows.map((r) => r[k]);
  const pairs = names.flatMap((a, i) => names.slice(i + 1).map((b) => ({ a, b, r: correlation(of(a), of(b)) })));
  return pairs.filter((p) => !Number.isNaN(p.r)).sort((p, q) => p.r - q.r);
}

/** How two lists go together: 1 the same way, -1 opposite ways, 0 neither. Ranks, so one wild value does not decide. */
export function correlation(xs, ys) {
  const ranks = (v) => v.map((x) => (v.filter((o) => o < x).length + v.filter((o) => o <= x).length) / 2);
  const [a, b] = [ranks(xs), ranks(ys)], [ma, mb] = [mean(a), mean(b)];
  const sum = (f) => a.reduce((s, _, i) => s + f(a[i] - ma, b[i] - mb), 0);
  return sum((x, y) => x * y) / Math.sqrt(sum((x) => x * x) * sum((_, y) => y * y));
}
