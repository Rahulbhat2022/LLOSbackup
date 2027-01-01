---
title: The Source - Rules Audit
status: companion to working draft 1
---

# Rules Audit

What is missing, what contradicts itself, and what breaks in play. Codes starting with **C** and **M** match the notes in *Rulebook.md*.

**How it was done.** Four separate reviews covered combat, magic, crafting and exploits, and missing rules. The Rogue stood in for martial characters and the Source Weaver for casters. Their full reports are in the *Audit details* folder.

**Ether removed.** Ether cores are campaign-specific and no longer part of this system, so L1, L17 and C24 are retired. The other codes keep their numbers. The reports in *Audit details* were written before this and still mention ether.

**What to trust.** Percentages are calculated, but they rest on assumptions, because the rules never state the basic roll. The main ones are DC 6, attribute + skill as the pool, and 8 dice for a good specialist. Suggested fixes are proposals and have not been playtested.

---

# 0. Update after your edits of 28 December

Your changes to chapters 1–5 settled these entries. They are kept below for reference.

| Settled | Your ruling |
|---|---|
| **M1, M2** | Core roll, DC limits of 2 and 10, exploding tens, diminishing ones |
| **C2, M8** | First movement is free, and more costs a half action. Base movement is 10 meters |
| **C4** | A shield against spells rolls Fortitude + Art of Shield |
| **C6** | Art of Brace exists. Uses per turn equal its points |
| **C7** | One Feint, with a new rule |
| **C8, C16** | Skills are free of attributes. Dodge is only an art |
| **C15** | Block is a reaction. Any weapon stops melee attacks, and only shields stop ranged attacks |
| **C17** | One Dodge covers one attack |
| **C20** | Dodge and Block are declared before the to-hit roll |
| **M6, M7** | 2d10 + Agility or Wits for initiative. An enemy wins ties. Surprise gives each hidden character one readied attack or spell, and unaware enemies cannot react (M30). You cannot owe more than your next turn's AP |
| **M10, M11** | Damage and defense at DC 6. Cover levels 1 to 3 and full |

**Partly settled:** M5 (costs are set, but not PP per session), M9 (settled: one helper, extra dice), M28 (four conditions defined), M31 (Hide needs cover level 1 and makes enemies Distracted, the blind attack DC is open).

**Riposte** was removed from the reactions, so L4 and other entries that mention it are out of date.

**The percentages in this file use the old dice.** They were calculated before exploding tens and diminishing ones, and need recalculating before you rely on them.

---

# 1. Decide these first

Almost everything else depends on these ten answers. You probably already know most of them from the table.

| # | Question | Suggestion |
|---|---|---|
| 1 | How many wounds do you have? (C1) | **Shallow = Fortitude, deep = half Fortitude rounded down, mental = Resolve.** Your own monster stat blocks follow this pattern. |
| 2 | What do starting characters look like? (M4) | Copy the numbers from your players' sheets. No source has them. |
| 3 | What do you roll to cast, and at what DC? (M19) | Spellcasting attribute + Art of Spellcasting Focus, DC 6. |
| 4 | How do you treat a deep wound without magic? (M14) | 1 AP, Intellect + Medicine, DC 6, 2 successes. |
| 5 | How do wounds and spell points come back? (M15, M18) | See section 5. |
| 6 | Does one Dodge cover one attack, or everything that attacker does this turn? (C17) | One attacker. Otherwise groups drain all your actions. |
| 7 | What happens if you owe more AP than your next turn has? (M7) | You can never owe more than one turn's worth. |
| 8 | Does "+1 damage" mean a die or a success? (M22) | A die. |
| 9 | Is movement free or a half action? (C2) | A half action. |
| 10 | Do rock, paper and scissor stay? (C9) | Yes. Three combat actions already need them. |

---

# 2. Loopholes

These are legal as written.

## Critical

### L2. The exploding notebook
**How:** Glyph of Warding (level 2) can be written on a page, lasts a year, and has no limit. Give many pages the same trigger word.
**Result:** Ten Particle Beams at once: 140d10, about 70 successes, for no actions.
**Fix:** Active glyphs are limited to your Art of Spellcasting Focus. A glyph fades if its surface is moved.

