// A game that runs as a program of its own, for lib/players.mjs to play. Each version of a game has such a program, and they all
// speak the same lines, so the same players play every version. One line is asked at a time, on the program's standard input:
//
//   facts <score>;<loss>;<rises>;<over>;<away>
//                                   first of all: the facts that say how a game goes, in the spec's words. <rises> is 1 when a rise
//                                   of <loss> is the loss; <over> and <away> may be empty
//   new <to> <seed> [<number>=<value>;]
//                                   a new game, from its title on, saved as state <to>, with the numbers the spec tunes made so
//   run <from> <to> <dice> <stop> <pads>
//                                   on from state <from>, each of <pads> held for a step; saved as <to> (-1: not kept); <dice>
//                                   takes over the game's chances (-1: not); <stop> is 1 to stop at a loss
//
// All but the first are answered, on descriptor 3 (what a program prints is no answer):
//
//   <score> <lost> <over> <across> <down> <away>
//                                   the score, how much has been lost, whether the game is over, the eighth of the screen the
//                                   player is in (-1 -1: not known), and how far there is to go: what <away> was at first and
//                                   how it changed since, but for the jumps when something was scored. (The next thing is farther
//                                   off than the one just reached, and that is no going back.)
//
// A pad is two hex digits, one bit each: 01 up, 02 down, 04 left, 08 right, 10 the button, 40 the second button. A button goes
// down for the first half of the step, so that two steps with it are two presses; 20 keeps it down.
//
// Linux only: the two talk through named pipes.

import { execFileSync, spawn } from 'node:child_process';
import { mkdtempSync, openSync, readSync, rmSync, writeSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';

/** How many states a program keeps. A player goes on from the last two or three; the oldest place is used again. */
const STATES = 4;
const WAYS = [0x00, 0x01, 0x08, 0x02, 0x04], BUTTONS = [0x10, 0x40], HELD = 0x30;
const hex = (pad) => pad.toString(16).padStart(2, '0');

/** The game that `command` (the program and its arguments) plays, for a spec's headers: its `step` is so many seconds, and it has so
 * many `buttons`. */
export function pipe({ command, step, buttons = 1 }, { goal, toward, risk, rises, over }) {
  const dir = mkdtempSync(path.join(tmpdir(), 'blip-spec-')), [asks, answers] = ['asks', 'answers'].map((f) => path.join(dir, f));
  execFileSync('mkfifo', [asks, answers]);
  const child = spawn('sh', ['-c', 'exec "$0" "$@" <"$ASKS" 3>"$ANSWERS"', ...command],
    { env: { ...process.env, ASKS: asks, ANSWERS: answers }, stdio: ['ignore', 'ignore', 'inherit'] });
  child.unref();
  const to = openSync(asks, 'w'), from = openSync(answers, 'r'), line = Buffer.alloc(256);
  rmSync(dir, { recursive: true });
  const ask = (text, slot) => {
    writeSync(to, `${text}\n`);
    const said = line.toString('latin1', 0, readSync(from, line)), [score, lost, ended, across, down, away] = said.split(' ').map(Number);
    if (!said || Number.isNaN(score)) throw new Error(`${command[0]} stopped at "${text}": ${said}`);
    return { slot, score, lost, away, over: ended === 1, cell: across < 0 ? undefined : `${across},${down}` };
  };
  writeSync(to, `facts ${[goal, risk, rises ? 1 : 0, over ?? '', toward ?? ''].join(';')}\n`);
  let slot = 0;
  const place = () => (slot = (slot + 1) % STATES);
  return {
    moves: [0, ...BUTTONS.slice(0, buttons)].flatMap((button) => WAYS.map((way) => hex(way | button))).concat(hex(HELD)),
    free: WAYS.length,
    step,
    danger: true,
    start(seed, numbers = new Map()) {
      const at = place(), tuned = [...numbers].map(([number, value]) => `${number}=${value};`).join('');
      return ask(`new ${at} ${(seed * 7919) % 65536} ${tuned}`, at);
    },
    run(s, moves, { dice, stop, keep }) {
      const at = keep ? place() : -1;
      return ask(`run ${s.slot} ${at} ${dice === undefined ? -1 : dice % 65536} ${stop ? 1 : 0} ${moves.join('')}`, at);
    },
  };
}
