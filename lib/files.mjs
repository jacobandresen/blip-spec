// The specs' files: games/<game>/rules.md, levels.md beside it, and shared/.

import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { parse } from './parse.mjs';

const ROOT = new URL('../', import.meta.url);
/** The games there are specs of, by name. */
export const GAMES = readdirSync(new URL('games', ROOT)).sort();
/** A game's spec, with all that belongs to it. */
export const read = (game) => parse(readFileSync(new URL(`games/${game}/rules.md`, ROOT), 'utf8'), (name) => {
  const file = new URL(`${name.startsWith('shared/') ? '' : `games/${game}/`}${name}.md`, ROOT);
  return existsSync(file) ? readFileSync(file, 'utf8') : undefined;
});