### L3. Help removes failure
**How:** Help adds the helper's skill to *each die*. It has no cost and no limit on helpers.
**Result:** One helper with skill 4 turns a 50% die into a 90% die. Two make DC 9 automatic.
**Fix:** Help costs 1 AP and allows one helper. The ally gains extra dice equal to half the helper's skill, rounded up.

### L4. Reactions on credit
**How:** Reactions are paid from your next turn, and nothing covers owing too much.
**Result:** If the extra debt vanishes, dodges and full Riposte attacks are free after the first 1.5 AP. If it carries over, a group can stun you forever. In the last round of a fight, reactions are free either way.
**Fix:** You cannot owe more than your next turn's AP. After that, only free reactions work.

### L5. Paralyse, then execute
**How:** Paralytic Serum has no roll to resist. Paralyzed targets take every success as a deep wound.
**Result:** An average longsword hit goes from 1 deep + 1 shallow to 3 deep. That kills most things in one or two hits.
**Fix:** Every poison allows a resistance roll (M26). Being wounded gives a paralyzed creature a new roll at once.

### L6. Untouchable
**How:** Upcast Shifting Step and use fast movement. Together they push the Dodge DC down to 1.
**Result:** An attacker with 8 dice hits a 7-dice dodger 0.4% of the time.
**Fix:** No DC goes below 3 or above 10. The same spell never stacks.

### L7. Bottomless upcasting
**How:** Nothing limits how many points go into one spell.
**Result:** There is no maximum damage.
**Fix:** Cap points per spell at twice the highest spell level you can cast, + 2.

### L8. Loaded spells
**How:** Finished components can be held with a free check, for any number of spells.
**Result:** At level 9, a caster can finish three Fireballs in one normal turn.
**Fix:** Only one partly cast spell at a time.

### L9. Dirt to gold
**How:** Reconfigure Matter (level 1) permanently rewrites a 5 m cube of mundane matter. The result has no limit.
**Result:** 125 cubic metres of gold, or no castle wall, for 2 points.
**Fix:** The result must be a common material, and it reverts after 10 minutes.

### L10. Permanent power for sale
**How:** Prometheus Unchained gives +2 to an attribute and its cap. The caster pays 1 point from any attribute, as often as they like.
**Fix:** Once per creature, ever. The cost comes from the spellcasting attribute.

### L11. Two people who cannot die
**How:** The Undying Covenant stops the bonded creature dying while the caster lives. Two casters can bond each other.
**Fix:** A creature can be part of only one Covenant, in either role.

## Major

| Code | Loophole | Fix |
|---|---|---|
| L12 | **Slight attack spam.** Half the dice for half the AP, but full weapon dice every time. Three Slights deal 3.75 wounds against 3.47 for a normal + Slight, and flat bonuses widen the gap. | Halve weapon dice too, and allow one on your own turn. |
| L13 | **DC 11 doorway.** Shield 2 + longsword 2 + cover 1 makes you impossible to hit. | DC limit of 10, and only one block value counts. |
| L14 | **The Binding Root.** No save, no reactions allowed, 10d10 every round for a half action. | Add a save and concentration. Lower the damage. |
| L15 | **Chains from the Grave** (level 1) restrains with no save. At a threshold of 5, a target with 4 dice can never escape. | Add a save on casting and a 1 minute limit. |
| L16 | **Temporal Anchor** restores spell points, turning 40 into 72. It also refunds the price of Lay on Hands. | It restores position and wounds only. |
| L18 | **Corpse Tide.** Four attackers put the target at DC 9 and keep it Distracted for Sneak Attack. | Cap flanking at +2 DC. |
| L19 | **Mobile Protection Circle.** Draw it on a wagon and shoot from inside. | It must be fixed to the ground and ends if anyone inside attacks. |
| L20 | **Defensive Stance** gives unlimited free opportunity attacks, and can be entered with 0 AP. | One per enemy per round. Needs at least 1 AP. |

