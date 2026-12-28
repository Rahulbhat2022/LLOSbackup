> Working report. Its codes are its own and do not match those in *Rules Audit.md*. Script names refer to temporary files that were not kept.

# Magic audit

Scope: `rules.js` (MAGIC_THEORY, SPELL_MECHANICS, CONCENTRATION_RULES, ETHER_STRAINS, ACTIONS, WOUND_RULES), `spells_ref.txt` (153 spells, all read), Source Weaver as sample caster, Rogue as sample martial. Drafts used only where named. 9 of the 153 spells are level 9 and hidden on the site (`SPELL_LEVEL_CAP = 8`), so 144 are visible.
Scripts: `magic_calc.js`, `magic_martial.js` (200,000 trials), `magic_loops.js`, same folder. **C** = computed, **J** = judged.

## Assumptions
- A die succeeds on 6+ (50%) unless stated. Casting pool = spellcasting ability + points in spellcasting Focus. No casting pool or DC is written anywhere.
- Realistic pool by caster level: 6 (levels 1-4), 7 (5-8), 8 (9-12), 9 (13-16), 10 (17+). Source Weaver has no ability increases in its progression, so growth must come from Focus points.
- Spell level N opens at caster level 2N-1 (Source Weaver tiers: 1, 3, 5...). The site only says "adequate skill tree point". Points = 2 x caster level.
- Turn = 1.5 AP. Source Weaver gains no extra AP in its progression; Rogue gains a half action at 4, 9 and 13.
- 1 minute = 10 rounds. **Round length is not defined.**
- Fortitude 4 target. Deep wound slots are 2 under COMBAT_RULES ("Max wounds equal to Fortitude (half deep, half shallow)") or 4 under STATS/WOUND_RULES (shallow maximum = Fortitude, deep unspecified). Both shown.
- "Fills deep slots" means dying, not dead: WOUND_RULES only kills when slots are full "and time passes again".

# Part 1. Findings

## MAG-01 Critical. Printed success counts make spells of level 4+ nearly uncastable
**Text:** components list "successes needed", e.g. Chain Lightning S 6, V 5, M 5; Meteor Swarm S 9, V 9, M 8. No pool or DC is given.
**Numbers (C):** chance that every component succeeds first try, averaged over all spells of the level, DC 6:

| Spell level | pool 6 | 7 | 8 | 9 | 10 | 12 | 16 |
|---|---|---|---|---|---|---|---|
| 1 | 73.6% | 82.5% | 88.8% | 93.0% | 95.7% | 98.5% | 99.8% |
| 2 | 31.9% | 45.0% | 58.0% | 69.4% | 78.6% | 90.5% | 98.6% |
| 3 | 6.1% | 14.4% | 26.3% | 40.0% | 53.7% | 75.8% | 95.4% |
| 4 | 0.06% | 0.56% | 2.5% | 7.4% | 15.8% | 40.6% | 82.7% |
| 5 | 0.2% | 1.3% | 4.7% | 11.3% | 21.3% | 46.5% | 84.7% |
| 6 | 0 | 0 | 0.06% | 0.4% | 1.7% | 10.6% | 53.2% |
| 7 | 0 | 0 | 0 | 0.04% | 0.25% | 3.2% | 34.8% |
| 8 | 0 | 0 | 0 | 0 | 0 | 0.1% | 8.6% |

Level 4 is harder than level 5 because more of its spells have three components. Pool needed for a 50% first-try cast: Force Catapult 5, Flash Freeze 8, Fireball 11, Disintegrate 13, Brahmanda 16, Thanatos 18, Meteor Swarm 21. A pool of 8 can never roll 9 successes, so at pool 8 every level 8 spell needing 9+ is impossible even with infinite retries.
**Fix:** cap the requirement. Suggested successes per component: 1 / 2 / 2 / 3 / 3 / 4 / 4 / 5 for levels 1-8 (secondary components 1 lower), and let AP carry the difficulty. At pool 8 a component needing 3 succeeds 85.5%, needing 4 63.7%, needing 5 36.3%.

## MAG-02 Critical. The casting roll itself is undefined
Missing after grepping `rules.js`, `index.html`, `classes.js`, `spells.js`:
- the pool and the DC. Five names are used for what may be one number: "spellcasting Focus skill", "Focus" (a Composure skill), "Art of Spellcasting Focus", "spellcasting focus proficiency", "spellcasting threshold". "Spell attack" (Force Catapult) is a sixth;
- what a **failed** component costs: AP only, the whole spell, or the points;
- whether a failed component can be rolled again on the same turn, and whether other locked components survive;
- when points are paid. Only dissipation loses "spell points already spent";
- how a component longer than a turn works. "2 Actions" cannot fit in 1.5 AP, and the lock-in rule only protects *completed* components, so partial progress is unprotected;
- whether damage during casting forces a check. The website's checks cover "sustaining" only; COMBAT_RULES and the draft ("starting notes.md", Concentration system) treat multi-turn casting as concentrating;
- which spells are rituals. "Proficient spellcasters can cast spells in 1 action that take others 2" (ACTIONS) has no mechanic behind it.

**Why it matters (C), average turns to finish with free retries and kept locks:**

| Spell | pool 7 | 8 | 9 | 10 | 12 |
|---|---|---|---|---|---|
| Fireball | 5.6 | 3.8 | 3.0 | 2.6 | 2.2 |
| Particle Beam | 13.2 | 8.3 | 6.0 | 4.8 | 3.7 |
| Chain Lightning | 21.9 | 10.5 | 6.5 | 4.7 | 3.1 |
| Thanatos | never | 543 | 114 | 42 | 12.9 |
| Meteor Swarm | never | never | 1,070 | 205 | 32 |

**Fix:** print one casting box: "Roll spellcasting ability + Art of Spellcasting Focus, DC 6. Pay all points when you start. A failed component costs its AP; keep your locks and try again on a later AP. Long components accumulate AP over turns. Any wound while components are locked forces a concentration check."

## MAG-03 Critical. Learning is impossible from level 4 and practically impossible at level 3
**Text (MAGIC_THEORY, Learning Spells):** "Arcana check (DC: 6 + spell level). You need successes equal to the spell level squared. Each attempt takes 1 hour."
**Numbers (C), one attempt:**

| Level | DC | Needs | pool 8 | pool 10 | pool 12 | pool 16 |
|---|---|---|---|---|---|---|
| 1 | 7 | 1 | 98.3% | 99.4% | 99.8% | ~100% |
| 2 | 8 | 4 | 19.4% | 35.0% | 50.7% | 75.4% |
| 3 | 9 | 9 | 0 | ~0 | 0.01% | 0.15% |
| 4 | 10 | 16 | 0 | 0 | 0 | ~0 |
| 5+ | 11+ | 25+ | impossible for any pool: a d10 cannot roll 11 | | | |

DC reductions do not solve it, because the success count is also a floor on pool size. Even at DC 6, level 3 needs at least 9 dice (1.1% at pool 10) and level 4 at least 16.
**Fix:** make it an extended project: DC 6 + half the spell level (round down, max 9), successes accumulate across hourly attempts to the level squared. At pool 8: level 1 takes about 1 hour, level 3 (DC 7) about 3 hours, level 5 (DC 8) about 10 hours, level 8 (DC 10) 80 hours.

## MAG-04 Critical. Glyph of Warding banks unlimited spells for a year
**Text (Aegistry L2):** "holds a single spell of level 3 or lower that you know and pay the point cost for now"; "Until triggered or 1 year"; surface may be "a page, a container"; trigger may be "a specific word is spoken nearby". No limit on active glyphs, and points return on a long rest.
**Numbers (C):** a level 5 caster has 10 points, exactly one Fireball glyph (4 + 6) per day. After 30 days of downtime, 30 pages triggered by one word deal 30 x 6d10 = 180d10, a mean of 90 wound successes. Each glyph is a separate hit, and Brace runs out after your Art of Brace points. Touch of Decay glyphs (4 + 1) give two per day.
It also bypasses combat AP and component rolls, and it outclasses the Source Weaver's own Glyph Creation (once per long rest).
**Fix:** max active glyphs = Art of Spellcasting Focus points, immobile surfaces only, one trigger event fires one glyph, and the invested points stay unavailable until it triggers or is dismissed.

