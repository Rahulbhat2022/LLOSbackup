> Working report. Its codes are its own and do not match those in *Rules Audit.md*. Script names refer to temporary files that were not kept.

# Audit: weapon combat, actions, defence, armor, wounds

Scripts: `cmb_sim.py` (exact convolution), `cmb_sim2.py` (exact plus Monte Carlo: 4,000 fights or 20,000 bleed-outs per cell, seed 7). `cmb_check.py` holds the C-02 and C-03 follow-up figures. All are in the scratchpad. "Computed" = from those scripts, "judged" = my reading. Line numbers are `website/rules.js` unless marked `html` (index.html).

## Assumptions used

1. P(success) = (11 - DC)/10. Default DC 6. **Damage roll at DC 6, unaffected by weapon to-hit modifiers, block, cover or flanking.** The site never gives a damage DC.
2. Order: to-hit, then Dodge removes successes, 0 net = miss, else damage pool = net successes + weapon dice, then Brace, then soak, then wounds. Deep = floor(w/2), shallow = remainder.
3. Rogue / attacker: start pool 5 (attribute 3 + art 2), 1.5 AP; mid (L9) pool 9 (5+4), 2.5 AP; high (L13+) pool 12 (7+5), 3 AP. AP follows the Rogue table (+0.5 at levels 4, 9, 13). Attributes above 5 are assumed legal; the site gives no cap.
4. Defenders: Fortitude 3 / 4 / 5; Agility + Dodge 5 / 8 / 12; Brace charges (Art of Brace) 2 / 3 / 5.
5. Slight attack halves the attribute + art pool, rounded down. Weapon dice are not halved, because the text only halves "to hit".
6. Shallow overflow: each shallow beyond the maximum becomes 1 deep, and the shallow track stays full. "Down" = all deep slots full.
7. Sneak attack successes are added to the to-hit roll, first attack each turn only.

---

## A. Critical

### C-01 Reaction debt has no limit, so reactions are either infinite or a permanent stun (Critical, judged + arithmetic)
> "reactions are not limited to once per turn: the feature using the reaction determines its cost, which is subtracted from your next turn's actions." (ACTIONS, Reaction, L44)

Nothing says what happens when the cost exceeds the next turn, or when the fight ends first.
- A starting character has 1.5 AP. Three paid dodges, or one Riposte plus one Dodge, erase the whole turn.
- **If excess debt vanishes**, everything after 1.5 AP is free: unlimited dodges, and one full Riposte attack per incoming attack. Debt also vanishes when the last enemy drops, so the final round of any fight is free.
- **If excess debt carries over**, four attackers making one normal + one Slight attack each (8 attacks) cost 3.5 AP per round to dodge (one free via Alacrity) against 1.5 AP income. The target never acts again.

**Fix:** "You cannot spend more AP on reactions than your next turn will have. Once it is all spent you may only use free reactions (Brace, Alacrity, a shield's free block)." This keeps the painful trade and closes both ends.

### C-02 Action denial: cheap attacks trade evenly with dodges, and numbers do the rest (Critical, computed)
> "Slight attacks ... make an attack with half as many dice on the to hit" (L250); "A reaction that must be taken for each individual creature attacking you" (Dodge, L95)

A 0.5 AP Slight attack is answered by a 0.5 AP dodge, so one attacker can cancel one defender's turn and every further attacker is profit. Weak mob: pool 3, 2-dice weapons, one normal + one Slight attack each, attacker DC 5 when flanking.

| Attackers | Unreacted wounds/round | Your defence DC if flanking applies to it | Wounds from one normal hit after a 5-die dodge |
|---|---|---|---|
| 1 | 2.4 | 6 | 0.24 |
| 2 | 5.5 | 7 | 0.53 |
| 4 | 10.9 | 9 | 1.11 |
| 6 | 16.4 | 10 | 1.46 (undodged 1.84) |

Computed chance that the whole deep track of an unreacting Fortitude 3 character fills in one round (split 2 shallow/1 deep, then full 3/3): two attackers 95% / 30%, three 99% / 68%, four 100% / 90%. With the first attack dodged for free, four attackers still do it 100% / 79% of the time.

