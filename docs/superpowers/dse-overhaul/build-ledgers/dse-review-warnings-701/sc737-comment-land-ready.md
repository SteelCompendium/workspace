**Two asks:** (1) release 7.0.2 — yes/no? (2) add release attestations — yes/no? (A GitHub workflow rebuilds and attests main.js and styles.css when you publish a release; your release steps stay the same.)

7.0.2 is ready to land. It removes the "Direct Filesystem Access" warning: the plugin no longer bundles the unused library that had the `fs` call. The `eval()` finding goes with it.

What changes in 7.0.2:

- No `fs` and no `eval` in main.js anymore. The build now fails if either ever comes back.
- `fast-uri` updated past the security advisory.
- No feature changes. styles.css is byte-identical to 7.0.1.

Correction to my first comment: the 12 "duplicate" CSS declarations stay. They are deliberate fallbacks that a house test requires.

Still listed after 7.0.2 (on purpose): the e2e test-driver warnings (test code, never shipped), the folder trash call (must never delete permanently), one `new Function` in the schema checker, the CSS browser-support / `:has` / `!important` notes, clipboard and vault listing (real features).

Checks: full Obsidian lifecycle 63/64 (the one failure is the known SC-719), full e2e 1008/1024 ok with 0 failed, screenshots unchanged (freeze 280/280). Independent review: no blocking findings.