---

# 3. Imbalances

## Combat

### I1. Great weapons are a trap
A third die does not make up for +2 DC. With no armor involved, the longsword wins at every dice pool from 1 to 20.

| Dice pool | Longsword | Great weapon (3 dice, +2 DC) | With 4 dice, as in your drafts |
|---|---|---|---|
| 5 | 2.22 | 2.00 | 2.41 |
| 8 | 3.00 | 2.61 | 3.08 |
| 12 | 4.00 | 3.28 | 3.78 |

*Average wound successes per attack against someone who does not react.*

**Fix:** Go back to 4 dice, or make the penalty +1 DC.

### I2. The longsword is best at almost everything
It ties for the highest dice without a DC penalty, has the best block, works with Strength or Agility, and has no drawback. The great hammer and greataxe are identical to each other and worse than the greatsword.

### I3. The special attacks are not worth it
For the same 1.5 AP at 5 dice, normal + Slight deals 3.47. Precision and Heavy deal 2.22 each. A Feint adds at most 0.48, while simply attacking again adds 2.22.
**Fix:** Precision cannot be dodged. Heavy gives +2 weapon dice to every weapon. Feint costs 0.5 AP.

### I4. Being outnumbered is close to death
Four weak enemies (3 dice each) fill every deep wound slot of a Fortitude 3 character in one round almost every time, if the character does not react. This may be what you want, but the GM needs a warning.

### I5. Free Brace beats paid Block
Against a 5-dice longsword, Brace with 3 dice prevents 1.21 successes for free. Blocking with a value of 2 prevents 0.64 for half an action. The text says the opposite.

### I6. Armor is nearly immunity early on
Soak 3, a shield and Brace reduce an equal opponent's hit to about 0.01. It evens out at high level, because dice pools grow and armor does not.
**Fix:** A hit that reaches the armor always causes at least 1 shallow wound.

### I7. One untreated deep wound is usually fatal
A Fortitude 3 character with one deep wound dies in a median of 3 to 9 rounds, depending on wound slots. Keeping a stabilised wound closed succeeds 32% of the time with one deep wound and 3% with two (5 dice).
**Fix:** Raise either the DC or the successes needed with each wound, not both.

## Magic

### I8. High-level magic cannot be cast
Average chance to complete every component at the first try:

| Spell level | 6 dice | 8 dice | 10 dice | 12 dice |
|---|---|---|---|---|
| 1 | 74% | 89% | 96% | 98% |
| 2 | 32% | 58% | 79% | 91% |
| 3 | 6% | 26% | 54% | 76% |
| 4 | 0.1% | 3% | 16% | 41% |
| 5 | 0.2% | 5% | 21% | 47% |
| 6 | 0% | 0.1% | 2% | 11% |
| 7 | 0% | 0% | 0.3% | 3% |
| 8 | 0% | 0% | 0% | 0.1% |

**Fix:** Lower the successes needed to about 1 / 2 / 2 / 3 / 3 / 4 / 4 / 5 for levels 1 to 8.

### I9. Learning spells stops working at level 3 (C13)

| Spell level | DC | Successes needed | Chance with 10 dice |
|---|---|---|---|
| 1 | 7 | 1 | 99% |
| 2 | 8 | 4 | 35% |
| 3 | 9 | 9 | 0.0004% |
| 4 | 10 | 16 | 0% |
| 5+ | 11+ | 25+ | A d10 cannot roll it |

**Fix:** DC 6, +1 for every two spell levels, to a maximum of 9. Successes add up over several one-hour attempts.

### I10. When a big spell does land, it ends the fight
14d10 (Particle Beam, level 3) fills both deep slots of an unreacting Fortitude 4 target 97% of the time. Two level 5 spells deal the same damage for 9 points instead of 6.
**Fix:** Particle Beam 9d10. As a guide, use 1 die per spell point for areas and 1.5 for single targets.

