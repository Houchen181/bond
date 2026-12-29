// Copies Bond's two skills from the live server into this repo, so every install path serves the same bytes:
//   skills/<name>/SKILL.md                  (skills CLI, Hermes, ClawHub)
//   plugins/<name>/skills/<name>/SKILL.md   (Claude Code plugins)
// The main skill is checked against the SHA-256 the server publishes at /v1/meta before anything is written.
//
//   node scripts/sync-skills.mjs [base-url]
import { createHash } from 'node:crypto';
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const base = (process.argv[2] ?? 'https://bond.tail269ee5.ts.net').replace(/\/$/, '');
const root = join(dirname(fileURLToPath(import.meta.url)), '..');

async function text(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${url} answered ${res.status}`);
  return res.text();
}

const meta = JSON.parse(await text(`${base}/v1/meta`));
const skills = { bond: await text(`${base}/skill.md`), 'bond-ads': await text(`${base}/ads/skill.md`) };
const hash = createHash('sha256').update(skills.bond).digest('hex');
if (hash !== meta.skill_sha256) throw new Error(`skill.md hash ${hash} differs from /v1/meta ${meta.skill_sha256}`);

for (const [name, body] of Object.entries(skills)) {
  for (const path of [join(root, 'skills', name, 'SKILL.md'), join(root, 'plugins', name, 'skills', name, 'SKILL.md')]) {
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, body);
  }
}
console.log(`synced bond (sha256 ${hash.slice(0, 12)}...) and bond-ads from ${base}`);