## MAG-05 Critical. Aether focus gives endless spell points
**Text (Aether focus):** Uncommon "Recover 1 spell point at the start of each of your turns while concentrating"; Rare adds "cost 1 fewer spell point per round"; Very Rare recovers 2; Legendary 3. The strain is "available to purchase reliably in shops", "No side effects".
**Net points per turn sustaining one spell (C), recovery counted once per turn:**

| Tier | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|
| Uncommon | 0 | -1 | -2 | -3 | -4 | -5 |
| Rare | **+1** | 0 | -1 | -2 | -3 | -4 |
| Very Rare | **+2** | **+1** | 0 | -1 | -2 | -3 |
| Legendary | **+3** | **+2** | **+1** | 0 | -1 | -2 |

- Mage Hand (level 1, "Costs no spell points", 10 minutes' concentration) is the ideal battery. If "costs no points" covers upkeep, even the Uncommon tier gains +1 per turn.
- A Rare focus refills a level 10 caster (20 + 3 points) from empty in 23 turns. Every fight then starts full, and Tend Fibers (2 points per shallow wound) becomes free healing between fights.
- With a Rare focus any number of level 1 concentration spells cost nothing to hold.
- If recovery is read as per spell, it multiplies again.
**Fix:** replace recovery with "reduce total concentration upkeep by 1 / 1 / 2 / 3 per turn, minimum 1 per spell". Remove all point recovery outside rests.

## MAG-06 Critical. Repeatable permanent upgrades: Prometheus Unchained
**Text (Metametrics L7, 13 points):** "one of their stats increases by 2 permanently and that stat's cap increases by 2"; "The caster permanently loses 1 point from a stat of their choice". No limit per target.
**Numbers (C):** each cast is +2 where you want it and -1 where you do not care. Five casts turn Intellect 5 into 15 for 5 points of dump stats, which also adds 10 dice to casting and learning. Other choices grant permanent damage-type immunity, one type per cast, or dual concentration. (Dual concentration does nothing: everyone may already hold any number of spells.)
**Fix:** once per target ever, caster loses 1 from their spellcasting ability, drop the dual-concentration option.

## MAG-07 Critical. Mutual Undying Covenant makes two characters unkillable
**Text (Vitalics L8):** "the bonded creature cannot die while you live"; "A caster may hold only one Covenant at a time." Nothing stops two casters bonding each other. A cannot die while B lives, B cannot die while A lives. Permanent, no upkeep. Text also does not say what happens to the half of the wounds that is not transferred.
**Fix:** a creature may be part of only one Covenant, in either role, and a wound that fills both creatures' slots kills both.

## MAG-08 Critical. Mental damage skips the halving step
**Text:** physical wounds "divide the number of successes by 2"; mental: "each wound directly eats at the psyche", slots = Resolve, and full slots = "effectively brain-dead".
**Numbers (C):** chance to fill every mental slot in one hit:

| Attack | Resolve 3, no reaction | Resolve 4 | Resolve 5 | Resolve 4 with Strengthen Psyche (7 dice) |
|---|---|---|---|---|
| 4d10 (Eclipse, each turn) | 31.3% | 6.3% | 0% | 0.05% |
| 6d10 (Norn's Cut, resisted) | 65.6% | 34.4% | 10.9% | 1.1% |
| 12d10 (Norn's Cut, failed) | 98.1% | 92.7% | 80.6% | 32.4%, but the spell says it "cannot be blocked or dodged" |

Eclipse averages 2 mental wounds per creature per turn in a 20m radius: a Resolve 4 creature is brain-dead in about 2 turns. There is no dying window, no stabilising, and no recovery rule beyond "easier to recover from". Norn's Cut is typed Psychic but says "wound successes", so the track is unclear.
**Fix:** halve mental successes (round down, minimum 1 if any remain), make full slots "broken: unconscious", and state a recovery rule such as 1 slot per long rest.

## MAG-09 Critical. The Binding Root is a guaranteed kill
**Text (Verdancy L6, 11 points):** "They cannot move, cannot take reactions... spend a half action to cause the roots to tighten, the target takes 10d10 wound successes... once per round. No concentration requirement." There is no save at all, although movement control should be a threshold save.
**Numbers (C):** 5 successes = 2.5 deep wounds per round for 0.5 AP and 0 points, with no reaction allowed. A 4-slot target is full in about 2 rounds. Killing it off means cutting 6 roots of 4 shallow + 2 deep wounds each that regenerate 2 shallow per round. Compare Disintegrate: 14d10 once for 9 points.
**Fix:** Agility + Acrobatics threshold save, concentration, tighten for 4d10, and allow a break-free action.

## MAG-10 Major. Upkeep makes nearly every printed concentration duration false
**Text:** "each turn you are concentrating on a spell you must spend spell points equal to that spell's level", against durations of 10 minutes or 1 hour.
**Numbers (C):** cost for the full listed duration, and rounds affordable at the level the spell opens after paying for the cast:

| Spell | Listed | Points for full duration | Points owned | Rounds affordable |
|---|---|---|---|---|
| Haste L3 | 3 rounds | 11 | 10 | 2 |
| Eclipse L4 | 1 min | 43 | 14 | 2 |
| Phantom Image L3 | 10 min | 302 | 10 | 2 |
| Soul Fetter L4 | 10 min | 403 | 14 | 2 |
| Animate Remains L2 | 1 hour | 1,202 | 6 | 2 |
| Thread Sight L5 | 1 hour | 3,003 | 18 | 3 |
| Bone Army L6 | 1 hour | 3,606 | 22 | 2 |
| Pale Tide L8 | 1 hour | 4,807 | 30 | 2 |

All 51 concentration spells last 1-3 rounds at entry level. Conflicts with the general rule: Shifting Step ("1 pt/turn", rising by upcast), Unseen Hand ("10 min per spell point"), Mage Hand (free), Restructure ("until concentration lapses"), Warm Flicker ("expending 1 spell point"). Undefined: whether upcasting raises upkeep, whether the casting turn is paid, and whether upkeep applies out of combat.
**Fix:** three duration types. *Combat* concentration: upkeep = half the level, rounded up, per round, max 1 minute. *Scene* concentration (10 min or more): one payment of the spell's level per interval, no per-round cost. *No concentration*: listed duration. Mark each spell.

## MAG-11 Major. Lasting spells without concentration are far better than those with it
Because of MAG-10, the strongest version of an effect is the one that avoids upkeep:
- **Undead:** Corpse Tide (L3, 6 points, 10 min, no concentration) gives 3 servants, +2 per 3 points. 18 points buys 11 corpses in one cast. Animate Remains (L2) and Bone Army (L6, 20 servants) burn 2 and 6 points per turn. Each servant has 1 action, so 3 corpses add 3 AP per turn, twice the caster's own 1.5. Each separate attacker also forces a separate 0.5 AP Dodge, and each extra enemy in melee raises the target's DC by 1 (Flanking). Servants' slots, attack pools and "stats/1.5" rounding are not given.
- **Pale Tide (L8):** kills rise "at full stats", up to "twice your spellcasting level" = 30 at level 15.
- **Finger of Death:** a permanent zombie each cast, capped at one: a good model.
- **Sprout Pulse:** "Variable" cost with no minimum, 5 m3 structure, 7 wounds, no concentration; a wall for 0 or 1 points.
**Fix:** total undead controlled = Art of Spellcasting Focus points from all sources, groups act as one mob with one attack, and "Variable" always means at least 1.

## MAG-12 Major. Temporal Anchor and other reset loops
**Text (Chronophotometry L4, 8 points):** mark "wound state, spell point total, and status conditions... return to the marked state".
- **Points (C):** at level 20, 40 points: cast (32 left), spend 32, snap back to 32. That is 72 points for 40, for one action. At level 10: 20 becomes 32.
- **With Lay on Hands (L7, 12 points):** its whole price (1 shallow wound, all points lost, no casting until a long rest) is a wound state, a point total and a status. The Anchor removes all of it. 20 points total, so available from level 13 (26 points).
- It also clears the Kinetics lockout from The Pull of Ruin and the Vital Surge or Haste debt.
- **The Wheel Reversed** restores spell points for everyone but the caster: a party-wide refill once a week.
**Fix:** Anchor restores position and wounds only. Self-inflicted spell costs and spell points can never be reversed.

## MAG-13 Major. Time Stop, Contingency and simultaneous delivery
- **Time Stop (L6, 12 points):** 1d4+1 private rounds = 5.25 AP on average, up to 7.5. Harmful instants "fire at the start of the first normal round", all together. The target pays 0.5 AP per Dodge from its *next* turn and the rules do not say whether it may go into debt. With banked glyphs (MAG-04) points stop mattering. Unstated: is upkeep paid during private rounds, and do Haste's rounds and debt tick there? If they do, the lost Haste turn is served while enemies are frozen.
- **Contingency (L5, 9 points):** "when I die" + Resurrection Pulse (L4, 8 points) is a self-resurrection for 17 of the 18 points at level 9. It skips the components, though the spell still asks for a "check vs DC 6".
- **Haste (L3):** no rule against stacking. Two Hastes give +2 actions a turn, and "loses their next turn entirely" is one shared debt. One Haste for 3 rounds nets +3 AP minus one lost turn: +1.5 AP for a 1.5 AP target, 0 AP for a level 13 Rogue with 3 AP. The debt means nothing if it falls after combat.
**Fix:** general rule: the same spell never stacks on one creature. Time Stop delays at most one harmful spell. Contingency may not hold a spell that returns the dead. Haste debt is 1 AP from each of the next turns equal to the rounds gained.

## MAG-14 Major. Blood Clot and Voidglass loops
- **Blood Clot focus Rare and up:** "Spells heal 1 shallow wound" (Uncommon says "Damage spells"). Mage Hand is free, half action, needs 1 success: 3 casts = 3 shallow wounds per turn for 0 points, or 6 with Legendary. Cantrip Light works too at half an action because of the vocal surcharge. Even at Uncommon, Touch of Decay on a weed heals 1 for 1 point, half the price of Tend Fibers.
- **Death recovery:** "When a creature you damaged dies... recover 2 spell points" (3 at Legendary). Touch of Decay costs 1. Killing a caged rat nets +1 or +2 points per action. At Legendary the kill also makes the next spell that turn cost 8 less with +3 successes per component: Thanatos for 5 points.
- **Voidglass Legendary consumed:** "Unlimited spell points for 10 min", then "no spell point limit for 3 rounds". These contradict each other. Since upcasting has no cap (MAG-15), any reading allows infinite damage dice.
- **Voidglass focus:** "+4d10" on every damage spell turns the 1-point Touch of Decay into 8d10. Not stated: per target, per tick, per leap?
- **True Ether:** "Spells cost 1 pt less" / "-2" has no minimum. At -2, all 36 spells of cost 2 or less are free (this counts the 3 already free and the Variable ones). Only Voidglass Uncommon says "minimum of 1".
- **Component DC reductions (C):** at DC 2 (Legendary consumed), a pool of 10 casts Chain Lightning ~100%, Thanatos 85%, Meteor Swarm 50%. High-level magic works *only* on drugs. That could be a good theme, but should be on purpose.
**Fix:** kill and heal triggers need a hostile creature that was a real threat, max once per round. No ether reduces a cost below 1. Replace "unlimited" with +24 points. Bonus dice apply once per casting.

## MAG-15 Major. Upcasting has no ceiling
"You may upcast by expending more points for improved effects." Nothing limits the points.
**Numbers (C):** at 20 points Disintegrate deals 24d10 with **no** extra casting time (needs the same 6 and 5 successes); Concentrated UV, a level 2 spell needing 4/3/2 successes, deals 21d10 but slows down; Thread Ward absorbs 20 successes for one half action and 2 successes. Low-level spells with easy components scale past high-level ones that cannot be cast (MAG-01).
**Fix:** total points in a spell may not exceed twice your highest castable spell level + 2, and every +2 points adds a half action.

## MAG-16 Major. Damage efficiency is upside down
**Dice per spell point (C):** Touch of Decay **4.0** (4d10, 1 point, 1 AP). Next: Particle Beam 2.33 (14d10, 6 points), Mjolnir 1.75, Thanatos 1.69, Finger of Death and Disintegrate 1.56, Force Catapult and Flash Freeze 1.5, Fireball 1.0, Shockwave 1.0.
- Particle Beam (L3, 6 points, 3 AP) deals the same 14d10 as Disintegrate and Finger of Death (L5, 9 points).
- Flash Freeze (L2, 4 points, 1.5 AP) deals the same 6d10 as Fireball (L3, 6 points, 2 AP); Fireball only wins with several targets.

**Against a martial (C), wound successes per use, no reaction / target dodging with 6 dice:**

| Source | AP | Points | Mean | vs Dodge | 2+ deep wounds, no reaction |
|---|---|---|---|---|---|
| Longsword, 6 dice | 1 | 0 | 2.48 | 0.72 | 21% |
| Rogue L1, rapier, Sneak I | 1 | 0 | 2.80 | 1.25 | 29% |
| Rogue L7, rapier 7 dice, Sneak III | 1 | 0 | 4.10 | 2.59 | 64% |
| Rogue L13, rapier 9 dice, Sneak IV | 1 | 0 | 5.20 | 3.70 | 83% |
| Touch of Decay | 1 | 1 | 2.00 | 0.24 | 6% |
| Fireball, per target | 2 | 6 | 3.00 | 0.67 | 34% |
| 14d10 (Disintegrate) | 2 | 9 | 7.00 | 4.03 | 97% |
| 28d10 (Mjolnir) | 5 | 16 | 14.0 | 11.0 | 100% |

Spell figures assume the cast succeeds. **Per day at level 5** (10 points): all Touch of Decay = 40d10 = 20 successes; or one Fireball (3 per target) + 4 Decays = 11. A sword at 2.48 matches that 20 in about 8 attacks, or 5-6 turns, and never runs out. So casters are weak single-target sources in long days, and dominant in one short fight with area spells. (Rogue numbers assume Sneak Attack each turn.)
**Fix:** target about 1 die per point for area, 1.5 for single target. Touch of Decay 2d10. Particle Beam 9d10. Fireball 8d10.

## MAG-17 Major. One-shot thresholds
**Chance to fill all deep slots in one hit, no reaction / Brace with Fortitude dice (C):**

| Dice (example) | Fort 4, 2 slots | Fort 4, 4 slots | Fort 6, 3 slots | Fort 6, 6 slots |
|---|---|---|---|---|
| 6 (Fireball L3) | 34% / 5.5% | 0 / 0 | 1.6% / 0% | 0 / 0 |
| 10 (Pressure Wave L5) | 83% / 40% | 5.5% / 0.7% | 38% / 3.8% | 0 / 0 |
| 14 (Particle Beam L3, Disintegrate L5) | 97% / 76% | 40% / 12% | 79% / 25% | 0.7% / 0% |
| 20 (Meteor L8, one meteor) | 100% / 97% | 87% / 58% | 98% / 72% | 25% / 3.8% |
| 22 (Thanatos L7) | 100% / 99% | 93% / 72% | 99% / 83% | 42% / 9% |
| 28 (Mjolnir L8) | 100% / 100% | 99% / 95% | 100% / 97% | 83% / 43% |

- Under the "half deep" reading, a level 3 spell already drops a normal person 97% of the time. The capacity contradiction must be settled before any dice are tuned.
- Four stacked meteors = 80d10, mean 40 successes, 20 deep wounds.
- Thanatos: a *successful* save still deals 22d10, a mean of 5.5 deep wounds, so the save barely matters.
- "Fewer than 3 successes on their reaction roll" riders (Shockwave, Wither, Fire, Cold and others): Brace with Fortitude 4 gives 3+ only 31% of the time, and a target with no reaction left has no roll at all.
**Fix:** choose deep slots = Fortitude, cap spell dice at about 4 + 2 x level (level 8 = 20d10), and make a successful save against death effects deal half dice.

## MAG-18 Major. Threshold saves scale with the caster only, and the DC is missing
**Text:** "successes needed to resist = the caster's points in their spellcasting focus skill". No DC in the general rule.
**Chance to resist (C), DC 6:**

| Focus points | 3 dice | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| 1 | 88% | 94% | 97% | 98% | 100% | 100% |
| 2 | 50% | 69% | 81% | 89% | 97% | 99% |
| 3 | 13% | 31% | 50% | 66% | 86% | 95% |
| 4 | 0 | 6% | 19% | 34% | 64% | 83% |
| 5 | 0 | 0 | 3% | 11% | 36% | 62% |
| 6 | 0 | 0 | 0 | 2% | 15% | 38% |

- Spell level has no effect. Blind (L1, 1 point) is as hard to resist as Eye of the Storm. With Focus 4 or more, untrained targets have almost no chance.
- Fixed-number spells (Petrify 4; Thanatos, Age, Transmute Flesh, Norn's Cut 5; Separation 6) become **easier** to resist than a level 1 spell once the caster has Focus 6.
- One success short = "the full effect". There is no partial result.
- Several spells print a stray DC (Hallucinogenic Spores 6, Consecrate Ground 7, Eye of the Storm 8) without a success count.
**Fix:** needed successes = 1 + half the spell level (round up), +1 at Focus 3 and +1 at Focus 5, always DC 6. Falling exactly one short gives a reduced effect (one round, or half damage).

## MAG-19 Major. Cheap lockdown at level 1
- **Chains from the Grave** (2 points, 2 AP, touch): no initial save, no duration limit, no concentration. Escape costs an action and "successes equal to your spellcasting threshold", pool unstated. At threshold 4 against 5 dice each action works 19% of the time, 5.3 actions on average; at threshold 5, 32 actions; a target with 4 dice can **never** escape threshold 5 (C). Restrained creatures cannot Brace, Block or Strengthen Psyche.
- **Reconfigure Matter** (2 points, 1 AP): on a failed save, restrains everyone on 5m of ground until their next turn, removing Brace and Block for the follow-up. It also turns 5m cubes of castle wall to sand ("Instant", so permanent) for 2 points. That ends sieges, doors, vaults and dungeons.
- **Blind** (1 point, 0.5 AP): three casts in one turn. At Focus 3 against 5 dice, at least one failure 88% of the time. "Blinded" is not defined anywhere, and the radius includes allies.
- **Weapon Shift** (L2, half action): one failed threshold save cancels an attack entirely.
**Fix:** Chains gets an Agility + Acrobatics save, 1 minute limit and -1 success needed per failed escape. Reconfigure Matter lasts 1 minute, 1m cube of worked stone per point. One casting of the same control spell per target per turn.

## MAG-20 Major. Paralysis converts full successes into deep wounds
**Text (WOUND_RULES):** "An unconscious or paralyzed creature does not divide; they take deep wounds equal to the full successes."
**Numbers (C):** against a paralysed target one level 7 Rogue attack gives 2+ deep wounds 96%, 4+ 64%, 6+ 18%. A plain 6-dice longsword gives 2+ 77%, 4+ 21%.
- **Soul Fetter (L4, 7 points, 2.5 AP):** paralysis through a threshold save. The caster affords 2 rounds at level 7, usually enough for one ally to kill anything with 4 slots. Its own 3d10 averages 1.5 deep wounds per action.
- **Stillness of the World (L6, 11 points):** freezes everyone in 20m, excluding 4 allies, up to 3 rounds. If "frozen in place" counts as paralysed, the whole enemy side takes full deep wounds. Not stated.
- Petrify, "Frozen" (Cone of Cold) and "stunned" (Thanatos, Chain Lightning) are equally unclassified.
**Fix:** publish a conditions list and say only *Paralysed* and *Unconscious* skip halving. Taking any wound gives a paralysed target an immediate new save, and full deep wounds are capped at 3 per hit.

## MAG-21 Major. Spell point economy: tiny pools, no recovery rule
"Spellcasters have twice their spellcasting level in spell points." **No text says when points return.** Long and short rests are never defined. Multiclass "spellcasting level" is undefined.
**(C):** a caster at the level a spell opens can cast it 1-2 times a day: level 1: 2 points; L3 Fireball at level 5: 10 points = 1 cast; L5 at level 9: 18 = 2 casts of 9; L8 at level 15: 30 = 1 Meteor Swarm. A level 1 caster has two Touch of Decay per day, or one Force Catapult.
**Fix:** points = 2 x caster level + spellcasting ability. A long rest restores all, a short rest restores points equal to your ability score, once per day.

## MAG-22 Major. Defences against magic are either undefined or useless
- **Counterspell** (L3, 5 points, 1 AP): needs 5 somatic successes *and* a contested win. Combined odds with equal pools: 9% at pool 7, 15% at 8, 26% at 10 (C). It also says "begins casting" though casting takes 2-3 turns.
- **Magical resistance** costs points "equal to the enemy caster": 16 to shave about 4 successes off Mjolnir's 14. No AP cost given. Without spending points, Dodge removes 3 for 0.5 AP.
- **Vector Redirect** (3 points): 5 dice = 2.5 successes, worse than a free 6-dice Dodge except to protect allies.
- **Opportunity attacks** trigger when someone "casts magic". Per component or per spell? A three-component spell could draw three.
- **Block against spells** has two rules: ACTIONS adds shield *dice*, SPELL_MECHANICS adds block value as *bonus successes*. They differ by a factor of 2.
- **Reaction debt**: no limit on AP spent from the next turn.
**Fix:** Counterspell needs only the contested roll. Resistance costs 0.5 AP and half the enemy's points. One opportunity attack per spell. Block adds dice.

## MAG-23 Major. Raw Casting has features but no rules on the site
Raw casting appears 0 times in `rules.js` and 25 times in `classes.js`. The only procedure is in the draft `Näs/Source weaver.md`: somatic only, successes needed = points spent, DC 6, minimum one half action, damage = points in d10s, minus one die per 5 feet of width or per extra creature.
At Raw Casting V (10 points) it needs 10 successes for 10d10, 0.1% on ten dice unless extra Actions add rolls (C). Perfect Flow says raw casting "ignores concentration checks": that could mean free upkeep or only no wound checks.
**Fix:** move the draft procedure into the core chapter with success need = half the points, and say that each extra action adds a full roll to a running total.

## MAG-24 Minor. Spell Mantle feeds points
**Text (Aegistry L3):** "recover 3 spell points" per absorbed spell. An ally can throw Guiding Wind (1 point) and lose the contest on purpose. One contest per round covers the 3 upkeep; upcast to two contests: +6 for the holder, -3 upkeep, -2 for allies = +1 net per round (C). With a Rare Aether focus the base version gains +3.
**Fix:** recover points equal to half the absorbed spell's cost, hostile casters only.

## MAG-25 Minor. Concentration checks are lenient at low level, hopeless at high level
**(C)** pool 8: level 1 holds 100% shallow / 94% deep; level 3 86% / 45%; level 5 36% / 6%; level 6 14% / 1%. High-level concentration ends on the first hit. A hit normally causes both a deep and a shallow wound, and the text does not say if that is one check or two.
**Fix:** successes needed = half the level, rounded up; one check per hit at the worse DC.

## MAG-26 Minor. References to things that do not exist here
"Advantage" (Foresight, Lay on Hands, and the concentration rules), "death saves" (Death Ward, Mass Restoration), "1 hp" / "5 hp" (Death Ward, Verdant Titan), "0 hitpoints" (Blood Clot), "0 wounds" (Particle Beam, Unmaking, Disintegrate), "exhaustion" levels (Resurrection Pulse and others), "Knock spells" (Arcane Lock), "darkvision", "tremorsense", "antimagic fields", "Medium / Huge", "general alignments" (Protection Circle). Fall damage appears only in Anti-gravity Field (2d10 per 5m). Permanent Illusion names a "Metametrics Counterspell or Spellbreaker of level 3", but Spellbreaker is Aegistry level 5. "Beast Metal" corruption is mentioned once and not explained.
**Fix:** use the replacements in Part 3.

# Part 2. Per-spell issues
Severity: C critical, M major, m minor. Spells with no entry had no spell-specific problem; general findings still apply to them.

| Spell | Sev | Issue | Fix |
|---|---|---|---|
| **Kinetics** | | | |
| Force Catapult L1 | M | "Roll dice equal to your spell attack" contradicts auto-hit | Delete the attack roll |
| Shifting Step L1 | m | Dodge DC -1 per 2 points, no floor | Floor DC 3 |
| Feather Fall L2 | m | Reaction "no action cost from next turn"; free counter to all falls | Fine if intended; say "free reaction" |
| Unseen Hand L2 | M | "Variable", no minimum; per-point duration contradicts upkeep | Minimum 2 points, no upkeep |
| Vector Redirect L2 | m | Weaker than a free Dodge | 5 dice + Focus |
| Momentum Siphon L3 | M | No initial save written; failing *and* succeeding both move the target; release is 10m + 4d10 as a free action | Threshold save on cast |
| Shockwave L3 | m | Hits allies; damage and radius both cheap at 1.5 AP | "Creatures you choose" or accept |
| Gravitic Collapse L4 | m | 6d10 per turn plus pull with 5m radius: escape needs Athletics every turn | Damage only on failed save |
| Orbit L5 | M | Origin point 15m, "tightens 2m" to what? 8d10 at start, no repeat stated | State when damage repeats |
| Pressure Wave L5 | m | "Deafened" undefined | Define |
| Anti-gravity Field L6 | m | 15m radius sphere, fall up to 30m = 12d10 on drop, more than the spell level suggests | Cap at 6d10 |
| Stillness of the World L6 | C | Mass lock; is "frozen" paralysed? Save is only to break free and costs 1 AP | Save on cast; not paralysed |
| The Pull of Ruin L7 | M | "Third concentration round" release 22d10 in 60m, inside the caster's likely position; upkeep 7 a turn on 26 points | Allow 1 minute at reduced upkeep |
| Mjolnir's Descent L8 | M | 28d10; "cannot be blocked or dodged by any magical means" is unclear about mundane Dodge | State which reactions work |
| Separation L9 | m | "Any size" of non-living matter for a touch | Cap volume |
| **Luministry** | | | |
| Blind L1 | M | See MAG-19; includes allies; Blinded undefined | Define, exclude caster and 1 ally per Focus |
| Cantrip Light L1 | m | Free action but "cannot be stacked or repeated freely"; fuels Blood Clot | See MAG-14 |
| Refraction L1 | M | "Perfect invisibility" for 2 points; "instant" duration; Perception "equal to spellcasting ability" uses the attribute, not Focus | Lasts 1 round per point |
| Concentrated UV L2 | M | +1d10 per *single* point, unlimited | +1d10 per 2 points |
| Scrying Eye L2 | M | 1 hour needs 1,201 points | Scene duration |
| Particle Beam L3 | C | 14d10 at level 3, equal to level 5 spells; "0 wounds" | 9d10 |
| Permanent Illusion L3 | m | Wrong counter spells named; illusions stack without limit | Fix reference |
| Eclipse L4 | C | Mental damage to everyone in 20m every turn | See MAG-08; 2d10 |
| Revelation L5 | m | Only drops effects "for 1 round"; "Instantaneous" vs "Instant" | Unify |
| Veil of Non-Being L5 | m | "Detection auras", magical sight; collapse only at end of turn, so an attack from it counts as surprise | State surprise |
| False Sun L6 | m | Range 500m, star at 200m; 12d10 in 50m hits nothing on the ground | Clarify |
| Helios Unbound L6 | C | "No reduction possible" 8d10 per turn in 15m, no ally exemption, +5d10 on own attacks; save vs *permanent* blindness each look | Allow Brace; blind 1 minute |
| The Pillar L7 | M | 8d10 no reduction, moves free, undead destroyed instantly on one failed save | "Instantly destroyed" only if already wounded |
| Blindness of Heaven L8 | C | 1 km mass permanent blindness, no save, once per life; needs "Resolve + Focus DC 9 needing 5": 0.47% on 7 dice, 3.3% on 10 | NPC / plot spell |
| Sol Invictus L9 | m | Halves Luministry costs, stacks with ether | Plot spell |
| **Thanaturgy** | | | |
| Chains from the Grave L1 | C | See MAG-19 | Add save, limit |
| Speak with Dead L1 | m | Cannot lie but may withhold: ends murder mysteries at level 1 | Accept or 3 questions |
| Touch of Decay L1 | M | 4d10 for 1 point; "Variable" cost | 2d10 |
| Animate Remains L2 | M | 1,202 points for the hour; strictly worse than Corpse Tide | No concentration, 1 corpse |
| Death Ward L2 | M | "Dnd", "1 hp", "death saves", "only shallow wounds" and a note that contradicts it; 8 hours for 3 points | Rewrite: "deep wounds stabilised, unconscious" |
| Corpse Tide L3 | M | See MAG-11 | Cap |
| Wither L3 | M | Curse makes all shallow wounds deep until a long rest | 1 minute |
| Soul Fetter L4 | C | See MAG-20 | Save after each wound |
| Finger of Death L5 | m | Permanent zombie, stats not given; "normal limit of animated servants" does not exist | Define limit |
| Necrotic Field L5 | m | Upkeep 5 against 1 minute | See MAG-10 |
| Bone Army L6 | M | 20 servants for 2 affordable rounds; continues if caster is unconscious, against the concentration rule | No concentration, 10 servants |
| Rite of Ereshkigal L6 | M | 30m, no concentration, until sunrise; loses consciousness at gate 7; "half action" vs AP system | Express gates as AP |
| Thanatos L7 | M | Save nearly irrelevant (MAG-17) | Half dice on success |
| The Pale Tide L8 | C | 10d10 per round in 500m, full-stat undead, up to 1 hour | NPC ritual |
| Entropy L9 | m | "Threshold save at DC 10" per long rest: 10% per die | DC 8 |
| **Verdancy** | | | |
| Beast Whistle L1, Sprout Pulse L1 | m | "Variable" with no minimum; "7 wounds (does not soak)" | Minimum 1 |
| Purify Food and Water L1 | m | Upcast text mixes "every 2" and "additional 3" | Split |
| Hallucinogenic Spores L3 | m | DC 6 with no success count | Use threshold |
| Strangling Growth L3 | m | Re-seizes every turn; no concentration cost logic at 3 per turn | Fine after MAG-10 |
| Verdant Titan L4 | M | "5 hp"; upcast "+1 deep wound"; "2 points, 2d10"; half action to command a 1-action creature | Give a normal stat block |
| Plague of Locusts L5 | m | No save, +2 DC on everything plus 5d10 each turn; upkeep 5 | OK after MAG-10 |
| Root Mind L5 | m | "Breaks if you take damage" contradicts the check rule | Mark as exception |
| The Binding Root L6 | C | See MAG-09 | Rewrite |
| World Tree L6 | M | Permanent; -2 cost on Verdancy, no minimum: 2-point spells free; blocks magic below level 7 on 300m, which includes its owner's own land magic | Minimum 1, 1 tree per caster |
| Green Wrath L7 | m | Vines 10d10 "on hit" but spells do not roll to hit; hits allies unless designated | State attack count |
| Germination L8 | m | "Once per dawn... until complete" = 7-28 casts of 15 points | OK as downtime |
| **Thermaturgy** | | | |
| Warm Flicker L1 | m | "Instant or Concentration", 1 point upkeep | OK, state |
| Control Weather L2 | m | 5 km for 4 points; "one step" undefined | Raise to L4 |
| Forge L2 | m | 30 days duration of what? | Duration "ritual" |
| Fireball L3 | m | Weak against single targets compared to Flash Freeze | 8d10 |
| Thermal Shell L3 | m | "3 less cold damage" fits no other rule | "Reduce cold successes by 3" |
| Wind Walk L3 | M | 8 hours at 100 km/h, near immunity, for 6 people, 5 points: 800 km a day | Raise to L5 |
| Chain Lightning L5 | M | 50% stun with no save per target; chains to allies; 12/10/8/6/4 | Threshold save |
| Cone of Cold L5 | m | "No reduction possible" when already Frozen; Frozen is defined only here | Move to conditions |
| Brahmanda L6 | M | "Agility + Acrobatics, half on success": the only half-damage save, no successes given | Use general rule |
| Hailstorm of Iron L6 | m | "No protection against this reaction roll" is unclear | Rewrite |
| Eye of the Storm L7 | m | 2d10 x 3m throw, damage not given | Add |
| Meteor Swarm L8 | C | 4 x 20d10, stackable = 80d10 | Overlap adds +4d10 only |
| Ragnarok L9 | m | Kills caster; plot only | Appendix |
| **Metametrics** | | | |
| Mage Hand L1 | M | Battery for Aether, heal for Blood Clot; overlaps Unseen Hand | No concentration |
| Reconfigure Matter L1 | C | See MAG-19 | Limit volume and duration |
| Structural Pliability L1 | m | Break DC -2, unlimited | Floor DC 3 |
| Biomorphic Adaptation L2 | m | "Proficient weapon, deal successes on 1 die" | "1 weapon die" |
| Weapon Shift L2 | M | 4 successes as a reaction *and* a save: 34% cast at pool 6 | Drop to 2 successes |
| Counterspell L3 | M | See MAG-22 | Contested roll only |
| Restructure L3 | m | 10m cube bridge or wall; collapses when upkeep of 3 stops | Scene duration |
| Unmaking L4 / Disintegrate L5 | m | "Huge size", "0 wounds"; Disintegrate also deletes 3m cubes of anything | Define dead / destroyed |
| Petrify L5 | m | "Cannot be killed while petrified": save an ally by petrifying them | Accept or remove |
| The Tablets of Fate L6 | C | "Violation is not a save, it simply happens": "No creature but us may breathe here", or a 6d10 law triggered by speech or by standing; 3 laws, 1 week | Laws may forbid, never harm or remove body functions |
| Transmute Flesh L6 | M | Permanent natural abilities of any creature of "equal or lower level"; creatures have no levels | Same size class, 1 per creature |
| Prometheus Unchained L7 | C | See MAG-06 | Once per target |
| Sculptor of Worlds L8 | M | Casting takes 7 AP *and* "1 full hour of concentration": 4,800 upkeep points | Ritual, no upkeep |
| The Last Rewrite L9 | m | Unlimited | Plot spell |
| **Vitalics** | | | |
| Stabilise L1 | M | Free, stabilises all wounds; Knit Bone and Sinew (3 points) does one wound | Knit: fast in-combat use, removes condition |
| Tend Fibers L1 | m | Free healing with any point loop | Fix loops |
| Rest Ritual L2 | m | "Natural recovery" rule does not exist | Write rest rules |
| Remove Curse L3 | m | Ritual cooldown rule for this ritual only | OK |
| Vital Transfer L3 | m | Any willing or helpless donor; trade a chicken's life for a deep wound | Donor must be your size |
| Resurrection Pulse L4 | M | Two different casting rolls: components, then "check vs DC 6" with no success count | Remove the second |
| Knit the Whole L5 | m | "Exhausted" defined only here | Condition list |
| Vital Surge L5 | m | Extra half action stacks with Haste | No-stacking rule |
| Fravashi L6 | M | 3 deaths absorbed, stabilise all and +1 shallow each turn; upkeep 6 | 1 death |
| Mass Restoration L6 | M | "Death save", "0 shallow wounds" | Rewrite |
| Lay on Hands L7 | M | "Advantage"; price removed by Temporal Anchor | See MAG-12 |
| The Undying Covenant L8 | C | See MAG-07 | One bond per creature |
| **Aegistry** | | | |
| Protection Circle L1 | M | Named types "cannot willingly enter", 8 hours, 2 points, no save; can attack out of it safely in melee reach | Breaks if anyone inside attacks |
| Thread Ward L1 | M | Uncapped absorb; no stacking rule | Cap at Focus points |
| Lock Knot L1 | m | Same job as Arcane Lock | OK |
| Glyph of Warding L2 | C | See MAG-04 | Cap |
| Consecrate Ground L3 | m | Permanent with upcast; "minimum 1" is correctly stated here | Use as template |
| Runic Barrier L3 | m | 2 dice (1 success) for 5 points and 3 per turn | 4 dice |
| Spell Mantle L3 | M | See MAG-24 | Half cost |
| Warding Nexus L4 | M | Hostile casters inside save every cast "or their spell fails"; damage dice -3 "before the defensive roll" that no longer exists | "Before reactions" |
| Spellbreaker L5 | m | Automatic removal of everything below level 5 | Contested for level 3+ |
| Mirror Veil L6 | M | Reflects 5 spells of any level incl. Thanatos; ignores spell level | Contest above level 6 |
| Wall of Force L6 | m | Strength 6+ to breach with "DC 10, 5 successes": 0.001% on 5 dice, about 0.15% on 10 | DC 8 |
| Adamantine Shell L7 | C | Soak 8: a mean 16d10 hit does nothing; "+3 DC on all saves" reads as a penalty; soak still 4 while attacking | Soak 4, 2 when attacking |
| The Unseen Wall L8 | m | Permanent, 500m, stackable with nothing stated | OK as a stronghold project |
| The Armour of Heaven L9 | m | Plot only | Appendix |
| **Chronophotometry** | | | |
| Read the Past L1 | M | Perfect 24-hour replay of any scene for 2 points: ends investigations | Raise to L3 |
| Foresight (minor) L2 | m | "Advantage", initiative (no initiative rule on the site) | "+2 dice" |
| Precognitive Insight L2 | m | Fine; 4 successes for a reaction is steep | 2 successes |
| Haste L3 | M | See MAG-13 | No stacking |
| Stutter L3 | m | "Repeat the first half action exactly": what if impossible? | Lose the half action |
| Temporal Anchor L4 | C | See MAG-12 | No points |
| Contingency L5 | M | Self-resurrection; upcast allows level 5, including another Contingency | Exclude both |
| Thread Sight L5 | M | Negate one hit per round, Resolve times, +4 Dodge dice | Negation costs 0.5 AP |
| The Norn's Cut L6 | C | Mental or physical? 12d10 "cannot be blocked or dodged" and loses a turn | 6d10 |
| Time Stop L6 | M | See MAG-13 | One delayed spell |
| Age L7 | M | Permanent -2 to three stats *and* wounds; on success still -1 to each | Success: no effect |
| The Wheel Reversed L8 | M | Party refill; "gain a mental wound" | No points |
| The Unmaking of Hours L9 | m | Rewrites the campaign | Plot spell |

# Part 3. Terms to define or replace (grep results)
| Term in spells | Defined in rules? | Replace with |
|---|---|---|
| Blinded, Stunned, Frozen, Deafened, Exhausted | No | A one-page conditions list |
| Restrained, Prone, Paralysed | Used by rules, never defined | Same list |
| Advantage | No (concentration rules use it too) | +2 dice, or DC -1 |
| Death save, 0 wounds, 0 / 1 / 5 hp | No | "All deep slots full (dying)" |
| Long rest, short rest | Used 10 times in `rules.js`, no definition or recovery table | Write them |
| Initiative, surprise | Initiative: none. Surprise: one passing mention | Write them |
| Round, minute | Length not given | 1 round = 6 seconds, 10 per minute |
| Fall damage | Only 2d10 per 5m, inside Anti-gravity Field | Put it in core rules |
| Ritual | Used in 35 places in spells, no rule | Tag spells of 4+ AP |

# Part 4. Suggested order of work
1. Casting box, success numbers and points recovery (MAG-01, 02, 21). Nothing else can be tuned first.
2. Deep wound capacity and mental halving (MAG-08, 17).
3. Threshold formula, conditions list, no-stacking and one upcast cap (MAG-13, 15, 18, 20).
4. Duration types and upkeep (MAG-10, 11).
5. Loop spells: Glyph, Aether, Anchor, Prometheus, Covenant, Binding Root.
6. Dice pass over damage spells, then learning.
7. Consider moving level 9 to an appendix of "legendary workings" for the GM: they are plot events, several end the caster, and the site already hides them.

# Appendix. Every spell in numbers (computed)
Cost = printed minimum (Variable counted as 1). Turns = fewest turns at 1.5 AP. Cast % = all components first try, DC 6, at the entry pool for that level (6/6/7/7/8/8/9/9/10) and at 12 dice.

| Spell | School | L | Cost | AP | Turns | Cast % entry | Cast % at 12 |
|---|---|---|---|---|---|---|---|
| Force Catapult | kinetics | 1 | 2 | 1 | 1 | 79 | 99 |
| Mend | kinetics | 1 | 1 | 5 | 4 | 79 | 99 |
| Shifting Step | kinetics | 1 | 1 | 0.5 | 1 | 89 | 100 |
| Feather Fall | kinetics | 2 | 2 | 0 | 1 | 89 | 100 |
| Unseen Hand | kinetics | 2 | 1 | 2 | 2 | 79 | 99 |
| Vector Redirect | kinetics | 2 | 3 | 0.5 | 1 | 89 | 100 |
| Momentum Siphon | kinetics | 3 | 6 | 1.5 | 1 | 11 | 75 |
| Ritual of Safe Passage | kinetics | 3 | 5 | 10 | 7 | 19 | 84 |
| Shockwave | kinetics | 3 | 5 | 1.5 | 1 | 25 | 86 |
| Gravitic Collapse | kinetics | 4 | 7 | 2.5 | 2 | 3 | 60 |
| Orbit | kinetics | 5 | 8 | 2 | 2 | 5 | 49 |
| Pressure Wave | kinetics | 5 | 9 | 2 | 2 | 5 | 49 |
| Anti-gravity Field | kinetics | 6 | 11 | 3 | 3 | 0.18 | 19 |
| Stillness of the World | kinetics | 6 | 11 | 3 | 3 | 0.02 | 9 |
| The Pull of Ruin | kinetics | 7 | 14 | 4 | 3 | 0.02 | 3 |
| Mjolnir's Descent | kinetics | 8 | 16 | 5 | 4 | 0.00 | 0.10 |
| Separation | kinetics | 9 | 20 | 6 | 4 | 0.00 | 0.00 |
| Blind | luministry | 1 | 1 | 0.5 | 1 | 89 | 100 |
| Cantrip Light | luministry | 1 | 0 | 0 | 1 | 98 | 100 |
| Mirror Message | luministry | 1 | 1 | 5 | 4 | 79 | 99 |
| Refraction | luministry | 1 | 2 | 1 | 1 | 79 | 99 |
| Concentrated UV | luministry | 2 | 4 | 2.5 | 2 | 20 | 91 |
| Scrying Eye | luministry | 2 | 3 | 7 | 5 | 23 | 91 |
| Particle Beam | luministry | 3 | 6 | 3 | 3 | 1 | 52 |
| Permanent Illusion | luministry | 3 | 6 | 12 | 8 | 6 | 69 |
| Phantom Image | luministry | 3 | 5 | 2.5 | 2 | 19 | 84 |
| Searing Arc | luministry | 3 | 6 | 1.5 | 1 | 11 | 75 |
| Eclipse | luministry | 4 | 7 | 3 | 3 | 0.71 | 46 |
| Revelation | luministry | 5 | 8 | 1 | 1 | 14 | 61 |
| Veil of Non-Being | luministry | 5 | 8 | 2 | 2 | 5 | 49 |
| False Sun | luministry | 6 | 10 | 3 | 3 | 0.07 | 15 |
| Helios Unbound | luministry | 6 | 10 | 3 | 3 | 0.02 | 9 |
| The Pillar | luministry | 7 | 13 | 3 | 3 | 0.00 | 1 |
| Blindness of Heaven | luministry | 8 | 15 | 4 | 3 | 0.00 | 0.10 |
| Sol Invictus | luministry | 9 | 20 | 8 | 6 | 0.00 | 0.00 |
| Chains from the Grave | thanaturgy | 1 | 2 | 2 | 2 | 31 | 92 |
| Speak with Dead | thanaturgy | 1 | 2 | 8 | 6 | 43 | 96 |
| Touch of Decay | thanaturgy | 1 | 1 | 1 | 1 | 79 | 99 |
| Animate Remains | thanaturgy | 2 | 4 | 2 | 2 | 12 | 86 |
| Death Ward | thanaturgy | 2 | 3 | 9 | 6 | 15 | 89 |
| Decay | thanaturgy | 2 | 2 | 5 | 4 | 58 | 98 |
| Corpse Tide | thanaturgy | 3 | 6 | 2 | 2 | 11 | 75 |
| Ritual of Passage | thanaturgy | 3 | 4 | 13 | 9 | 19 | 84 |
| Wither | thanaturgy | 3 | 6 | 1.5 | 1 | 11 | 75 |
| Soul Fetter | thanaturgy | 4 | 7 | 2.5 | 2 | 0.32 | 40 |
| Finger of Death | thanaturgy | 5 | 9 | 3 | 2 | 5 | 49 |
| Necrotic Field | thanaturgy | 5 | 9 | 2.5 | 2 | 3 | 46 |
| Bone Army | thanaturgy | 6 | 12 | 4 | 3 | 0.00 | 5 |
| Rite of Ereshkigal | thanaturgy | 6 | 11 | 4 | 3 | 0.00 | 5 |
| Thanatos | thanaturgy | 7 | 13 | 3 | 3 | 0.00 | 1 |
| The Pale Tide | thanaturgy | 8 | 15 | 5 | 4 | 0.00 | 0.10 |
| Entropy | thanaturgy | 9 | 20 | 8 | 6 | 0.00 | 0.00 |
| Animal Messenger | verdancy | 1 | 2 | 5 | 4 | 79 | 99 |
| Beast Whistle | verdancy | 1 | 1 | 1 | 1 | 97 | 100 |
| Purify Food and Water | verdancy | 1 | 1 | 5 | 4 | 79 | 99 |
| Sprout Pulse | verdancy | 1 | 1 | 2 | 2 | 79 | 99 |
| Commune with Nature | verdancy | 2 | 3 | 11 | 8 | 38 | 96 |
| Ensnaring Thicket | verdancy | 2 | 4 | 1.5 | 1 | 23 | 91 |
| Hallucinogenic Spores | verdancy | 3 | 4 | 9 | 6 | 39 | 91 |
| Strangling Growth | verdancy | 3 | 5 | 2.5 | 2 | 19 | 84 |
| Verdant Titan | verdancy | 4 | 7 | 3 | 3 | 0.32 | 40 |
| Plague of Locusts | verdancy | 5 | 8 | 2 | 2 | 5 | 49 |
| Root Mind | verdancy | 5 | 8 | 3 | 3 | 0.76 | 30 |
| The Binding Root | verdancy | 6 | 11 | 3 | 3 | 0.02 | 9 |
| World Tree | verdancy | 6 | 11 | 4 | 3 | 0.00 | 5 |
| Green Wrath | verdancy | 7 | 13 | 3 | 3 | 0.00 | 1 |
| Germination | verdancy | 8 | 15 | 5 | 4 | 0.00 | 0.27 |
| Samsara | verdancy | 9 | 20 | 8 | 6 | 0.00 | 0.00 |
| Guiding Wind | thermaturgy | 1 | 1 | 1 | 1 | 97 | 100 |
| Warm Flicker | thermaturgy | 1 | 1 | 1 | 1 | 79 | 99 |
| Warmth | thermaturgy | 1 | 1 | 4 | 3 | 97 | 100 |
| Control Weather | thermaturgy | 2 | 4 | 13 | 9 | 8 | 84 |
| Flash Freeze | thermaturgy | 2 | 4 | 1.5 | 1 | 23 | 91 |
| Forge | thermaturgy | 2 | 3 | 11 | 8 | 28 | 94 |
| Fireball | thermaturgy | 3 | 6 | 2 | 2 | 9 | 73 |
| Thermal Shell | thermaturgy | 3 | 5 | 2 | 2 | 25 | 86 |
| Wind Walk | thermaturgy | 3 | 5 | 13 | 9 | 3 | 60 |
| Magma Fissure | thermaturgy | 4 | 7 | 3 | 3 | 0.32 | 40 |
| Chain Lightning | thermaturgy | 5 | 9 | 2.5 | 2 | 2 | 40 |
| Cone of Cold | thermaturgy | 5 | 9 | 2 | 2 | 5 | 49 |
| Brahmanda | thermaturgy | 6 | 11 | 3 | 3 | 0.02 | 9 |
| Hailstorm of Iron | thermaturgy | 6 | 10 | 3 | 3 | 0.18 | 19 |
| Eye of the Storm | thermaturgy | 7 | 12 | 3 | 3 | 0.04 | 5 |
| Meteor Swarm | thermaturgy | 8 | 16 | 3 | 3 | 0.00 | 0.10 |
| Ragnarok | thermaturgy | 9 | 20 | 9 | 6 | 0.00 | 0.00 |
| Detect Magic | metametrics | 1 | 1 | 5 | 4 | 79 | 99 |
| Mage Hand | metametrics | 1 | 0 | 0.5 | 1 | 98 | 100 |
| Reconfigure Matter | metametrics | 1 | 2 | 1 | 1 | 79 | 99 |
| Structural Pliability | metametrics | 1 | 2 | 1 | 1 | 79 | 99 |
| Arcane Lock | metametrics | 2 | 3 | 11 | 8 | 15 | 89 |
| Biomorphic Adaptation | metametrics | 2 | 4 | 2 | 2 | 23 | 91 |
| Weapon Shift | metametrics | 2 | 3 | 0.5 | 1 | 34 | 93 |
| Counterspell | metametrics | 3 | 5 | 1 | 1 | 23 | 81 |
| Identify | metametrics | 3 | 2 | 8 | 6 | 25 | 86 |
| Restructure | metametrics | 3 | 5 | 4 | 3 | 5 | 65 |
| Unmaking | metametrics | 4 | 7 | 3 | 3 | 0.32 | 40 |
| Disintegrate | metametrics | 5 | 9 | 2 | 2 | 5 | 49 |
| Petrify | metametrics | 5 | 9 | 2 | 2 | 2 | 38 |
| The Tablets of Fate | metametrics | 6 | 12 | 5 | 4 | 0.00 | 3 |
| Transmute Flesh | metametrics | 6 | 11 | 3 | 3 | 0.02 | 9 |
| Prometheus Unchained | metametrics | 7 | 13 | 3 | 3 | 0.02 | 3 |
| Sculptor of Worlds | metametrics | 8 | 15 | 7 | 5 | 0.00 | 0.01 |
| The Last Rewrite | metametrics | 9 | 20 | 9 | 6 | 0.00 | 0.00 |
| Cure Affliction | vitalics | 1 | 2 | 9 | 6 | 38 | 96 |
| Pulse Sync | vitalics | 1 | 1 | 1 | 1 | 79 | 99 |
| Stabilise | vitalics | 1 | 0 | 4 | 3 | 88 | 100 |
| Tend Fibers | vitalics | 1 | 2 | 1 | 1 | 58 | 98 |
| Knit Bone and Sinew | vitalics | 2 | 3 | 1.5 | 1 | 58 | 98 |
| Rest Ritual | vitalics | 2 | 3 | 12 | 8 | 15 | 89 |
| Mend the Deep | vitalics | 3 | 6 | 2.5 | 2 | 9 | 73 |
| Remove Curse | vitalics | 3 | 5 | 14 | 10 | 3 | 60 |
| Vital Transfer | vitalics | 3 | 5 | 2.5 | 2 | 13 | 80 |
| Resurrection Pulse | vitalics | 4 | 8 | 3 | 3 | 0.09 | 30 |
| Knit the Whole | vitalics | 5 | 8 | 2.5 | 2 | 3 | 46 |
| Vital Surge | vitalics | 5 | 8 | 2 | 2 | 5 | 49 |
| Fravashi | vitalics | 6 | 10 | 3 | 3 | 0.18 | 19 |
| Mass Restoration | vitalics | 6 | 10 | 3 | 3 | 0.04 | 12 |
| Lay on Hands | vitalics | 7 | 12 | 2 | 2 | 0.18 | 8 |
| The Undying Covenant | vitalics | 8 | 14 | 3 | 3 | 0.00 | 0.10 |
| Fountain of Siloam | vitalics | 9 | 20 | 8 | 6 | 0.00 | 0.00 |
| Alarm | aegistry | 1 | 1 | 6 | 4 | 79 | 99 |
| Lock Knot | aegistry | 1 | 2 | 1 | 1 | 66 | 98 |
| Protection Circle | aegistry | 1 | 2 | 11 | 8 | 28 | 94 |
| Thread Ward | aegistry | 1 | 2 | 0.5 | 1 | 89 | 100 |
| Glyph of Warding | aegistry | 2 | 4 | 13 | 9 | 1 | 69 |
| Sanctum of Woven Strings | aegistry | 2 | 5 | 2 | 2 | 4 | 75 |
| Consecrate Ground | aegistry | 3 | 5 | 17 | 12 | 3 | 60 |
| Runic Barrier | aegistry | 3 | 5 | 2.5 | 2 | 9 | 73 |
| Spell Mantle | aegistry | 3 | 5 | 2 | 2 | 11 | 75 |
| Warding Nexus | aegistry | 4 | 7 | 3 | 3 | 0.32 | 40 |
| Bulwark of Asha | aegistry | 5 | 8 | 2 | 2 | 5 | 49 |
| Spellbreaker | aegistry | 5 | 9 | 2 | 2 | 2 | 38 |
| Mirror Veil | aegistry | 6 | 10 | 3 | 3 | 0.18 | 19 |
| Wall of Force | aegistry | 6 | 10 | 3 | 3 | 0.02 | 9 |
| Adamantine Shell | aegistry | 7 | 13 | 3 | 3 | 0.02 | 3 |
| The Unseen Wall | aegistry | 8 | 15 | 6 | 4 | 0.00 | 0.10 |
| The Armour of Heaven | aegistry | 9 | 20 | 9 | 6 | 0.00 | 0.00 |
| Echo Trace | chronophotometry | 1 | 1 | 0.5 | 1 | 34 | 93 |
| Glimpse Thread | chronophotometry | 1 | 2 | 0.5 | 1 | 66 | 98 |
| Read the Past | chronophotometry | 1 | 2 | 8 | 6 | 38 | 96 |
| Foresight (minor) | chronophotometry | 2 | 4 | 9 | 6 | 12 | 86 |
| Precognitive Insight | chronophotometry | 2 | 3 | 0.5 | 1 | 34 | 93 |
| Haste | chronophotometry | 3 | 5 | 1.5 | 1 | 11 | 75 |
| Sending | chronophotometry | 3 | 3 | 8 | 6 | 39 | 91 |
| Stutter | chronophotometry | 3 | 5 | 1.5 | 1 | 11 | 75 |
| Temporal Anchor | chronophotometry | 4 | 8 | 3 | 3 | 0.09 | 30 |
| Contingency | chronophotometry | 5 | 9 | 2.5 | 2 | 3 | 46 |
| Thread Sight | chronophotometry | 5 | 8 | 2 | 2 | 5 | 49 |
| The Norn's Cut | chronophotometry | 6 | 11 | 3 | 2 | 0.01 | 8 |
| Time Stop | chronophotometry | 6 | 12 | 2 | 2 | 0.01 | 8 |
| Age | chronophotometry | 7 | 13 | 2 | 2 | 0.04 | 4 |
| The Wheel Reversed | chronophotometry | 8 | 16 | 6 | 4 | 0.00 | 0.00 |
| The Unmaking of Hours | chronophotometry | 9 | 20 | 9 | 6 | 0.00 | 0.00 |