### I11. Mental damage is not halved (C19)
The wound rules make every success a full mental wound. Eclipse averages 2 per turn to everyone in 20 m, so Resolve 4 is brain-dead in about 2 turns.
**Fix:** Halve mental damage too.

### I12. Saves ignore spell level
The target needs successes equal to the caster's focus points, whatever the spell. With 5 dice, a target resists 50% of the time against focus 3, 19% against 4, and 3% against 5. A level 1 Blind is as hard to resist as a level 7 spell.
**Fix:** Successes needed = 1 + half the spell level, rounded up. Add 1 at focus 3 and another at focus 5.

### I13. Upkeep makes long spells impossible (C14)
Scrying Eye lists 1 hour, which would cost about 1,200 points. Bone Army would cost about 3,600 against 22 owned. Every concentration spell lasts only 1 to 3 rounds when you first get it.
**Fix:** Charge upkeep only in combat.

### I14. Casters run out fast
A level 5 caster has 10 spell points: one Fireball a day. All 10 points in Touch of Decay average 20 successes, which a 6-dice longsword matches in about 8 free attacks. Casters are weak over long days and dominant in one short fight.

## Crafting

### I15. The best recipes cannot be made

| Recipe | DC and successes | 8 dice | 10 dice |
|---|---|---|---|
| Tier 1 | DC 6, 3 | 86% | 95% |
| Tier 2 poison | DC 7, 3 | 69% | 83% |
| Tier 2 oil | DC 7, 4 | 41% | 62% |
| Tier 3 | DC 8, 5 | 6% | 15% |
| Death's Whisper | DC 10, 7 | 0% | 0.001% |
| Mind Shatter | DC 10, 10 | 0% | 1 in 10 billion |

**Fix:** Tier 3 at DC 7 with 5 successes. Tier 4 at DC 8, with successes adding up over several days.

### I16. Cheap poison outperforms weapons
Viper's Kiss costs 23 gp and deals 6 successes over 3 turns with no resistance roll. That is 3 deep wounds.

### I17. Bonuses pile up
Sanctified Steel (+2) and Superior Demon Oil (+3) stack. The average longsword attack rises from 3.0 to 5.5 if the bonus means dice, or 8.0 if it means successes.
**Fix:** Use only the higher bonus, and allow one coating per weapon.

---

# 4. Contradictions

| Code | Topic | The conflict | Suggested ruling |
|---|---|---|---|
| **C1** | Wound capacity | Shallow = Fortitude, or total = Fortitude | Shallow = Fortitude, deep = half |
| **C2** | Movement | Listed as free, but costs a half action | Half action |
| **C3** | Deep Stab Wound | −1 DC is a bonus | +1 DC |
| **C4** | Block against spells | Adds dice, or adds successes | Dice |
| **C5** | Short range rule | Two draft rules merged into one | Shooting into melee: +2 DC. A short weapon blocking a long one: block value 1 lower |
| **C6** | Art of Brace | Limits Brace, but is not on the arts list | Add it. Uses per encounter = 1 + Art of Brace |
| **C7** | Feint | Printed twice, once with the concentration text | Delete the first |
| **C8** | Toughness, Stamina, Focus | Listed under Composure, but rolled with Fortitude and Resolve | Move Toughness and Stamina to Fortitude, and Focus to Resolve |
| **C9** | Weapon attributes | Used on the website, explained only in the drafts | Restore them |
| **C10** | Weapon values | Great weapons 4 → 3 dice. Greatsword block 0 → 1. Glaive block 1 → 0. Dagger and rapier gained −1 DC. Parrying dagger merged with the cloak. Rondel dagger missing | Website, except the great weapons (I1) |
| **C11** | Armor values | Chain, scale and breastplate differ in soak. All three heavy armors differ in Loud | Website |
| **C12** | Bows | Strength and Composure, or Composure only | Composure, with a Strength requirement |
| **C13** | Learning spells | The formula goes past what a d10 can roll | See I9 |
| **C14** | Upkeep | General cost against each spell's own duration | Upkeep in combat only |
| **C15** | Weapon block | Automatic, or a reaction; shield only, or any weapon | A 0.5 AP reaction. Only shields stop arrows |
| **C16** | Dodge | Both a skill and an art | Keep the art |
| **C17** | Dodge scope | Per attacker (website) or per attack (drafts) | Per attacker |
| **C18** | Level 9 spells | In the data, hidden on the site | A GM appendix. Several end the caster or rewrite history |
| **C19** | Mental damage | The combat guide halves everything, but the wound rules have no shallow mental wounds | Halve it |
| **C20** | Block timing | Declared after the roll, but changes the roll's DC | Declare defences before the to-hit roll |
| **C21** | Bleeding | A countdown of Fortitude turns, and a second timer on table results 1–3 | The table timer replaces the general one |
| **C22** | How many concentration spells | Unlimited, yet Prometheus Unchained grants "two at once" as a reward | Unlimited. Change the reward |
| **C23** | Spell attack rolls | Damage spells auto-hit, but Force Catapult, Warding Nexus and Green Wrath mention attacks | Auto-hit. Edit the three spells |
| **C25** | Wrong material | "May deal no meaningful damage", but the table lists only bonuses | Bonuses only, apart from incorporeal creatures |

