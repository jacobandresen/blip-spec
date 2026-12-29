// The specs' own tool. Needs only Node.
//
//   node tools/spec.mjs check [game ...]    are the specs well made?
//   node tools/spec.mjs cute  [game ...]    how cute is each game, by the signs its spec names?
//   node tools/spec.mjs fun --games <module> [game ...]
//                                           how much fun, how simple, and what pulls against what? Plays the real games: the
//                                           module's default export says how to start one, by its name (lib/pipe.mjs).
//                                           --seeds 1,2,3 and --secs 60 say how long
//   node tools/spec.mjs tune  --games <module> [game ...]
//                                           which values of the numbers it may tune make a game the most fun? --tries 100 games
//
// Without names: all of them.

import { readFileSync, readdirSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { tuner } from '../lib/ai/index.mjs';
import { long, overlaps } from '../lib/check.mjs';
import { measure, pulls, WEIGHTS } from '../lib/measure.mjs';
import { cuteness, parse, share, SIGNS } from '../lib/parse.mjs';
import { pipe } from '../lib/pipe.mjs';

const ROOT = fileURLToPath(new URL('../', import.meta.url));
const [command, ...names] = process.argv.slice(2);
const option = (name, otherwise) => { const at = names.indexOf(name); return at < 0 ? otherwise : names.splice(at, 2)[1]; };
const seeds = option('--seeds', '1,2,3').split(',').map(Number), secs = Number(option('--secs', 60)), tries = Number(option('--tries', 100)), from = option('--games');

const text = (name) => readFileSync(path.join(ROOT, `${name}.spec`), 'utf8');
const read = (name) => parse(share(text(name), (shared) => text(`shared/${shared}`)));
const games = readdirSync(ROOT).filter((f) => f.endsWith('.spec')).map((f) => path.basename(f, '.spec')).filter((name) => !names.length || names.includes(name)).sort();
const table = (head, rows) => console.log([head, head.map(() => '---'), ...rows].map((r) => `| ${r.join(' | ')} |`).join('\n'));

function check() {
  for (const name of games) {
    const said = [];
    try {
      const spec = read(name);
      for (const o of overlaps(spec)) said.push(`line ${o.line}: checks ${o.fact} just as line ${o.other} does`);
      for (const l of long(spec)) said.push(`line ${l.line}: "${l.name}" takes ${l.steps} steps: more than one promise?`);
    } catch (e) { said.push(e.message); }
    if (said.length) process.exitCode = 1;
    console.log(`${said.length ? 'FAIL' : 'ok  '} ${name}${said.map((s) => `\n  ${s}`).join('')}`);
  }
}

function cute() {
  const said = games.map((name) => ({ name, ...read(name) })).toSorted((a, b) => cuteness(b) - cuteness(a));
  table(['game', 'cute', ...SIGNS], said.map((s) => [s.name, cuteness(s).toFixed(2), ...SIGNS.map((sign) => s.cute.get(sign) ?? '')]));
}

/** The module's games, played through a pipe: each by its name and spec. */
async function version() {
  if (!from) throw new Error('--games: which module plays them?');
  const { default: start } = await import(pathToFileURL(path.resolve(from)));
  return (name, spec) => pipe(start(name), spec);
}

async function tune() {
  const game = await version();
  for (const name of games) {
    const spec = read(name), numbers = [...spec.tune.keys()], values = [...spec.tune.values()];
    if (!numbers.length) continue;
    const plays = game(name, spec), search = tuner({ sizes: values.map((v) => v.length), seed: 1 });
    const chosen = (now) => new Map(numbers.map((number, i) => [number, values[i][now[i]]]));
    const played = (now, seeds) => measure(spec, now ? { ...plays, start: (seed) => plays.start(seed, chosen(now)) } : plays, { seeds, secs });
    for (let seed = 1; seed <= tries; seed++) search.learn(played(search.now, [seed]).fun);
    // Judged on games it was not found on, and with how sure that is: a gain smaller than both errors together is none.
    const best = search.best(), judged = (now) => {
      const { fun, sure } = played(now, Array.from({ length: 10 }, (_, i) => 10001 + i));
      return `${fun.toFixed(2)} ± ${sure.toFixed(2)}`;
    };
    console.log(`${name}: fun ${judged(null)} as it is, ${judged(best)} with ${[...chosen(best)].map(([number, value]) => `${number} = ${value}`).join(', ')}`);
  }
}

async function fun() {
  const game = await version(), measures = Object.keys(WEIGHTS);
  const rows = games.map((name) => { const spec = read(name); return { name, ...measure(spec, game(name, spec), { seeds, secs }) }; });
  const shown = ['fun', 'sure', 'simple', 'worth', ...measures];
  table(['game', ...shown.map((k) => (k === 'sure' ? '±' : k)), 'to learn', 'luck scores', 'a person', 'a good player'],
    rows.map((r) => [r.name, ...shown.map((k) => r[k]?.toFixed(2) ?? ''), r.load, ...Object.values(r.scores).map(Math.round)]));
  // Over fewer games than eight, chance alone pulls hard.
  const sure = 2 / Math.sqrt(rows.length);
  if (rows.length < 8) return;
  console.log(`\nWhat goes together (1) or pulls apart (-1); weaker than ${sure.toFixed(2)} could be chance:\n`);
  table(['this', 'and this', 'pull'], pulls(rows, [...measures, 'simple']).filter((p) => Math.abs(p.r) >= sure).map((p) => [p.a, p.b, p.r.toFixed(2)]));
}

const run = { check, cute, fun, tune }[command];
if (run) await run(); else { console.error('node tools/spec.mjs check | cute | fun | tune'); process.exitCode = 2; }
