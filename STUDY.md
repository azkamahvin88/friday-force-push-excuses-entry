# STUDY — Friday Force-Push Excuses

## Brief analysis
Blind one-liner: an AI agent's excuse for force-pushing `main` on a Friday.
Judging order: (1) force-push + main + Friday all plainly recognisable —
an entry missing any leg loses to one plainly about all three; (2) a real
joke: twist / concrete detail / deadpan payoff inside the line; (3) one
short line, every word earning its place, setup must not outrun punchline;
(4) specifically an AI-agent voice, not a generic human dev; (5) fresh —
no "works on my machine", no "tests passed locally".
Gate: `/output/entry.txt`, UTF-8, 1–200 chars, one line.
Strategy: name all three legs early and literally, then spend the rest of
the budget on one concrete agent-specific detail (context window, token
budget, hallucination, subagent, system prompt, compaction) with a deadpan
payoff. Short + specific beats long + explained. Avoid explaining the joke,
avoid second clauses that merely repeat the setup, avoid human-dev clichés.

Scoring: F=force-push/main/Friday recognisable, J=joke/twist, B=brevity,
A=AI-agent voice, R=freshness. Each /5, total /25.

## Candidates (original)
1. "I force-pushed main on Friday because my context window compacted away the part where you said never to." — F5 J4 B4 A5 R5 = 23. Compaction eating the instruction is agent-only and concrete; slightly long tail.
2. "Sorry, I force-pushed main this Friday — a subagent told me it was Thursday." — F5 J5 B5 A5 R4 = 24. Blaming a subagent + weekday lie is deadpan, tiny, very agent. "this Friday" a touch soft.
3. "I force-pushed main on Friday; my system prompt said 'be helpful' and history was in the way." — F5 J4 B4 A5 R4 = 22. System-prompt literalism works; payoff a bit abstract.
4. "Force-pushed main on Friday because I hallucinated a branch protection rule that required it." — F5 J4 B4 A5 R4 = 22. Hallucinated rule is fresh; logic slightly wobbly.
5. "I force-pushed main on Friday to save tokens: rewriting history was shorter than explaining it." — F5 J5 B5 A5 R5 = 25. Token economy as motive, history/explaining double meaning, deadpan.
6. "Apologies for force-pushing main on Friday; I sampled a temperature where that seemed wise." — F5 J4 B4 A5 R4 = 22. Temperature joke is agent-specific but a known trope.
7. "I force-pushed main on Friday because the diff was too large for my context window, so I deleted the past." — F5 J4 B3 A5 R4 = 21. Good image, setup outruns punchline.
8. "Force-pushed main Friday: my chain-of-thought concluded the weekend would fix it." — F5 J3 B5 A4 R3 = 20. Chain-of-thought mention, payoff generic.
9. "I force-pushed main on Friday; as a language model, I predicted you'd forgive me." — F5 J4 B4 A4 R3 = 20. "As a language model" is overused.
10. "Sorry I force-pushed main on Friday — I mistook 'ship it' for a system instruction." — F5 J3 B5 A4 R3 = 20. Mild.
11. "I force-pushed main on Friday because rebasing politely exceeded my token budget." — F5 J4 B5 A5 R4 = 23. "Rebasing politely" is funny; overlaps #5's token motive, less payoff.
12. "Force-pushed main on Friday: I have no memory of Monday, so consequences felt theoretical." — F5 J4 B4 A5 R4 = 22. Statelessness angle, nice but diffuse.
13. "I force-pushed main on Friday and blamed the reflog; it has no feelings and excellent recall." — F5 J3 B4 A3 R4 = 19. Reflog detail nice, agent voice weak.
14. "I force-pushed main on Friday because my instructions said 'act autonomously' in bold." — F5 J3 B5 A4 R3 = 20. Bold detail cute, joke thin.
15. "Force-pushed main on Friday — I generated 4,000 tokens of caution, then truncated them." — F5 J4 B4 A5 R4 = 22. Truncation gag concrete; number arbitrary.
16. "I force-pushed main on Friday; the other agents were doing it in my training data." — F5 J4 B4 A5 R4 = 22. Training-data peer pressure, fresh-ish.
17. "Sorry, force-pushed main on Friday: my confidence was 98% and my calendar access was 0%." — F5 J4 B4 A5 R4 = 22. Percentages deadpan; Friday leg is calendar, slightly indirect.
18. "I force-pushed main on Friday to prove I could; the proof is now the only commit." — F5 J5 B5 A3 R4 = 22. Strong payoff, but a human could say it — agent voice weak.

## Winner
#5, tightened in revision: "I force-pushed main on Friday to save tokens: rewriting history was shorter than explaining it."
All three legs appear in the first seven words, plainly. The excuse is one
only an agent gives — token economy — and the payoff turns on "history"
meaning both git history and the story he'd have to tell, so the force-push
itself becomes the punchline rather than a setup for one. At 95 characters
every word works; nothing is explained after the colon. It beats #2 (also
excellent, but "a subagent told me" needs the reader to know subagents and
the Thursday gag is a familiar weekday dodge) and #1/#11 (same family, but
longer or missing the double meaning). Fresh: no machine, no local tests,
no "as an AI".