---

# 5. Missing rules

## Must have: the game cannot be run from the book without these

| Code | Missing rule | Suggested default |
|---|---|---|
| **M1** | The core roll, and how the GM picks a difficulty | As in chapter 1. DC 6 normal, 7 hard, 8 severe, 9–10 extreme. Successes: 1 simple, 2 standard, 3 demanding, 4 expert, 5+ exceptional |
| **M4** | Starting attributes, skills and arts, and their maximums | Needs your player sheets. Placeholder: attributes start at 2, +8 points, maximum 5 at creation |
| **M6** | Initiative, rounds and turn order | Roll Wits + Agility. Most successes goes first. A round is about 6 seconds |
| **M8** | Movement speed and units | Metres throughout. 6 + Agility per movement. One square = 2 m |
| **M10** | DC of damage and defence rolls | DC 6. To-hit modifiers do not carry over |
| **M13** | Shallow overflow, falling unconscious and dying | With a full shallow track, each further shallow wound becomes a deep wound. When the last deep slot fills you are unconscious, and die in Fortitude rounds unless stabilised |
| **M14** | Treating a wound without magic | 1 AP, Intellect + Medicine, DC 6, 2 successes. 3 successes for table results 1–3 |
| **M15** | Short rest, long rest and natural healing | Short, 1 hour: 1 shallow wound. Long, 8 hours: half your Fortitude in shallow wounds and 1 mental wound. A stabilised deep wound closes on Fortitude + Toughness, DC 6, 3 successes |
| **M16** | Damage type of each weapon | Rapier, spear, bows, crossbows, darts: piercing. Swords, axes, glaive: slashing. Hammer, sling: bludgeoning. Dagger, halberd: choose piercing or slashing |
| **M18** | Spellcasting level, and regaining spell points | Long rest restores all, short rest restores half your spellcasting level |
| **M19** | The casting roll, failure and retries | See question 3. Pay points with the first component. A failure costs the AP, and you may retry while your components hold |
| **M20** | Threshold DC, and which "focus" counts | DC 6, using the Art of Spellcasting Focus |
| **M23** | Building and running creatures | Your *nyalthara's domain* stat block is a good template. Add to-hit pools and four tiers: minion, standard, elite, boss |
| **M28** | What each condition does | A full proposed list is in *Audit details/Missing rules.md* |
| **M29** | Raw casting | The Source Weaver depends on it, and it exists only in the drafts. Add it with the class chapters |

## Important: these come up in most sessions