The text is also ambiguous: "for each individual creature" can mean one dodge covers all of that creature's attacks this turn, or one dodge per attack.

**Fix:** "One Dodge or Block covers every attack that creature makes against you this turn; roll once and spread the successes." Also state that flanking does not raise the DC of defensive rolls (see C-09).

### C-03 Wound capacity is written two ways, and lethality doubles between them (Critical, computed)
> "Maximum shallow wounds equals your Fortitude score." (L183) and "Determines your maximum shallow wounds and deep wounds." (Fortitude, L8)
> "Max wounds equal to Fortitude (half deep, half shallow)." (L216)

Hits needed to fill all deep slots, longsword, same-tier attacker:

| Defender | Reaction each hit | Split total | Full + full |
|---|---|---|---|
| Start, FOR 3 | none | 1.4 (2 shallow/1 deep) or 2.2 (1/2) | 3.6 |
| Start | Brace | 3.0 / 4.4 | 8.0 |
| Start | Dodge | 4.2 / 6.8 | 11.6 |
| Mid, FOR 4 | none | 1.7 | 3.2 |
| High, FOR 5 | none | 1.4 / 2.0 | 3.2 |

Under the split reading with odd Fortitude rounded towards shallow, **one unreacted starting-level hit fills the deep track 72% of the time**. Rounded towards deep it is 15%. Under the full reading it is under 1%.

**Fix:** adopt "shallow slots = Fortitude, deep slots = half Fortitude rounded up" (computed: 2.5 / 1.7 / 2.1 unreacted hits at start / mid / high, so still lethal), or pick one of the existing two, and delete the other sentence. State the rounding.

### C-04 Filling the deep track has no stated effect, and extra deep wounds have none either (Critical, judged)
> "If all deep wound slots fill and time passes again, you die." (L184)

Nothing says you fall unconscious, lose actions, or die at the moment the track fills. As written, a character with every slot full fights normally for another Fortitude turns, and any deep wounds beyond the last slot do nothing. An executioner cannot finish a conscious target except by waiting. Classes and spells assume states the core rules never define: "the one that would start your death countdown" (classes.js L147), "going unconscious" and "dying creature" (spell list).

**Fix:** "When your last deep slot fills you are Dying: prone, one half action per turn, dead in Fortitude rounds unless stabilised. Any further deep wound while Dying kills you."

### C-05 Brace is called the default defence, but a normal character may have zero uses (Critical, text)
> "You may take this reaction an amount of times equal to the amount of points you have in Art of Brace." (L112)
> "Your default answer to physical and elemental spells" (SPELL_MECHANICS)

- Art of Brace is not in the Arts list (WEAPON_ARTS / OTHER_ARTS, L159-175). It appears only in the two Brace entries. With no points you cannot Brace at all.
- The Actions page gives no period for the uses, the Combat Guide says "per encounter", and Spell Mechanics mentions no limit.
- The text says Brace is weaker than blocking: "tanking a hit is riskier than dodging or blocking it". Computed, it is the reverse. Against a pool-5 longsword (2.22 wounds), Brace with 3 dice prevents 1.21 for free; Block 2 prevents 0.64 for 0.5 AP.

**Fix:** list Art of Brace, and set uses to "1 + Art of Brace per encounter". Correct the wording to "free but limited".

### C-06 Armor cannot be applied: weapons have no damage type (Critical, text)
> Armor has "Slashing: 2, Bludgeoning: 0, Piercing: 1" (L373); weapon entries hold only name, ability, dice, block, range, feature (L297-320).

A search of rules.js, index.html and the draft Weapons.md finds no weapon-to-type assignment. Each point of soak is worth roughly 0.4 to 1.0 wounds per hit, so the choice between soak 0 and soak 2 changes a pool-5 longsword hit from 2.22 to 0.59 wounds.

**Fix:** add a Type column. Suggested: Dagger P/S, Rapier P, Spear P, swords S, axes S, hammer B, Glaive S, Halberd S/P, bows, crossbows and darts P, sling B.

