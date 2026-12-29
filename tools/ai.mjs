// ai - compiles what blip-spec uses of blip-ai into lib/ai/code.mjs (clang with a wasm32 target):
//
//   npm run ai        BLIP_AI: blip-ai's checkout, or the one beside this repository

import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = (at) => fileURLToPath(new URL(at, import.meta.url)), ai = `${process.env.BLIP_AI ?? here('../../blip-ai')}/src`;
const work = mkdtempSync(path.join(tmpdir(), 'blip-ai-')), wasm = path.join(work, 'ai.wasm');
execFileSync('clang', ['--target=wasm32', '-nostdlib', '-Oz', '-Wall', '-Wextra', '-I', ai,
  ...['no-entry', 'allow-undefined', ...['next', 'plan', 'tune', 'clear', 'learn', 'best'].map((name) => `export=js_${name}`)].map((o) => `-Wl,--${o}`), '-Wl,-z,stack-size=4096',
  '-o', wasm, here('../lib/ai/glue.c'), ...['plan', 'tune', 'dice'].map((part) => `${ai}/ai_${part}.c`)]);
writeFileSync(here('../lib/ai/code.mjs'), `// Made by npm run ai.\nexport default '${readFileSync(wasm).toString('base64')}';\n`);
rmSync(work, { recursive: true });