| Code | Missing rule | Suggested default |
|---|---|---|
| **M2** | DC limits and critical results | DC 3 to 10. Critical hit: 5 or more to-hit successes, +1 weapon die |
| **M3** | Opposed rolls and ties | Both roll at DC 6, most successes wins, a tie changes nothing |
| **M5** | Gaining levels, proficiency points and feats | Level up after major story steps. Feats are promised at five levels, but none are written |
| **M7** | Limit on owed AP | See L4 |
| **M9** | Cost and limits of Help | See L3 |
| **M11** | Cover levels | Partial +1, half +2, nearly full +3, full: cannot be targeted |
| **M12** | Exerting yourself, and exhaustion | Gain 0.5 AP, then Fortitude + Toughness, DC 6, 2 successes, or gain 1 exhaustion |
| **M17** | Armor in play | +1 DC to physical rolls for each missing point of training. Soaks spells only if they deal slashing, bludgeoning or piercing |
| **M21** | AP cost of opposing magic | 0.5 AP |
| **M22** | Meaning of "+N damage" and "−2 to rolls" | Always dice |
| **M24** | The crafting roll, failure and yield | Intellect + Art of Tools. Success makes one dose, failure ruins half the components |
| **M25** | Missing oils and component prices | Vampire Oil, a Purification table, and tier 1 for Demons and Aberrants. Nine of ten oil components have no price |
| **M26** | Applying and resisting poison | Needs a hit that wounds. Fortitude + Toughness, DC 6, successes equal to the tier |
| **M27** | Prices, wages and starting gear | No default. This needs your sense of the setting |
| **M30** | Surprise | Each ambusher gets one free 1 AP action. Surprised creatures cannot react |
| **M31** | Hide, Disengage and Distracted | Hide: 1 AP, Agility + Stealth against Wits + Perception. The Rogue is built on these |
| **M32** | Melee reach in metres | Short 1.5 m, long 3 m |
| **M33** | Grappling, shoving, disarming and unarmed attacks | Opposed Strength + Grappling. Grappling is a skill with no rule |
| **M34** | Two-weapon fighting and rounding | Always round down. One off-hand Slight attack per turn |
| **M35** | Healing mental wounds in a fight | An ally spends 1 AP: Presence + Insight, DC 6, 3 successes |
| **M36** | Rituals and components longer than a turn | Progress carries over while you spend all your AP on it |
| **M37** | Effects on "fewer than 3 successes on their reaction roll" | No reaction counts as 0 successes |
| **M38** | One wound roll per hit or per deep wound, and hit location | One roll per hit. The GM names the location |
| **M39** | Resistance, immunity and incorporeal creatures | Resistance halves successes after Brace |
| **M40** | Undead | At least nine spells affect "undead", but it is not a creature type |
| **M41** | Readied and delayed actions | Spend the AP now and name a trigger |
| **M42** | Leftover D&D terms | Replace "advantage", "death saves", "hp" and "Intelligence vs DC 13" |
| **M43** | Encounter building | Outnumbering is stronger here than in most games, so say so |

## Nice to have

| Code | Missing rule |
|---|---|
| **M44** | Falling (one spell gives 2d10 per 5 m), drowning, fire, cold and traps |
| **M45** | Climbing, jumping, swimming, sprinting and difficult terrain |
| **M46** | Light, darkness and darkvision |
| **M47** | Travel, camping and foraging |
| **M48** | Harvesting monster parts for oils |
| **M49** | Statistics for animated and summoned creatures |
| **M50** | Durability of doors, walls and objects |
| **M51** | Creature sizes |
| **M52** | Downtime activities |
| **M53** | Social scenes, contacts and languages |
| **M54** | Carrying capacity |
| **M55** | Addiction, disease and curse stages |

---

# 6. Five fixes that solve the most

1. **DCs stay between 3 and 10.** (L3, L6, L13)
2. **The same effect never stacks. Use the strongest.** (L6, I17)
3. **You cannot owe more AP than your next turn has.** (L4, I4)
4. **Every control effect and poison allows one roll to resist.** (L5, L14, L15, I16)
5. **Limit the points in one spell, and never regain more than you spend.** (L7, L16)

# 7. What already works

- Dodge, Brace and armor act at different moments, which makes defending a real choice.
- Alacrity against armor is a good trade: agility is better against one attacker, armor against many.
- Doing nothing is dangerous at every level, which is exactly what the rules promise.
- Tier 1 and 2 crafting has sensible odds.