### C-07 Rock / Scissor weapon classes are used but never defined (Critical, text)
> "Rock weapons cannot use riposte" (L90); "If weapon defence DC is already ignored (e.g. Rock weapons), instead gain +2 weapon dice Scissor weapons cannot perform heavy attacks." (L234); "Rock weapons cannot perform precision attacks" (L238)

The site has no list of which weapon is which, no Paper class at all, and no rule that Rock ignores weapon block. All of it exists only in the draft Weapons.md, along with the +/-1 DC triangle, reach, off-hand Slight attacks and "Armors can soak 1 less point of damage from Rock weapons". This also decides whether great weapons are worth using (C-08).

**Fix:** bring the class column and its rules into the book.

---

## B. Major

### C-08 Great weapons are a trap option (Major, computed)
> "DC for success when attacking +2 to hit." with 3 dice, against the Longsword's 2 dice, block 2, no penalty (L300-302, Longsword L305)

Mean wounds per normal attack, nobody reacting:

| Weapon | Pool 3 | 5 | 8 | 12 | Pool 5 vs soak 2 | Pool 5 vs 5-die dodge |
|---|---|---|---|---|---|---|
| Longsword / Glaive | 1.62 | 2.22 | 3.00 | 4.00 | 0.59 | 0.68 |
| Greatsword / Hammer / Axe | 1.44 | 2.00 | 2.61 | 3.28 | 0.56 | 0.35 |
| Rapier / Dagger | 1.37 | 1.99 | 2.90 | 4.10 | 0.43 | 0.70 |
| Spear / Halberd | 1.19 | 1.73 | 2.50 | 3.50 | 0.30 | - |

- At base DC 6 with no soak the +2 DC **never** pays, at any pool from 1 to 20. With soak 1 to 3 it wins only at pools of 4 or less, by small margins (0.33 vs 0.28 at pool 3, soak 2).
- It needs 4 dice to match the Longsword at pools 3 to 9, and 5 dice at pool 12. The draft had 4 dice; the site cut it to 3.
- Two exceptions depend on undefined Rock rules. If Rock ignores weapon block, a Greatsword beats a Longsword into block 2 (2.00 vs 1.58 at pool 5). A Rock Heavy Attack (5 dice, 1.5 AP) deals 2.83, still below a Longsword's normal + Slight at 3.47, but it wins against soak 2 (1.24 vs 0.74).

**Fix:** restore 4 dice, or keep 3 dice and drop the penalty to +1 DC (computed: 2.38 vs 2.22 at pool 5, 3.90 vs 4.00 at pool 12). Keep "ignores weapon block".

### C-09 Other dominated weapons (Major, computed + text)
- **Longsword is best in slot below pool 10.** It ties for top damage, has the best weapon block (2) and can use either attribute. The Rapier overtakes it only from pool 10 (pool 11 against soak 2+). For Rogues the Longsword also qualifies for Sneak Attack if "Str or Agi" counts as using Agility.
- **Greataxe = Great Hammer**, and both are strictly worse than the **Greatsword** (same line, block 0 vs 1).
- **Dagger vs Rapier:** identical dice, DC and block. The Rapier has Long reach; the Dagger has throwing and concealment. Fine as a niche choice.
- **Halberd vs Longsword:** one die fewer, Strength only, in exchange for Long reach. **Glaive** has reach and 2 dice but block 0. "Long" and "Short" melee range are never given distances.
- **Shortbow vs Light Crossbow:** the crossbow has one more die, -1 DC, more range and no reload line, although the Art of Crossbows text calls crossbows "slower to reload". The Hand Crossbow and Sling are weaker still.
- **Heavy Crossbow:** with its reload (1.5 AP per shot) it averages 1.33 wounds/AP at Long range with pool 5, against 1.92 for the Light Crossbow. It wins only against armor.
- **War Bow** ignores 2 armor: against soak 2 at Long range, pool 5, it deals 2.00 vs 0.43 for a Composite Bow at Medium. Bow prerequisites (Str 3-5) are the only balance.

