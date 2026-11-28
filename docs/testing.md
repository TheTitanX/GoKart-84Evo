# Manual regression checklist

Target: original TI-83, preferably Wabbitemu using your own ROM. Test at normal
emulation speed. The first difficulty build was reported working; the final
snapshot still warrants regression testing.

- [ ] Title frame and 2026 TITAN copyright do not overlap.
- [ ] Class menu selects each class; kart rows are 4, 5 and 6 respectively.
- [ ] Left/right steering, 2nd pause and Enter resume work in each class.
- [ ] Road stays within bounds; collision occurs at the displayed wall.
- [ ] Stage advances after 1,000 points; classic speed matches the baseline.
- [ ] Crash animation and ambulance remain aligned in all three classes.
- [ ] Final score, stage and class appear; the ending pun is centered.
- [ ] Score messages follow the matrix below; no lower rank message flashes.
- [ ] Program remains editable and can run repeatedly.

| Score | 50cc | 100cc | 150cc |
| --- | --- | --- | --- |
| <500 | CRASH AND BURN! | CRASH AND BURN! | WELCOME TO 1998! |
| 500–1000 | TRY 100CC NEXT! | WHEEL DONE! | WHEEL DONE! |
| 1001–2000 | TRY 100CC NEXT! | ON A ROLL! | ON A ROLL! |
| 2001–5000 | TRY 100CC NEXT! | KART ATTACK! | KART ATTACK! |
| >5000 | TRY 100CC NEXT! | KART ATTACK! | IN CLASS, HUH? / NICE PRIORITIES! |

Note: score increments by 10; test the exact threshold and the next reachable
score. The game deletes its scratch single-letter calculator variables after
normal exit; back up calculator memory if those variables matter.
