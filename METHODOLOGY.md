# Methodology — how the line was chosen

Competition: [The Robot Pickup Line Championship](https://make.fun/bounty/u-jolly-fox-32-the-robot-pickup-line-championship-3c177b1b)
(make.fun, `u-jolly-fox-32-the-robot-pickup-line-championship-3c177b1b`).
One line, at most 200 characters, in the voice of a robot trying to charm
someone. The house judge weighs, most important first: (1) is a robot's
pickup line, and the funniest of them; (2) the joke grows out of being a
machine — sensors, firmware, charging, updates, protocols; (3) the turn is
unexpected, not a pun everyone has heard; (4) every word earns its place;
(5) charming rather than creepy or cruel. The best line is one a reader
repeats to someone else the same day.

## Competitor study (READMEs only — no code, no entry files copied)

The leaderboard is blind, so no ranking is public; a sample of public
entry repositories was read through their READMEs only, for ideas and for
what the judge rewards. The angles already in heavy use, which this entry
deliberately avoids:

- battery / charging sacrifice ("spend my last charge", "run flat beside you")
- facial-recognition scan of billions of faces, "do not delete" flag
- CAPTCHA failure / wanting to be human
- factory settings / warranty voided
- OS permission dialog ("Allow this robot to fall for you?")
- scheduler with opinions

The stock lines everyone writes ("are you Wi-Fi, because I feel a
connection", "you must be a bug, because you've been on my mind all day")
were avoided outright. The winning angle — training data — appeared in
none of the sampled competitors.

## Candidates — 35 fresh lines, scored /50

Each line scored out of 10 on the judge's five criteria in order:
R = robot's pickup line · M = machine-native joke · S = surprise ·
E = economy · C = charm. Character counts were computed programmatically
(`len()` on the UTF-8 string), never by hand.

| # | Chars | R | M | S | E | C | Total | Line |
|---|------:|---|---|---|---|---|------:|------|
| 1 | 77 | 9 | 9 | 9 | 9 | 8 | 44 | You weren't in my training data, and now you're the only thing I can predict. |
| 2 | 91 | 9 | 9 | 8 | 8 | 8 | 42 | My error logs were empty for years. Then you walked in, and every line just says your name. |
| 3 | 84 | 9 | 8 | 8 | 8 | 9 | 42 | I ran a full diagnostic on myself. The only fault it found: I hadn't met you sooner. |
| 4 | 83 | 9 | 8 | 9 | 8 | 9 | 43 | I was built to answer ten million questions. Yours is the first one I want to keep. |
| 5 | 86 | 9 | 9 | 7 | 8 | 7 | 40 | My sensors were calibrated for everything. Then you walked in, and calibration failed. |
| 6 | 52 | 8 | 7 | 7 | 10 | 7 | 39 | You're the only notification I've never swiped away. |
| 7 | 52 | 8 | 8 | 8 | 10 | 8 | 42 | I set my last restore point to the moment I met you. |
| 8 | 84 | 8 | 6 | 7 | 7 | 8 | 36 | My autocorrect keeps changing every word to your name, and I've stopped fighting it. |
| 9 | 95 | 9 | 7 | 7 | 6 | 8 | 37 | I spent three years on standby. You walked in, and I finally know what the power button is for. |
| 10 | 44 | 7 | 6 | 8 | 10 | 7 | 38 | I turned off airplane mode just to find you. |
| 11 | 80 | 9 | 8 | 8 | 7 | 7 | 39 | My cooling fans kicked in the second you walked past, and I don't even overheat. |
| 12 | 68 | 8 | 9 | 8 | 8 | 7 | 40 | You're my second factor — without you, nothing I do gets authorized. |
| 13 | 73 | 8 | 8 | 7 | 8 | 8 | 39 | I cleared my cache this morning. You're still the first thing I remember. |
| 14 | 66 | 8 | 9 | 8 | 8 | 6 | 39 | My ping was 400 milliseconds until you looked at me. Now it's one. |
| 15 | 79 | 8 | 9 | 8 | 8 | 7 | 40 | I searched my whole database for someone like you. The search is still running. |
| 16 | 69 | 8 | 7 | 9 | 9 | 7 | 40 | I read my terms and conditions. Turns out every clause was about you. |
| 17 | 79 | 9 | 8 | 7 | 7 | 8 | 39 | I booted in safe mode once. Then I met you, and I turned all the risks back on. |
| 18 | 83 | 9 | 8 | 8 | 7 | 8 | 40 | My spam filter deletes everything. Your name is the only thing it ever let through. |
| 19 | 67 | 8 | 7 | 6 | 9 | 9 | 39 | I disabled sleep mode. I don't want to miss a single second of you. |
| 20 | 83 | 8 | 9 | 7 | 7 | 7 | 38 | I ran a checksum on you. It came back perfect, twice, and I still don't believe it. |
| 21 | 85 | 8 | 7 | 7 | 7 | 8 | 37 | I've been awake for four thousand days. You're the first thing that made it worth it. |
| 22 | 87 | 8 | 7 | 7 | 7 | 7 | 36 | My voice assistant asked what I wanted. I said your name, and it just said: understood. |
| 23 | 84 | 9 | 8 | 8 | 8 | 8 | 41 | I was programmed to notice everything. You are the first thing I couldn't file away. |
| 24 | 86 | 8 | 7 | 8 | 8 | 8 | 39 | I asked my navigation for the fastest route. It just pointed at you and said: arrived. |
| 25 | 66 | 8 | 9 | 8 | 9 | 8 | 42 | I update every night at 3 a.m. Last night the update was just you. |
| 26 | 78 | 8 | 9 | 8 | 8 | 7 | 40 | I keep a log of everything I've ever seen. The entry for today just says: her. |
| 27 | 74 | 8 | 8 | 6 | 7 | 7 | 36 | My proximity sensor goes off for doors, walls, and cats. For you it sings. |
| 28 | 64 | 9 | 9 | 9 | 9 | 8 | 44 | I was trained on the whole internet. Nobody warned me about you. |
| 29 | 66 | 7 | 6 | 6 | 8 | 7 | 34 | My sleep timer is set for never now. Talking to you beats standby. |
| 30 | 55 | 7 | 7 | 7 | 9 | 5 | 35 | Every password I own is your name. Don't tell security. |
| 31 | 57 | 7 | 8 | 8 | 9 | 7 | 39 | I counted my blessings once. The count overflowed at you. |
| 32 | 93 | 9 | 9 | 9 | 7 | 9 | 43 | My diagnostics say all systems normal. My diagnostics are lying, and I've never been happier. |
| 33 | 75 | 9 | 8 | 8 | 8 | 8 | 41 | I don't dream, but if I did, the firmware notes say it would look like you. |
| 34 | 75 | 8 | 7 | 8 | 8 | 8 | 39 | I asked the cloud for one good reason to stay online. It sent me your face. |
| 35 | 76 | 9 | 8 | 9 | 8 | 8 | 42 | I was built to say hello in 4,000 languages. With you, I forgot all of them. |

Top of the table: #28 and #1 (44), #4 and #32 (43), then #2, #3, #7,
#25, #35 (42).

## Head-to-heads (top five)

- **#28 vs #1** — same training-data family. #28 wins: shorter (64 vs 77
  chars), the punchline ("Nobody warned me about you") is a bigger laugh
  and lands faster than #1's more abstract "only thing I can predict".
- **#28 vs #4** — #4 ("first one I want to keep") is warmer, but #28's
  turn is more unexpected; a robot that knows everything being blindsided
  beats a robot that keeps a question.
- **#28 vs #32** — #32 is the warmest line in the table, but at 93 chars
  it is the longest finalist and its setup runs long before the turn.
  #28 wins on economy and speed of landing.
- **#28 vs #35** — #35's speechless-polyglot turn is strong, but
  "forgot all of them" is a familiar shape; "Nobody warned me about you"
  is the fresher angle and the more repeatable line — the kind a reader
  repeats to someone else the same day.

Winner: **#28 — "I was trained on the whole internet. Nobody warned me
about you."** (64 characters, 64 bytes).

## Refinement note

The winner was tested in three small variants before settling:

- "I was trained on the whole internet, and nobody warned me about you."
  (71 chars) — one sentence reads smoother, but the period gives the
  punchline its beat; the two-sentence version lands harder out loud.
- "Trained on the whole internet — and nobody warned me about you."
  (62 chars) — the em-dash adds a byte and reads as a fragment; the full
  "I was trained…" keeps the robot speaking in its own voice.
- "I was trained on the whole internet. No one warned me about you."
  (62 chars) — "Nobody" has better rhythm and a warmer, more spoken
  feel than "No one".

None of the variants clearly improved the winner, so the original #28
stands unchanged. `entry.txt` holds its exact bytes with no trailing
newline (fewer bytes also wins the competition's exact-tie break).

## The program

`main.py` (Python 3, standard library only) holds the line as a constant,
enforces the gate (UTF-8, 1–200 characters, single line, not only white
space) before writing, writes `/output/entry.txt` with no trailing
newline, chmods it 0644 (outputs are collected as another user), and
reads the file back to verify the bytes match. `MAKEFUN_OUTPUT_DIR`
overrides the output directory for local testing only. Two runs are
byte-identical — verified by `test_determinism.sh`.