**Fix:** give Greataxe, Hammer and Greatsword different riders (for example hammer: 1 less soak; axe: +1 die against soak 0; sword: block 1). Add "Reload: half action" to the Light Crossbow.

### C-10 Slight attacks beat normal attacks because weapon dice are added every time (Major, computed)
Unreacted wounds from a longsword:

| Pool | Normal per AP | Slight per AP | Whole 1.5 AP turn: 3 Slight | Normal + Slight | Precision | Heavy |
|---|---|---|---|---|---|---|
| 5 | 2.22 | 2.50 | 3.75 | 3.47 | 2.22 | 2.22 |
| 9 | 3.25 | 3.88 | 5.81 | 5.19 | 3.25 | 3.25 |
| 12 | 4.00 | 4.97 | 7.45 | 6.48 | 4.00 | 4.00 |

Rounding matters at odd pools: at pool 5, rounding up makes it 3.25 per AP. Slight attacks also drain more reactions (C-02). The counterweight is armor: against soak 2 at pool 5, Slight falls to 0.31 per AP against 0.59. So the best tactic is spam against anyone unarmored.

**Fix:** "A Slight attack halves the to-hit pool **and** the weapon dice, both rounded down", which also tames opportunity attacks.

### C-11 Precision, Feint and most Heavy attacks are never worth their cost (Major, computed)
- **Precision (1.5 AP):** raises the dodge DC by 1. Against a dodger at pool 5 it deals 0.95. A normal + Slight for the same AP deals 0.78 if both are dodged (two reactions spent) or 1.93 if only the first is.
- **Feint (1 AP):** adds half its successes as dice to the next attack. Gain at pool 5: +0.26 wounds if the dice are to-hit, +0.48 if damage. A second normal attack is worth +2.22. Even at pool 12 the best case is +1.37 vs 4.00. Feint + normal costs 2 AP, more than a starting turn.
- **Heavy (1.5 AP):** only removes weapon block. Into block 2 at pool 5 it deals 2.22; normal + Slight into the same block deals 2.39.

**Fix:** Precision: "the target cannot Dodge or use Alacrity against this attack". Feint: 0.5 AP, and the target cannot react to your next attack if the feint scores more successes than their Wits. Heavy: ignore weapon block and add +2 weapon dice for every weapon.

### C-12 Paid Block is the worst use of AP, and block stacking is undefined (Major, computed)
Wounds prevented per 0.5 AP against a longsword:

| Attacker pool | Dodge (5/8/12 dice) | Block 2 | Block 1 | Brace (free) | A Slight attack would deal |
|---|---|---|---|---|---|
| 5 | 1.53 | 0.64 | 0.30 | 1.21 | 1.25 |
| 9 | 2.21 | 0.94 | 0.46 | 1.77 | 1.94 |
| 12 | 3.10 | 1.21 | 0.60 | 2.26 | 2.48 |

Dodge is the only paid defence worth more than attacking. Block prevents about half of what the same AP would inflict. An untrained dodger (2 dice) gets 0.66, the same as Block 2. If Block and Brace combine, the pair takes 2.22 down to 0.62.

If a shield (2) and longsword (2) may be added together, block 4 means DC 10 and prevents 1.56. The rules never say. They also do not say whether Block is declared before or after the to-hit roll, although the Combat Guide places it after the roll while saying it "raises the attacker's DC".

**Fix:** "Declare Block or Dodge after seeing the to-hit dice; Block re-reads those dice at the higher DC. Use one block value only." Let shields scale, for example +1 block at Art of Shield 3. Art of Shield currently has no stated effect on Block against weapons.

### C-13 Riposte and Defensive Stance (Major, judged + computed)
> Riposte: "after the attackers attack is complete ... perform a normal attack." 1 AP (L89)
> Stance: "opportunity attacks cost 0 AP until your next turn ... Block actions cost 0 AP." (L70-83)

- Riposte is a normal attack bought early. It is never worse than attacking on your own turn unless you wanted to Block, and with uncapped debt (C-01) four attackers grant four full attacks (8.9 wounds at pool 5). It also skips the initiative order.
- Stance costs a whole turn. Three dodges for the same 1.5 AP prevent 4.6 wounds, while a free Block 2 prevents 0.64 per hit, so Stance pays only from about the 8th attack. Its real use is unlimited free opportunity attacks (1.25 wounds each at pool 5) against every caster and archer in reach, with no cap per target.
- "unless they exert themselves": exertion is not defined anywhere on the site.

**Fix:** Riposte once per round, only if the triggering attack dealt no deep wound. Stance: one free opportunity attack per enemy per round, and +1 to your block value. Define or remove "exert".

### C-14 Help adds the skill to every die (Major, computed)
> "you add your skill modifier to each d10 rolled by your ally for their relevant check." (L101)

A +3 on every die is the same as DC 6 becoming DC 3.

| Helper skill | Effective DC | Ally pool 5: expected successes | P(4+ successes) |
|---|---|---|---|
| 0 | 6 | 2.5 | 19% |
| 2 | 4 | 3.5 | 53% |
| 3 | 3 | 4.0 | 74% |
| 5 | 1 | 5.0 | **100%** |

Outside combat this removes failure. In combat, to-hit only, it is weak: a +3 helper adds 0.78 wounds, less than their own 2.22 attack. If it also applied to the damage roll it would add 2.58, more than attacking. No AP cost is stated, "skill modifier" is undefined, and nothing stops several helpers stacking.

**Fix:** "Help costs 1 AP. Add dice to the ally's pool equal to your points in the skill (maximum 3). One helper per roll."

### C-15 DC has no floor or ceiling (Major, computed)
Only Flanking mentions a limit ("maximum DC 10", L212).
- **Upwards:** Long range +2, moving target +1, cover +1, shield block +2 gives DC 12 from base 6. At DC 11+ a success is impossible. A pool-5 longsword-equivalent weapon deals 2.22 at DC 6, 1.17 at DC 9, 0.66 at DC 10 and 0 at DC 11.
- **Downwards:** Rapier -1, flanking -1, Parrying Cloak -1 gives DC 3; one helper with +2 makes it DC 1, where dice cannot fail.
- Cover is "per level", but the levels are not numbered.

**Fix:** "No modifiers can take a DC below 3 or above 9. Each +1 beyond 9 removes one die instead." Cap cover at +2 (half) with full cover meaning no line of attack.

### C-16 Flanking became harsher when it was copied to the site (Major, text + computed)
> "their DC for successes on d10 rolls against those enemies increases by +1 for every creature beyond the first (maximum DC 10). Enemies attacking the flanked creature have their success DC decreased by 1." (L212)

"d10 rolls against those enemies" can include Dodge and Brace. With four attackers that puts a 5-die dodge at DC 9, and a normal hit goes from 0.33 to 1.11 wounds after dodging. Your own longsword drops from 2.22 to 1.17. The draft also says the attackers' bonus "does not increase with more people"; the site lost that clause. Flanking also applies Distracted, which feeds Sneak Attack, and Distracted itself is never defined.

**Fix:** "applies to your attack rolls only, maximum +2; attackers get -1 DC regardless of numbers". Define Distracted.

### C-17 One untreated deep wound kills a starting character in 3 to 9 rounds, and treatment has no rule (Major, computed)
> "you have a number of turns equal to your Fortitude score to secure it. If time passes and the wound is not treated, you gain another deep wound." (L184)

Monte Carlo from **one** untreated deep wound. Each deep wound runs its own repeating Fortitude timer, plus the bleed from table rows 1-3:

| Character | Deep slots | Median rounds to full | Median rounds to death |
|---|---|---|---|
| FOR 3, Toughness 2 | 1 | 0 | 3 |
| FOR 3, Toughness 2 | 2 | 3 | 6 |
| FOR 3, Toughness 2 | 3 | 6 | 9 |
| FOR 5, Toughness 4 | 3 | 10 | 15 |
| FOR 5, Toughness 4 | 5 | 11 | 16 |

By death a FOR 3 victim carries an average of +0.8 (1 slot) to +3.0 (3 slots) DC on all actions (Arterial and Laceration stack), so the wound also stops you treating it. The site gives **no action, roll, DC or tool for "securing", "treating" or "stabilising"** a wound. The only stated ways are class features and Vitalics spells; Medicine is only a skill name.

**Fix:** "Secure a wound: 1 AP, Medicine + Intellect, DC 6, successes = the target's deep wounds (maximum 3), or no roll outside combat with 10 minutes and bandages." Let one timer cover all deep wounds rather than one timer each.

### C-18 The stabilise relapse roll is close to impossible (Major, computed)
> "needing successes equal to 2 + (your total deep wounds), at DC 6 + 1 per deep wound." (L185)

| Fortitude + Toughness dice | 1 deep | 2 deep | 3 deep |
|---|---|---|---|
| 5 | 32% | 3% | 0.03% |
| 7 | 58% | 13% | 0.5% |
| 10 | 83% | 35% | 3% |

Difficulty rises on both axes at once, so stabilising means "until the next hit".

**Fix:** scale one axis only: DC 6, successes = total deep wounds.

### C-19 Deep wound table errors (Major, text)
- **Row 5** gives "−1 DC to actions using affected body part". Lower DC is easier, so being stabbed is a **bonus**. It should be +1 DC. The same slip is in the draft.
- **Row 3** gives "−1 to all physical actions" with no unit (die, DC or success).
- **Rows 1-3** say "another deep wound in rounds equal to successes" and do not cover 0 successes: 34% at DC 8 with 3 dice, 17% with 5.
- "Bleeding moderately", "light bleeding" and similar labels have no mechanical meaning. Rows 4-9 need a location but there is no location roll.
- The table's own timers and the general Fortitude timer are never reconciled.

**Fix:** correct row 5, write "minimum 1 round" on rows 1-3, and add a d10 location column.

### C-20 Heavy armor, shield and Brace approach immunity for equals (Major, computed)
Pool-5 longsword against soak 3 + shield block 2 + Brace 3: **0.01 wounds per hit**. At pool 9 against Brace 4 it is 0.04, and at pool 12 against Brace 5 it is 0.06. With soak 2 instead, filling the deep track of a same-tier defender takes 34 to 112 hits, depending on tier and wound reading. This holds only while Brace charges and blocks last.

Rogue with a rapier, defender using only free reactions, average rounds to fill the deep track (sneak off / on):

| Tier | Defender | Split wounds | Full wounds |
|---|---|---|---|
| Start | Unarmored | 2.6 / 2.0 | 5.8 / 4.6 |
| Start | Medium (soak 2) | 8.9 / 5.9 | 18.1 / 12.0 |
| Start | Heavy (soak 2) + shield | 15.6 / 8.8 | 31.3 / 18.2 |
| Mid | Unarmored | 1.8 / 1.4 | 3.1 / 2.4 |
| Mid | Heavy + shield | 4.0 / 3.0 | 7.0 / 5.0 |
| High | Unarmored | 1.5 / 1.2 | 2.8 / 2.1 |
| High | Heavy + shield | 2.9 / 2.2 | 4.9 / 3.6 |

(Split = shallow gets the odd point. Brace charges 2/3/5 per fight; the shield's free block is used on the first attack.) Armor decides fights at start and matters much less later, because pools grow and soak does not. The real problem is low level.

**Fix:** "Soak cannot reduce a hit below 1 shallow wound", or reduce soak by 1 for every 3 net to-hit successes. Either keeps armor strong without immunity.

### C-21 Alacrity is written loosely, and armor choices have clear winners (Major, computed)
> "Once a turn you may take the dodge action for free. Any unarmored person also gains this feature." (html L988)

- "Once a turn" can mean once per round, or once on **every** creature's turn, which would be a free dodge against each attacker. The shield says "once per round". Use the same wording for both.
- At one attack per round, unarmored + Alacrity (0.68 wounds at pool 5) nearly matches medium soak 2 (0.59). At pool 9 and above it is better (1.04 vs 1.38). At three attacks it is far worse (5.12 vs 1.76). A good balance, if the wording is fixed.
- Light armor has soak 0 against one type, where it equals wearing nothing, and it needs a point in Art of Armor.
- **Scale/Lamellar (1/1/2, Loud 1)** has the same total soak as **Breastplate+Mail (2/1/1, Loud 2)** but is quieter.
- **Field plate + Mail (3/2/2)** is at least equal to every other armor in every column. Only Str 5, Art of Armor 4 and Loud 3 hold it back.
- The site's medium values differ from the draft (Chain 2/0/1 vs 1/0/2; Scale 1/1/2 vs 2/1/1). Confirm the site is intended.

**Fix:** "once per round". Set Breastplate+Mail to Loud 1.

---

## C. Minor

- **C-22 Feint entry pasted over** (L241): the first of two "Feint(1 AP)" entries contains the Concentration text. Delete it.
- **C-23 Melee range penalty contradicts itself:** RANGE_RULES says "Melee vs Short Range target: +2 DC (negated by shield)" (L324); the Weapons page says "+1 DC on block" (html L936). The draft shows these are two rules merged: ranged weapons get +2 DC in melee, and attacking a *short-range* wielder modifies block by 1. "+1 DC on block" also has no meaning, since Block is not a roll. Fix: "Firing a ranged weapon at a target in melee reach: +2 DC", and drop or rewrite the other.
- **C-24 Block against spells:** Actions says add "the amount of **dice** you have in shield" (L145); Spell Mechanics says add block value "as bonus **successes**". With Brace 3 and shield 2 that is 2.5 vs 3.5 expected successes. Pick dice.
- **C-25 Movement cost:** you start with "1 Action, 1 Half Action, **Movement**" (L216, html L879), but "Moving costs a half action" (L62). Is one move free? No movement distance is given anywhere either.
- **C-26 Fast Movement** gives -1 DC on dodges with no downside, beyond the movement half action, for non-casters who do not block (a pool-5 hit goes from 0.68 to 0.46 after dodging). It also triggers "Moving Target +1 DC" for archers. Fix: only if you moved your full speed.
- **C-27 Opportunity attacks:** no limit per round, and "Casts magic" does not say per spell or per component. A three-component spell could draw three attacks (3.75 wounds at pool 5). Fix: one per enemy per round, triggered by the first component.
- **C-28 Dodge appears twice:** as an Agility skill (L17) and as Art of Dodge (L170). Say which one the Dodge pool uses; if both, a starting dodger gains 2 or more dice.
- **C-29 Helpless targets:** unconscious or paralysed targets take deep wounds equal to full successes (2.2 on average at pool 5), but only those two states are listed. Restrained, prone and surprised targets have no rule, and a surprise attack is only called a "Free Action". No turn-order rule exists on the site, though classes refer to initiative.
- **C-30 Sneak Attack timing:** not stated whether the automatic success is added before Dodge or can turn a miss into a hit. At pool 12, +5 automatic successes raise a rapier hit from 4.1 to 6.6 wounds and make a miss impossible without a reaction.
- **C-31 Shallow overflow:** "Accumulate too many and they convert to a deep wound" (L183) does not say when, how many, or whether the shallow track clears.
- **C-32 Material bonuses** mix "+1 damage die" and "+2 damage" (L334-364). If "+2 damage" means automatic successes it equals 4 dice and one extra deep wound every hit. Write all as dice.

---

## D. What works

- Dodge, Brace and soak acting at different points gives real choices, and dodging is correctly the best paid defence.
- Alacrity vs soak is a good trade: one attacker favours agility, many favour armor.
- Doing nothing is properly dangerous at every tier under either wound reading.

## E. Rules to write (grepped, absent from the site)

Turn order; damage-roll DC; DC limits; reaction-debt cap; Dying state; securing and treating wounds; natural recovery of physical wounds; Distracted; Exert; Rock/Paper/Scissor list; weapon damage types; hands per weapon and off-hand attacks; melee reach and movement distances; cover levels; rounding; surprise; critical hits (used by Boron-Lattice, L362).
