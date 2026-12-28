> Working report. Its codes are its own and do not match those in *Rules Audit.md*. Script names refer to temporary files that were not kept.

# Audit: missing rules and contradictions

**Counts:** 16 Blockers, 38 Important, 13 Nice to have. 34 rule contradictions, plus weapon, armour and spell table differences.

Method: read as a new GM who owns only the text. 'Website' = rules.js, index.html, spells. 'Draft' = the new ttrpg system folder. Class text and campaign stat blocks are cited only as evidence of intent. Defaults marked as proposed are my judgement, not the author's rules; percentages are computed (gaps_calc.py). Assumption: unprinted DC is 6.

## 1. Walkthrough: where the text runs out

- **Make a character's numbers.** Eight attributes and 25 skills are named, no starting values, no points to spend, no maximum. I can choose a Rogue and take 3 class points. I cannot write one pool on the sheet. Fortitude gives wounds, by two formulas (C1). **Stops at step one.** (G3, G8)
- **Make a skill check.** 'roll dice from the relevant stat plus the skill modifier'. I guess it means one die each. No DC, no number of successes, no result for failing. Lockpicking is a point in 'the lockpicking skill', which is not on the skill list. (G1, G2)
- **Make an opposed check.** Rogue sneaks past a guard. No opposed rule. Disarming Strike suggests a DC from the guard's points, Counterspell suggests comparing successes. (Opposed checks)
- **Start a fight.** No initiative, no surprise procedure, no starting distance, no enemy numbers. (G4, G16)
- **Take turns.** Do I have 1.5 AP plus a free move, or do I pay for moving (C3)? How far do I move? 'AP' is never explained. I attack with a dagger: pool is clear (Agility + Art of Daggers), DC is not. Three action types mention Rock or Scissor weapons, and I cannot tell which mine is. (G5, weapon classes)
- **Get hurt.** To-hit, then Dodge or Block in the wrong order (C5). Damage pool is clear, its DC is not. Armour reads 'Slashing 1' and my enemy's weapon has no damage type. Brace needs points in an art that does not exist (C8). 5 successes left = 2 deep + 1 shallow. One table roll or two? 'Take another deep wound in rounds equal to successes': I rolled 0 successes. Now or never? (G6, G7, wound entries)
- **Get treated.** 'secure it' within Fortitude turns. By whom, with what roll, for what action? Without a Vitalics caster the only honest reading is that the wounded always bleed out. (G10)
- **Drop.** My last deep slot is full. Am I awake? One countdown, or one per wound? (G9)
- **Rest.** No definition, no healing, no spell point recovery. (G11)
- **Level up.** No trigger for a level. Rogue level 2: '+1 ability, one feat, proficiency in 2 weapons'. No feats exist. Weapons have arts, not proficiency. Skills never improve on the website. (Advancement, Feats, Buying skills)
- **Buy gear.** Eleven poison ingredients have prices. Nothing else does. No starting money. (Money)
- **Travel.** No distance, pace, supplies, weather or navigation rule. Only spells mention it. (Travel)
- **Craft an oil.** Basic Beast Oil: Beast Essence + Refined Oil, DC 6, 3 successes, 30 minutes. This is the most complete procedure in the book. Missing: the pool, the kit, the source and price of Beast Essence, yield, failure, time to apply, whether a miss uses a charge, what +1 damage is. (Crafting, Applying, +1 damage)
- **Learn a spell.** Level 1: Arcana DC 7, 1 success, 1 hour: works. Which attribute? Level 3: DC 9, 9 successes, impossible in practice; level 5 needs an 11 on a d10. (C2)
- **Cast a spell.** Fireball: Action x5, Half x4, Half x3. No pool. At my guess of 8 dice, DC 6, one roll of 5 successes passes 36%, and at 10 dice all three parts in a row pass 49%. It costs 2 AP, so it spans two turns on 1.5 AP and depends on the one-round lock. Once it lands, the damage and Brace steps resolve well. (G12)
- **Raw cast.** The Weaver's core power has no rule on the website. (G14)

## 2. Terms used but not defined

### Conditions, with proposed text

| Condition | Proposed rule | Used in (up to 3) | Partial definition found |
|---|---|---|---|
| Restrained | Speed 0. No Dodge, Block or Brace. +1 DC on attacks. Attackers have -1 DC. Escape: 1 Action, Strength + Athletics or Agility + Acrobatics against the source's threshold. | Ensnaring Thicket, Strangling Growth, Magma Fissure | No Brace, Psyche or Block while restrained (rules.js:118, 137, 146) |
| Prone | Melee attackers -1 DC, ranged +1 DC. Crawl at half speed. Standing costs a half action (1 Action in Encumbersome armour). | Shockwave, Orbit, Pressure Wave | Encumbersome: standing 'costs an action' |
| Blinded | Sight checks fail. +3 DC on attacks. No Block; Dodge +2 DC. | Blind, Helios Unbound, Blindness of Heaven | Block needs you to perceive the attack |
| Deafened | Hearing checks fail. Vocal components +1 DC. | Pressure Wave, Armour of Heaven | none |
| Stunned | Lose your next turn's AP. No reactions. | Thanatos, Chain Lightning | none |
| Paralysed | No actions, movement or speech. Physical wounds are not halved: all are deep. | Soul Fetter, Paralytic Serum | rules.js:182, 643 |
| Unconscious | As paralysed, unaware, drops held items, concentration ends. | Death Ward, Contingency, Sending | rules.js:182, 643 |
| Frightened | +1 DC while you see the source; cannot willingly move closer. | rules.js:643, Draconid and Demon oils | Fear uses Strengthen Psyche |
| Charmed | Will not harm the charmer; +2 DC to resist their Presence rolls. | rules.js:580, Demon oil, Bulwark of Asha | GM note: 'treats her as trusted, non-threatening' |
| Poisoned | +1 DC to all rolls and 1 shallow wound at the start of each of your turns, unless the poison says otherwise. | Vital Surge, oils, classes | Radiation Sickness |
| Distracted | Sneak Attack applies. +1 DC on Perception and concentration. | Sneak Attack I-V, Flanking, rules.js:647 | 'might raise it by 1' |
| Hidden / Invisible | Unseen. Your next attack: target Distracted and cannot react. Invisible but located: +2 DC to be hit. | Shadow Cling, Veil of Non-Being, Refraction | Shadow Cling compares points |
| Exhausted | Levels 1-4, see Exert. | Vital Surge, Knit the Whole, Resurrection Pulse | 'cannot take more than a half action per turn' |
| Frozen | Already defined in Cone of Cold; move it to the glossary. | Cone of Cold | complete |
| Petrified | Already defined in Petrify. | Petrify, rules.js:580 | complete |

### Other terms

| Term | Used in (up to 3) | Partial definition found |
|---|---|---|
| Advantage | Foresight (minor); Lay on Hands; rules.js:647 | 'would reduce the effective DC' |
| AP | Defensive Stance; Heavy attack '1,5AP'; Dodge(0.5 AP) | none; brief assumption |
| Exert | Defensive Stance | Fighter Action Surge |
| Hide / Disengage | Cunning Step; Shadow Veil; Fade into Shadows | none |
| Initiative / surprise | Corpse Tide; Verdant Titan; Death Strike; Thread Sight | class text only |
| Short / long rest | Somatic Surge; ether focus tiers; Temporal Anchor | Rest Ritual |
| Encounter | Brace; Fravashi; Voidglass focus | none; use 'from initiative until the danger ends' |
| Critical hit / critical mass | Boron-Lattice; Radiation draft | none |
| Damage / success / wound success / wounds | oils; Particle Beam; Fireball | Guide: each success is one wound success |
| Soak | Heavy Crossbow; Adamantine Shell; World Tree | Guide step 4 |
| Natural armor | Iron; Red Meteorite | none; treat as soak of a creature |
| Incorporeal | Specters; Silver; Specter Oil | 'standard weapons cannot harm them' |
| Resistance / immunity | Draconid, Elemental oils; Necrotic Field | none |
| Spell attack | Force Catapult; Warding Nexus | contradicted |
| Spellcasting level / ability / threshold | Spell Points; concentration; Chains from the Grave | partial |
| Reaction roll / defensive roll | Shockwave; Wither; Warding Nexus | none |
| Raw cast | all Raw Casting tiers; Gesture Focus; Arcane Conduit | draft |
| Ritual | Remove Curse; Safe Passage; Material component | draft example only |
| Rock / Paper / Scissor | Riposte; Heavy; Precision | draft |
| Feat, Alert | Rogue 2-18; Master Assassin | none |
| Proficiency / points / 'prof' | ARMORS; Rogue; Shadow Cling | draft cost rule |
| Stats/2, tier degrade | Animate Remains; Bone Army; Age 'abilities degrade by 1 tier' | none |
| Difficult terrain / sprint | Fireball; Ghost Walk; Encumbersome | 'quartered' |
| Darkvision / dim light | Eclipse; Veil of Non-Being; Warm Flicker | none |
| Magical sight | The Source; Glyph of Warding; Unseen Wall | who has it is never said |
| Dying / death save / 0 wounds | Stabilise; Mass Restoration; Disintegrate | partial |
| Secured / treated | rules.js:184, 196, 197 | none |
| Curse, disease, affliction | Remove Curse; Wither; Cure Affliction | none |
| Undead | Consecrate Ground; Pillar; False Sun 'daylight penalties' | not one of the 14 creature types |
| Huge / Medium | Unmaking; Eye of the Storm | none |

## 3. Contradictions

### Rules

| ID | Topic | Side A | Side B | Keep |
|---|---|---|---|---|
| C1 | Wound maximum | rules.js:183 "Maximum shallow wounds equals your Fortitude score"; Fortitude "Determines your maximum shallow wounds and deep wounds" | rules.js:216 "Max wounds equal to Fortitude (half deep, half shallow)"; draft: "As many wound equal to your fortitude. Half of which will be deep" | Shallow = Fortitude, deep = half rounded down (min 1). All 6 GM stat blocks use exactly this. |
| C2 | Learning spells vs a d10 | MAGIC_THEORY: "Arcana check (DC: 6 + spell level). You need successes equal to the spell level squared" (draft identical) | Any d10 tops out at 10. Level 5+ needs DC 11 or more; level 4 needs sixteen 10s | Neither. Replace the formula. |
| C3 | Movement: free or paid | rules.js:216 start each turn with "1 Action, 1 Half Action, Movement, and 1 Interact" | rules.js:60 "Moving costs a half action" | Paid. Drop 'Movement' from starting resources (or it doubles as a third half action). |
| C4 | Block against spells | ACTIONS Block: "add the amount of dice you have in shield on top of the brace" roll | SPELL_MECHANICS and COMBAT_GUIDE: "add your weapon or shield block value as bonus successes" | Dice. 2 automatic successes for 0.5 AP equals about 4 dice. |
| C5 | Block timing | COMBAT_GUIDE step 1 to-hit roll, step 2 defender reacts | Same step: "Block raises the attacker's DC"; also "this reduces the amount of to hit dice" though Dodge removes successes | Declare defence before the roll. Say 'successes'. |
| C6 | Dodge frequency | ACTIONS: "must be taken for each individual creature attacking you"; Guide: "Rolled separately per attacker" | Draft notes: "The dodge reaction cost half of an action per attack its trying to dodge" | Per attack. |
| C7 | Dodge with Brace | SPELL_MECHANICS: "Dodge and Block can supplement a Brace-eligible spell"; spell box repeats it | Same section: "Dodge cannot be combined with either"; Brace note: not after a Dodge "on the same instance" | Dodge replaces Brace. Reword to 'Dodge may be used instead of Brace'. |
| C8 | Brace limit | ACTIONS: "an amount of times equal to ... Art of Brace", no period. Called "Your default answer" | COMBAT_GUIDE: "per encounter". Art of Brace is not in the arts list, so nobody can own a point | Per encounter, 1 + Art of Brace, and add Art of Brace to the arts list. |
| C9 | Spells never roll to hit | SPELL_MECHANICS: "no attack roll is made, the spell simply lands" | Force Catapult "Roll dice equal to your spell attack"; Warding Nexus "incoming spell attacks"; Green Wrath vines "wounds on hit" | Auto-hit. Strip 'spell attack' from the spells. |
| C10 | Automatic defence | "There is no automatic defensive roll" (three places) | Warding Nexus "before the target's defensive roll"; Brahmanda "(Agility + Acrobatics, half on success)" | No automatic roll. Fix the two spells. |
| C11 | Skill's home attribute | SKILLS lists Focus and Toughness under Composure and nothing under Fortitude; index.html: "Tied to their governing attribute" | Every rule rolls Fortitude + Toughness and Resolve + Focus | Move Toughness and Stamina to Fortitude, Focus to Resolve. State pairs can change. |
| C12 | Focus vs Spellcasting Focus; Dodge vs Art of Dodge | Threshold uses "spellcasting focus skill"; concentration rolls "Focus + spellcasting ability"; resistance "Attribute+focus(skill)" | Arts list has "Art of Spellcasting Focus"; skills list has "Focus". Dodge is likewise both a skill and an art | Two traits for Focus with distinct names (rename the skill Concentration). One trait for Dodge: the art. |
| C13 | Threshold number | SPELL_MECHANICS: successes needed "equals the caster's points in their spellcasting focus skill" | Petrify "needing 4 successes", Separation 6, Thanatos 5, Entropy 5, Transmute Flesh 5, Norn's Cut 5, Age 5 | Printed number beats the default. Say so once; or use caster threshold with that number as a minimum. |
| C14 | Concentrate on many spells | CONCENTRATION_RULES: "as many spells simultaneously as you wish" | Prometheus Unchained grants as a permanent reward "they may concentrate on two spells simultaneously" | Decide the limit. The reward suggests one was intended; as printed the option does nothing. |
| C15 | Upkeep cost | Upkeep = spell level per turn | Shifting Step "Concentration, 1 pt/turn" (fits); drafts add +1 upkeep per 2 upcast points, website drops it; level 1 Mage Hand is Free yet would cost 1 a turn for 10 minutes | Level per round in combat; none outside. Free spells cost no upkeep. |
| C16 | Melee against short reach | RANGE_RULES: "Melee vs Short Range target: +2 DC (negated by shield)" | index.html:936 "gives them +1 DC on block. A shield negates this"; draft: +1 on block, and separately "Melee: +2 Dc" in ranged penalties | Two different draft rules were merged. Print: firing while engaged +2 DC; a Short weapon blocking a Long one +1 DC. |
| C17 | Direction of penalties on block | Fast Movement "+1 DC when blocking"; Short range "+1 DC on block" | Block has no roll of its own; it raises the attacker's DC. A blocker's +1 DC has nothing to apply to | Say 'your block value is 1 lower'. |
| C18 | Wound 5, Deep Stab | Table: "−1 DC to actions using affected body part" (a bonus). Draft calls it a "-1 DC penalty" | All neighbouring results use +1 DC as the penalty | +1 DC. |
| C19 | Two bleed timers | "a number of turns equal to your Fortitude" for any deep wound | Table 1-3: "in rounds equal to successes" | Table timer replaces the general one. |
| C20 | Feint | COMBAT_Actions prints Feint twice; the first carries the Concentration text | Second is the real rule: 1 AP attack roll, next attack gains half the successes as dice | Delete the first. |
| C21 | Feint cost and skill | Interact: "a quick Deception feint" at no AP | Feint (1 AP) uses an attack roll; draft Interact uses "a performance check" | 1 AP Feint. Remove the Interact version. |
| C22 | Bow attribute | index.html Weapons intro: "a bow uses both Strength and Composure" | Weapon table: Composure only, Strength as a prerequisite (draft notes: combination; draft table: Composure) | Table. Reword the intro. |
| C23 | Tiers per class | index.html Classes intro: "Each class has five tiers" | Source Weaver has 10, at odd levels | Reword the intro. |
| C24 | Safe ether | True Ether: "The only strain safe for permanent tool and device enchantments" | Aether focus: "No volatility. No side effects."; intro says consuming comes "with a crash" yet Aether has none | True Ether 'safest'. Intro: 'usually with a crash'. |
| C25 | Voidglass Legendary | "Unlimited spell points for 10 min" | "You have no spell point limit for 3 rounds" in the same line | 3 rounds. |
| C26 | Wrong material | index.html: wrong material "may deal no meaningful damage" | Material table gives only bonuses; only Specters are said to be unharmed | Bonuses only, plus Incorporeal. |
| C27 | Poison save | Confusion Mist "Intelligence vs DC 13" (draft identical) | Flanking caps at "maximum DC 10"; the attribute is Intellect | Rewrite as Resolve + Focus, DC 7. |
| C28 | Death's Whisper recipe | "All 4 Primary Bases + All 3 Enhancers" | Website and draft component lists have no categories. By order: Nightshade, Spider, Fungal, Mineral = bases; Acids, Herbs, Bone = enhancers (inferred) | Add a category column. |
| C29 | Purification and Vampire oil | Creature table: Blighted "Purification Oil", Vampires "Special" | Oil tables contain neither. Draft: Shambler recipe with Cursed Salt for Grave Moss; vampires have nothing anywhere | Print Purification Oil. Write a Vampire Oil or state silver only. |
| C30 | Shared ingredient names | Oils: "Distilled Spirits - alcohol preservative" | Poisons: "Distilled Alcohol" 3 gp | One name, one price. |
| C31 | Hit points | "0 hitpoints" (Blood Clot), "5 hp" (Verdant Titan), "1 hp" (Death Ward), "0 wounds", "death save" | The system has wound tracks and no hit points or death saves | Rewrite in wound terms. Titan with Fortitude 3: 3 shallow and 1 deep, or state it. |
| C32 | Raw casting | Website classes page: class built on it | No raw casting rule on the website; full draft procedure exists | Import the draft. |
| C33 | DM / GM; m / feet | Core uses GM and metres | 6 spells and ether text say DM; draft raw casting uses feet | GM, metres. |
| C34 | Level cap | Spell list shows levels 1-8 (SPELL_LEVEL_CAP 8) | 9 level 9 spells exist in the data and draft says 'level 1-9'; Weaver tables imply 9 | Author must decide if level 9 goes in the book. |

### Melee weapons, draft against website

Website columns for handedness and Rock/Paper/Scissor class are missing for every weapon. Bold marks a changed value.

| Weapon | Draft | Website | Keep |
|---|---|---|---|
| Dagger | dice 1, block 1, Agility, thrown, hidden | dice 1, block 1, **DC -1 to hit** added; 'one hand' and class dropped | Website, restore 'one-handed', Scissor |
| Spear | 1 / 1, one or two handed, Scissor | 1 / 1, range Long; handedness and class dropped | Website numbers; class should be Paper if range is Long |
| Greatsword | dice **4**, block **0**, +2 DC, two-handed, Rock | dice **3**, block **1**, range Short | Website dice; block 0 (draft Rock cannot parry) |
| Great Hammer | dice **4**, block 0 | dice **3**, block 0 | Website |
| Greataxe | dice **4**, block 0 | dice **3**, block 0 | Website |
| Glaive | dice 2, block **1**, two-handed, Paper | dice 2, block **0**, range Long | Website or author's call: at 0 it is strictly worse than a longsword on block |
| Rapier | dice 1, block 1, one-handed, Scissor | same dice, **DC -1** added, range **Long** | Website DC; range Short unless it should be Paper |
| Longsword | 2 / 2, one- or two-handed, Paper | 2 / 2, range '-' | Same; give it Short reach and a class |
| Halberd | 1 / 2, two-handed, Paper | 1 / 2, Long | Same; restore handedness |
| Shield | block 2, free block each round, blocks ranged | same | Same. Add: needs one hand |
| Parrying cloak | block 2, no attack, next attack DC -1 | merged row, block 2 | Split again |
| Parrying dagger | Agility, dice **0**, block **1**, Slight, Scissor | merged into the cloak: ability '-', block **2**; also listed under Art of Daggers | Split; block 1 |
| Rondell dagger | Str or Agi, 1 / 0, ignores armour on restrained, prone, paralysed, unconscious | **missing** | Restore; the GM's own session 24 item uses it |

**Ranged weapons:** all nine rows match on ability, dice, ranges and prerequisites. Heavy Crossbow and feature wording match. Draft names Sling 'Str', website 'Strength'. Draft also has ammunition recovery, missing on the website.

### Armour, draft against website (Slashing/Bludgeoning/Piercing)

The website adds an Art of Armor requirement of 1 to 4; the draft has none. Keep it, but say what happens below the requirement (proposed: +1 DC on physical rolls per missing point).

| Armour | Draft | Website | Keep |
|---|---|---|---|
| Padded Gambeson | 1/1/0 | 1/1/0 | none |
| Studded Leather | 1/0/1 | 1/0/1 | none |
| Linothorax | 0/1/1 | 0/1/1 | none |
| Chain Hauberk + Gambeson | **1/0/2** Loud(1) | **2/0/1** Loud(1) | Website: mail stops cuts better than thrusts |
| Scale / Lamellar | **2/1/1** Loud(1) | **1/1/2** Loud(1) | Website, so the three medium suits differ |
| Breastplate / Breastplate+Mail | **2/1/2** Loud(2), 'Breastplate' | **2/1/1** Loud(2), renamed | Website |
| Three-Quarters Plate | 2/2/1 **Loud** (no number) | 2/2/1 **Loud(2)** | Website |
| Full Plate | 2/1/2 **Loud(+1)** | 2/1/2 **Loud(2)** | Website |
| Field Plate + Mail | 3/2/2 **Encumber sum(+1), Loud(2)**, min Str 5 | 3/2/2 **Encumbersum, Loud(3)**, min str 5 | Website; the +1 was never explained |

### Spells, draft against website

Keep the website in every case.

| Spell | Draft | Website |
|---|---|---|
| Force Catapult | 2d10 | 3d10 |
| Vector Redirect | reduce 4 dice | reduce 5 dice |
| Concentrated UV | 5 dice + focus points; extra dice add Material time | 5d10; no focus dice, no extra time |
| Touch of Decay | 4 dice + focus points; +1 die per point | 4d10; +2d10 per 2 points |
| Animate Remains | 10 minutes, 1 point in attack | Concentration to 1 hour, no attack points stated |
| Flash Freeze | Concentration 1 min, threshold save for the slow | Instant, rider on reaction roll, ends next turn |
| Ensnaring Thicket | Agility + Dodge | Agility + Acrobatics |
| Weapon Shift, Chains, Guiding Wind | state 'against your spellcasting success threshold' | often drop that phrase |
| Weld, Melt, Evil Eye | present | absent |

**Oils and poisons:** recipes, effects, DCs and times match the drafts. The draft leaves Enhanced Demon Oil's DC blank; the website's 7 fits the pattern.

## 4. Missing rules

### Blocker (16)

**G1. Core roll: build a pool, roll d10s, count dice that meet the DC**
- Depends on it: Everything.
- Evidence of intent: index.html:924 only says 'roll dice from the relevant stat plus the skill modifier'. rules.js:270 'Each die that meets the DC is a success' (weapon path only). The default DC is never stated; most printed fixed checks (wound table, concentration, crash) use 6.
- Proposed default: Pool = attribute + skill or art, in d10s. Each die equal to or above the DC is a success. The DC is 6 unless a rule says otherwise. Modifiers never take a DC below 2 or above 10. A pool never drops below 1 die. Untrained: roll the attribute alone, and arcane, tool and Medicine-type checks may be refused by the GM.

**G2. Successes needed (difficulty ladder) and which knob the GM turns**
- Depends on it: All skill checks, traps, locks, social scenes, crafting.
- Evidence of intent: Printed checks mix both knobs: wound table gives a DC with no success count, spells give both ('DC 10, 5 successes'). GM notes write 'DC 6 / 7 / 8 / 9' with no count (Venom Refined quest).
- Proposed default: Two knobs. DC = how hostile the conditions are (6 normal, 7 hard, 8 severe, 9-10 extreme). Successes needed = how big the task is (1 simple, 2 standard, 3 demanding, 4 expert, 5+ exceptional). If a rule prints only a DC, it needs 1 success. If it prints only a success count, the DC is 6.

**G3. Character creation numbers**
- Depends on it: Every pool, wound tracks, weapon and armour prerequisites.
- Evidence of intent: None in the rules. Only class points ('3 points (1 bonus)') and '1 point in 2 schools'. Campaign stat blocks run 3-7 for people-sized foes; War Bow and Field Plate need Str 5; Wall of Force speaks of 'Strength 6 or higher'; Prometheus Unchained refers to a stat's 'cap'.
- Proposed default: PLACEHOLDER, ask the author for real sheets: every attribute starts at 2 (commoner), add 8 points, creation maximum 5, lifetime cap 8. 10 skill points, maximum 3 at creation, cap 5. 4 art points, maximum 2 at creation, cap 5.

**G4. Initiative, round and turn order**
- Depends on it: All fights; every '1 round' duration; summons; reactions owed 'next turn'.
- Evidence of intent: Used but never defined: Foresight 'advantage on any initiative roll', Corpse Tide 'initiative count', Barbarian 'add 1 die to your initiative rolls', Gunslinger 'always act in the first round regardless of result'. So it is a rolled pool that ranks people.
- Proposed default: At the start of a fight everyone rolls Wits + Agility, DC 6. Act from most successes to fewest; ties go to higher Wits, then roll off. Keep the order all fight. A round is about 6 seconds, one turn each. 'Until your next turn' ends as that turn starts.

**G5. Base movement and the distance unit**
- Depends on it: Movement, range, reach, area spells, flanking.
- Evidence of intent: 'move up to your full speed' (rules.js:66) with no speed anywhere. Bonuses are +3 m, +4 m, +5 m; Verdant Titan 5 m; N'yelthara 14 m. Drafts use 'square' (Paper reach) and '5 feet' (raw casting).
- Proposed default: Everything in metres. Speed = 6 + Agility metres per movement half action. One square = 2 m if a grid is used. Careful movement is half that. Convert every 'feet' and 'square'.

**G6. DC of the damage roll and whether to-hit modifiers carry over**
- Depends on it: Every weapon hit and damage spell.
- Evidence of intent: rules.js:272 builds the damage pool but gives no DC. Weapon features say 'to hit', suggesting the DC changes stop there.
- Proposed default: Damage dice are always rolled at DC 6. Flanking, range, cover, weapon and block modifiers change the to-hit DC only, unless a rule says 'damage DC'.

**G7. What armour numbers do, and each weapon's damage type**
- Depends on it: Armour table, 'ignores 1 armor', oils, brace order.
- Evidence of intent: The website prints Slashing/Bludgeoning/Piercing 0-3 but never says what the number does, and no weapon has a damage type in website or drafts. Closest: 'remove any remaining successes from any resistances you have' (rules.js:273); draft 'Armors can soak 1 less point of damage from Rock weapons'; stat block 'soak 3'.
- Proposed default: Soak: after Brace, remove successes equal to the armour's value for that damage type. Suggested types: dagger, rapier, spear, bows, crossbows, darts Piercing; greatsword, longsword, greataxe, glaive Slashing; great hammer, sling Bludgeoning; halberd Slashing or Piercing, chosen per attack. Armour does nothing against spells unless they list one of the three types.

**G8. Size of the wound tracks and what overflow does**
- Depends on it: Every fight, healing, Vital Surge, Prometheus.
- Evidence of intent: The website contradicts itself (see C1). All six campaign stat blocks agree on one formula: Fortitude 3/4/5/6/7 gives shallow 3/4/5/6/7 and deep 1/2/2/3/3; mental = Resolve. Vital Surge implies that shallow wounds over the maximum become deep wounds.
- Proposed default: Shallow slots = Fortitude. Deep slots = half Fortitude, rounded down, minimum 1. Mental slots = Resolve. When the shallow track is full, each further shallow wound becomes 1 deep wound instead; the marked shallow wounds stay.

**G9. Unconsciousness, dying and death**
- Depends on it: Every lost fight; Death Ward, Mass Restoration, Resurrection Pulse, Contingency, Fravashi, Disintegrate.
- Evidence of intent: Only 'If all deep wound slots fill and time passes again, you die'. Spells refer to '0 wounds', '0 shallow wounds', 'death saves', 'dying'; ether text says '0 hitpoints'. Fighter: 'your final deep wound (the one that would start your death countdown)'.
- Proposed default: When your last deep slot fills you fall unconscious and are dying: you die after Fortitude rounds unless one deep wound is stabilised. A further deep wound while the track is full kills outright. No death saves; replace that phrase. '0 wounds' means the last deep slot is filled. Unnamed foes simply drop.

**G10. Treating and stabilising a deep wound without magic**
- Depends on it: Deep wound timers, any party without a Vitalics caster.
- Evidence of intent: Text demands wounds be 'secured', 'treated', 'stabilized' but no action, pool, DC or tool is given. Stabilise spell calls itself 'the essential first skill of any battlefield medic'. Medicine exists as a skill.
- Proposed default: Treat Wound, 1 Action, touch: Intellect + Medicine, DC 6, 2 successes stabilises one deep wound (3 for table results 1-3). +1 DC on yourself, +1 DC without supplies. (Computed: 5 dice pass 81%, 3 dice 50%, 2 dice 25%.) Stabilised: timer and effect stop, slot stays filled.

**G11. Short rest, long rest, natural healing and spell point recovery**
- Depends on it: Every per-rest feature, casters, the pace of the campaign.
- Evidence of intent: Over a dozen features are 'per short/long rest'; no length or effect is given. No text says spell points ever come back. Rest Ritual: over 8 hours it lets deep wounds 'count as already stabilised for the purpose of natural recovery' and heals '1 additional shallow wound', so natural recovery exists and is slow.
- Proposed default: Short rest: 1 hour, at most 2 per day; recover 1 shallow wound and spell points equal to half your spellcasting level. Long rest: 8 hours, once per 24 hours; recover shallow wounds equal to half Fortitude (minimum 1), 1 mental wound and all spell points. If a deep wound is stabilised, roll Fortitude + Toughness, DC 6, 3 successes: one closes.

**G12. The casting roll: pool, DC, failure and lost points**
- Depends on it: All 153 spells.
- Evidence of intent: Every component lists successes needed; nothing says what is rolled or at what DC. Magical resistance uses 'spellcasting Attribute + focus(skill)'; ether cores lower the 'DC for individual components', so a DC exists.
- Proposed default: Per component: spellcasting attribute + Art of Spellcasting Focus, DC 6, needing the listed successes. Failure spends that component's actions; you may retry while the window is open. Pay the spell's points with the first component; they are lost only if the window closes.

**G13. Spellcasting attribute, spellcasting level, starting spells and the threshold number**
- Depends on it: All casters, spell points, all pass/fail spells.
- Evidence of intent: 'twice their spellcasting level' and 'spellcasting ability' are undefined; only 'Resolve ... for devotees' is given. Threshold is 'points in their spellcasting focus skill', so a new caster with 0 points has threshold 0. Weaver gains '1 point in 2 schools' with no list of what a school point buys.
- Proposed default: Intellect for Source Weavers and scholars, Resolve for devotees, each class names its own. Spellcasting level = levels in casting classes. A point in a school lets you learn spells of that school up to a level equal to the points. Start with 2 level 1 spells per school point plus its free spells. Threshold = Art of Spellcasting Focus, minimum 1.

**G14. Raw casting procedure**
- Depends on it: The whole Source Weaver class.
- Evidence of intent: Absent from the website; the class cannot act without it. Draft 'Source weaver.md' has it: Somatic only, declare intent, successes needed rise by 1 per spell point, DC usually 6, damage dice = points spent, minus 1 die per 5 ft of width or per extra target, minimum 1 half action, more actions give more rolls. Its 'I' sentence is cut off and no failure result is given.
- Proposed default: Print the draft procedure in metres: need successes equal to points spent, one full-pool roll per Action, half pool per half action, successes add up. Damage dice = points spent. On a failure the points are lost; if you rolled no successes at all, take 1 mental wound.

**G15. Conditions glossary**
- Depends on it: About 40 spells, poisons, grapples, prone, flanking.
- Evidence of intent: Used with no effect text: restrained, prone, blinded, deafened, stunned, paralysed, frightened, charmed, poisoned, exhausted, Distracted, invisible, hidden. Partial: Brace and Block banned while restrained; unconscious and paralysed take full deep wounds; Radiation subclass defines poisoned as '+1 DC to all rolls and 1 shallow wound at the start of each combat turn'.
- Proposed default: See the glossary in section 2. One short block each, all built from three tools: DC change, action loss, reaction loss.

**G16. How to run and build creatures**
- Depends on it: Any fight at all.
- Evidence of intent: The website has 14 creature types with weaknesses and no numbers. The campaign folder has a consistent stat block: 8 attributes, wounds, actions, attacks as damage dice, soak, passives (Venom Refined, nyalthara's domain).
- Proposed default: Adopt that stat block. Foe tiers: Minion (attributes 2-3, drops at its first deep wound), Standard (3-5), Elite (5-7, 2 Actions), Boss (6-9, 2 Actions + half action, named reactions). To-hit pool = attribute + 1/2/3/4 by tier. The blocks list damage dice but no to-hit art, so that must be added.

### Important (38)

**G17. Opposed checks and ties**
- Depends on it: Stealth, grapple, disarm, deception, Counterspell, Spell Mantle.
- Evidence of intent: Three methods exist: Disarming Strike sets the DC from the foe's points; Shield Bash is an 'opposed check'; Counterspell compares successes.
- Proposed default: Both roll their pools at DC 6; more successes wins, a tie keeps the current state. Against a passive target, successes needed = half its pool, rounded up. Rewrite Disarming Strike to use this.

**G18. Help and teamwork**
- Depends on it: Any group task.
- Evidence of intent: Help 'add your skill modifier to each d10' is defined but breaks the scale: 5 points turns every DC 6 die into a success. No action cost, no limit.
- Proposed default: Help costs a half action. The helper rolls at DC 6; the ally gains 1 extra die per success, maximum 3. One helper per check. Group checks: half the group, rounded up, must succeed.

**G19. Action point ledger and how much you may owe for reactions**
- Depends on it: Every reaction, multi-foe fights.
- Evidence of intent: 'AP' appears in names (0.5 AP, 1,5AP, ALL AP) but is never defined. 'Reaction cost reduces your next turn's available actions' with no floor or carry-over.
- Proposed default: 1 Action = 1 AP, half action = 0.5 AP, start 1.5 AP. You may owe at most your next turn's full AP; with none left you may only use 0 AP reactions. Unspent AP is lost. Reactions before your first turn also owe that turn.

**G20. When reactions are declared, and in what order they resolve**
- Depends on it: Dodge, Block, Brace, Riposte.
- Evidence of intent: The Combat Guide has the defender react after the to-hit roll, but Block raises the attacker's DC, which must happen before it.
- Proposed default: Order: declare attack; declare Dodge, Block or Riposte; roll to hit with final DC; subtract Dodge successes; at 0 the attack misses; roll damage; Brace; soak; wounds.

**G21. Dodge DC and whether one Dodge covers one attack or one attacker**
- Depends on it: Dodge economy, Alacrity, Evasion.
- Evidence of intent: 'for each individual creature attacking you' (website) against 'half of an action per attack' (draft). No DC given; Shifting Step lowers 'the DC for the dodge reaction'.
- Proposed default: One Dodge covers one attack. Agility + Art of Dodge, DC 6. The per-attacker reading makes extra attacks worthless against dodgers.

**G22. Surprise**
- Depends on it: Rogue tier 4-5, Fighter, Foresight, Thread Sight.
- Evidence of intent: Free Action: 'a surprise attack on an unaware creature'. Classes speak of 'the surprise round' and 'losing your turn'. 'Alert' is named and never printed.
- Proposed default: If one side is unaware (Stealth against Wits + Perception), each ambusher takes one free 1 AP action before initiative. Surprised targets cannot react and count as Distracted until their first turn.

**G23. Hide, stealth and being Distracted**
- Depends on it: The Rogue's main damage engine.
- Evidence of intent: 'Hide' is an action only because Cunning Step says it can be made cheaper. Distracted is only defined as a result of flanking.
- Proposed default: Hide, 1 Action, needs cover, shadow or no line of sight: Agility + Stealth against Wits + Perception of each observer. Attacking or casting ends it after the attack. Targets of hidden attackers are Distracted.

**G24. Disengage**
- Depends on it: Cunning Step, opportunity attacks.
- Evidence of intent: Named once. Careful movement already avoids opportunity attacks at no extra cost, so Disengage has no job.
- Proposed default: Disengage, 1 Action: for the rest of your turn your movement at full speed provokes no opportunity attack.

**G25. Rock, Paper and Scissor weapon classes**
- Depends on it: Riposte, Heavy, Precision attacks and block rules.
- Evidence of intent: Website uses the terms in 3 action entries but never assigns or explains them. The draft weapon table and text do both.
- Proposed default: Restore the draft's class column and the three paragraphs. State one matchup rule: when two melee weapons meet, the winner attacks at -1 DC and the loser at +1 DC.

**G26. Reach, engagement and melee range words**
- Depends on it: Opportunity attacks, flanking, Paper weapons, 'Short/Long' column.
- Evidence of intent: Melee table says Short or Long with no distance; Longsword is '-'. Draft: Paper reaches 'an additional square' and forces a dodge to close.
- Proposed default: Short = 1.5 m, Long = 3 m. You are engaged with any foe whose reach covers you. Entering a Paper wielder's reach: Agility + Dodge needing successes equal to their art (maximum 3) or they may make an opportunity attack.

**G27. What '+1 damage', '-2 to all rolls' and '+1 success' mean**
- Depends on it: All oils, materials, poisons, Internal Bleeding.
- Evidence of intent: Oils list '+1 damage' and '+1 success' side by side as different things. Silver gives '+1 damage die'.
- Proposed default: +1 damage = 1 automatic success added after a damage roll, before Brace and soak. +1 success = to-hit success, only if the roll already has 1. '-2 to rolls' = 2 fewer dice.

**G28. Slight attacks, dual wielding and rounding**
- Depends on it: Daggers, off-hand, opportunity attacks.
- Evidence of intent: Slight = 'half as many dice on the to hit', no rounding. Dual wielding only in draft, paid with a 'bonus action' that no longer exists.
- Proposed default: Always round down, minimum 1. With two one-handed weapons, after an attack you may make a Slight attack with the other for 0.5 AP, once per turn.

**G29. Two clocks on the same deep wound**
- Depends on it: Every deep wound.
- Evidence of intent: General rule: a new deep wound after Fortitude turns. Table results 1-3: after rounds equal to a roll, 'All actions +2 DC'. Zero successes is not covered.
- Proposed default: Table results 1-3 use only their rolled timer (minimum 1 round); results 4-9 do not bleed out. This keeps lethality on 30% of rolls. Alternatively keep Fortitude rounds for 4-6.

**G30. One table roll per hit or per deep wound, and hit location**
- Depends on it: Wound table, 'limb', 'near the same location'.
- Evidence of intent: Header: 'Roll d10 when receiving a deep wound'. Several effects need a body part.
- Proposed default: Roll once per hit however many deep wounds it causes; stack only on separate hits. The GM names the location from the fiction, or rolls d10: 1 head, 2-5 torso, 6-7 arms, 8-10 legs.

**G31. Applying and recovering mental wounds**
- Depends on it: Psychic spells, ether crash, Beast Metal.
- Evidence of intent: Combat Guide halves all remaining successes; the wound rules say there are no shallow mental wounds. 'easier to recover from in combat' has no method. 'brain-dead' at full.
- Proposed default: Divide mental successes by 2, rounded up; each is 1 mental wound. Recover: ally spends 1 Action, Presence + Insight, DC 6, 3 successes, heals 1, once per fight per target. Full track = unconscious and lost until magic or a long treatment.

**G32. Long rituals against the one-round lock**
- Depends on it: Spells with 3-6 Actions per component.
- Evidence of intent: Locked parts last 1 round and then the points are lost, yet 'Bone Army' parts take 2 Actions and rituals 4-6 with 1.5 AP a turn.
- Proposed default: A component that needs more AP than you have may be continued on later turns; while you keep spending all AP on it the window stays open. Spells totalling 6 or more Actions are rituals: not castable in combat unless stated.

**G33. Contested spell rolls and 'your threshold' as a roll**
- Depends on it: Counterspell, Remove Curse, Spellbreaker, Bulwark, Disintegrate.
- Evidence of intent: Counterspell rolls focus points only; Spellbreaker is 'a contested roll against the original caster's threshold', but threshold is a fixed number.
- Proposed default: Contested spell roll: both roll spellcasting attribute + Art of Spellcasting Focus, DC 6. 'Against the threshold' means reach the caster's threshold in successes, at DC 6.

**G34. Riders on 'fewer than 3 successes on their reaction roll'**
- Depends on it: 8 spells (Shockwave, Wither, Cone of Cold and others).
- Evidence of intent: A target that takes no reaction rolls nothing; a Block only adds successes; unclear if they suffer the rider.
- Proposed default: No reaction counts as 0 successes, so the rider applies. Count Brace, Psyche or Dodge successes plus Block value.

**G35. Learning spells is close to impossible at level 3 and impossible at level 5 up**
- Depends on it: Scroll economy, casters.
- Evidence of intent: Arcana DC 6 + level needs level squared successes. Level 4: DC 10, 16 successes. Level 5: DC 11, impossible. Computed: 10 dice learn a level 3 spell 0% to 5 places.
- Proposed default: DC 6 (+1 per 3 spell levels), successes needed = level x 3, added up over 1 hour attempts, maximum attempts = Intellect per week.

**G36. Magical resistance by spell points**
- Depends on it: Mage duels.
- Evidence of intent: Defined but gives no action cost, no DC and no word for pass/fail spells.
- Proposed default: 0.5 AP reaction. Pay the points the caster paid. Attribute + Focus, DC 6; each success removes one damage success or adds one to your threshold save.

**G37. Advancement pace**
- Depends on it: All class tables.
- Evidence of intent: Tables run to level 18-19 with no way to gain a level.
- Proposed default: Milestone: a level after each major story step, about 3-4 sessions.

**G38. Buying skills and arts between levels**
- Depends on it: Everything past creation.
- Evidence of intent: Draft only: proficiency costs 2 x the new level (2, 4, 6...) from points granted in downtime. Class tables: 'proficiency in 2 weapons', read '+1' in Barbarian draft.
- Proposed default: Keep the draft cost. Grant 4 proficiency points per level and 1-4 per downtime. 'Proficiency in a weapon' = +1 point in its art, maximum 5.

**G39. Feats**
- Depends on it: Every martial progression table.
- Evidence of intent: 'one feat' at levels 2, 6, 10, 14, 18; no feat exists in any source except the name 'Alert'.
- Proposed default: Until a list exists: a feat = 3 proficiency points or one extra class skill point. Write 10-15 feats later, including Alert.

**G40. Crafting check: pool, tools, failure, batch size**
- Depends on it: Oils, poisons.
- Evidence of intent: DC and successes are given, never the pool, tool, yield or failure result.
- Proposed default: Intellect + Art of Tools (matching kit), listed DC and successes. Success makes 1 dose. Failure by 1 keeps the components; worse ruins the cheapest one; no successes on a poison exposes the crafter.

**G41. Applying oils and poisons**
- Depends on it: Weapon use, Rogue tier 2.
- Evidence of intent: 'can apply as half action' implies a slower norm. 'Duration 3 attacks' is unclear on misses.
- Proposed default: 1 Action per weapon or 5 missiles; half action with Poison Handling. One coating per weapon. Each hit uses 1 charge; a coating dries after 1 hour.

**G42. Poison delivery, resisting it, and stacking**
- Depends on it: All poisons.
- Evidence of intent: '1 poison damage/turn' has no save. Confusion Mist uses a D20 relic: 'Intelligence vs DC 13'.
- Proposed default: Needs at least 1 wound dealt. Target rolls Fortitude + Toughness, DC 6, successes needed = tier; success means only the first turn applies. Damage is automatic successes, ignores soak, may be Braced. Same poison refreshes, does not stack. Confusion Mist: Resolve + Focus, DC 7, 2 successes.

**G43. Money, prices, availability and starting gear**
- Depends on it: Buying gear, oils, repairs.
- Evidence of intent: Only 11 poison components have prices, in gp. No weapon, armour, oil component or ether core has one.
- Proposed default: Common labourer earns 1 gp a day. Weapon 10-50, light armour 30, medium 150, heavy 600-1500, basic oil parts 10-40, doses x2 components. Start: one weapon, light armour, one kit, 50 gp.

**G44. Exhaustion and Exert**
- Depends on it: Vital Surge, Knit the Whole, Resurrection Pulse; Defensive Stance.
- Evidence of intent: Defensive Stance says 'unless they exert themselves', never explained. Fighter's Action Surge gives the shape: an extra action, then Fortitude + Toughness DC 6, 2 successes, or 1 mental wound.
- Proposed default: Exert, once per turn: gain 0.5 AP, then Fortitude + Toughness, DC 6, 2 successes, or gain 1 exhaustion. Exhaustion 1: +1 DC to physical rolls; 2: +1 DC to all and half speed; 3: lose the half action; 4: unconscious. A long rest removes 1.

**G45. Unarmed attacks, grappling, shoving, disarming**
- Depends on it: Grappling skill, restrained, Biomorphic Adaptation.
- Evidence of intent: Grappling is a skill with no rule. Fighter: shove is an opposed Strength + Athletics; grapple makes the target Restrained and costs a half action a turn. Beast Metal: unarmed base 1d10.
- Proposed default: Unarmed: Strength or Agility + Grappling, 0 weapon dice, Bludgeoning, Scissor. Grapple, 1 AP, opposed Strength + Grappling against Strength or Agility + Grappling; costs 0.5 AP a turn to hold. Shove or trip: same roll, 2 m or prone. Disarm +1 DC.

**G46. Interact list, held and readied actions**
- Depends on it: Every turn.
- Evidence of intent: Interact covers drawing and 'a base skill check', once a turn. No way to wait for a trigger, though the Tarotist mentions a 'readied action'.
- Proposed default: One Interact a turn: draw, stow, open, drink, or one quick check at half pool. Ready: spend the AP now, name a trigger, act on it before your next turn. Delay: move down the order.

**G47. Flanking, Distracted and helpers' geometry**
- Depends on it: Sneak attack.
- Evidence of intent: Two enemies 'in direct melee' is enough. No opposite-sides rule, no size limit.
- Proposed default: Keep it: any 2 engaged enemies. Distracted: +1 DC to Perception and concentration, and Sneak Attack applies.

**G48. Incorporeal, resistance, immunity, vulnerability**
- Depends on it: Specters, oils, materials, Armour of Heaven.
- Evidence of intent: Used in oils and materials; index adds 'may deal no meaningful damage'. No values.
- Proposed default: Resistance: halve successes after Brace, rounded down. Immunity: none apply. Vulnerability: +2 damage. Incorporeal: immune to anything but silver, Specter Oil and spells.

**G49. Advantage and rerolls**
- Depends on it: Foresight, Lay on Hands, concentration example.
- Evidence of intent: Rules say advantage 'would reduce the effective DC'; Barbarian lists 'Advantage ... DC lowered by 1' as two things.
- Proposed default: Delete the word. Print '-1 DC'. A reroll replaces the whole roll and the second result stands.

**G50. Critical hits**
- Depends on it: Boron-Lattice, Soulgold.
- Evidence of intent: 'permanently on critical hits' with no definition. Drafts mention 'critical failures' and dice that 'explode on a 9 or 10', only as special powers.
- Proposed default: Critical hit: 5 or more to-hit successes left after reactions; add 1 weapon die. No general botch. Exploding dice only where a rule says so.

**G51. Cover levels, moving target, firing in melee**
- Depends on it: Ranged combat.
- Evidence of intent: 'per level of cover (partial, full, etc.)' with no list. Draft has a bare 'Melee: +2 Dc' line.
- Proposed default: Partial +1, half +2, near-full +3, full: cannot be targeted. Firing while engaged: +2 DC and it provokes an opportunity attack. Moving target: only if it used Fast Movement.

**G52. Ammunition, one- and two-handed use, loading**
- Depends on it: All weapons.
- Evidence of intent: Draft: arrows recovered on hits 50% of the time; handedness in the draft weapon table was dropped on the website, so a greatsword with a shield is legal.
- Proposed default: Restore handedness. Two-handed weapons cannot be used with a shield. Track ammunition in tens; recover half after a fight.

**G53. Building fair encounters and awarding treasure**
- Depends on it: GM side of a printed book.
- Evidence of intent: None.
- Proposed default: Budget per hero: Minion 0.5, Standard 1, Elite 2, Boss 4; normal fight = number of heroes, deadly = double. Warn that outnumbering is far stronger than in most games because each reaction costs AP.

**G54. Focus, Toughness and Dodge: which skill, which attribute**
- Depends on it: Concentration, saves, stabilising, casting.
- Evidence of intent: See C10 and C11. The website names a skill Focus and an Art of Spellcasting Focus; a skill Dodge and an Art of Dodge.
- Proposed default: Print a named-roll table: Endure = Fortitude + Toughness; Hold Mind = Resolve + Focus; Evade = Agility + Acrobatics; Dodge = Agility + Art of Dodge; Cast = casting attribute + Art of Spellcasting Focus; Concentrate = casting attribute + Focus. Delete the Dodge skill.

### Nice to have (13)

**G55. Overland travel, camping, foraging**
- Depends on it: Hunts outside the city.
- Evidence of intent: Only spells touch it: Ritual of Safe Passage, Guiding Wind, Warmth, Purify Food.
- Proposed default: Day = 8 hours, 30 km on road, half in wilds. One navigator (Wits + Tracking), one scout, one forager per day; failure costs a half day, supplies or an encounter.

**G56. Falling, drowning, fire, cold, traps**
- Depends on it: Exploration.
- Evidence of intent: Anti-gravity Field: 'fall damage (2d10 per 5m fallen)'. Feather Fall and Safe Passage assume fall damage exists.
- Proposed default: Fall: 2d10 successes per 5 m, Bludgeoning, Brace allowed, no soak. Fire 2d10 a round. Breath: Fortitude rounds, then 1 deep a round.

**G57. Jumping, climbing, swimming, sprinting, difficult terrain**
- Depends on it: Climbing skill, Encumbersome, Ghost Walk.
- Evidence of intent: 'movement is quartered' for heavy armour implies normal difficult terrain is halved. 'sprints' appear only in that line.
- Proposed default: Difficult terrain halves speed. Climb and swim at half, check only under pressure. Sprint: Strength + Athletics, +2 m per success.

**G58. Light, darkness and darkvision**
- Depends on it: Eclipse, Veil of Non-Being, Warm Flicker.
- Evidence of intent: 'Darkvision is suppressed', 'dim light', 'daylight penalties'; no rules, no race list.
- Proposed default: Dim light +1 DC to sight checks and ranged attacks, darkness = blinded beyond touch. Darkvision treats darkness as dim.

**G59. Finding, harvesting and pricing monster parts**
- Depends on it: Oils.
- Evidence of intent: Quest notes: Medicine + Investigation, DC 6-9 by grade, failure lowers the grade.
- Proposed default: Adopt that. One creature gives 1 dose per harvest, Elite 2, Boss 3.

**G60. Ether core and focus handling**
- Depends on it: Ether chapter.
- Evidence of intent: 'craftsman to insert'; no price, action to consume, or misfire table ('the dm rolls on his table').
- Proposed default: Consume = 1 Interact. Infusion 1 day, fee = core price. Print a d10 misfire table.

**G61. Summoned and animated creatures' numbers**
- Depends on it: Animate Remains, Corpse Tide, Bone Army, Verdant Titan.
- Evidence of intent: 'Stats/2'; Titan has '5 hp'; draft gives servants '1 point in attack'.
- Proposed default: Half attributes rounded down, minimum 1; pool = attribute + 1; drops at its first deep wound; group servants attack as one roll, +1 die per extra body.

**G62. Object and structure durability**
- Depends on it: Structures 'take double wounds', Sprout Pulse, World Tree.
- Evidence of intent: Sprout Pulse holds 7 wounds; Tree 10 shallow, 8 deep, soak 5.
- Proposed default: Door 4 wounds soak 1, wooden wall 8 soak 2, stone wall 15 soak 4; objects do not halve successes.

**G63. Creature size**
- Depends on it: Unmaking 'Huge', Eye of the Storm 'Medium or smaller', Alarm, Paper.
- Evidence of intent: Names used, no list.
- Proposed default: Small, Medium, Large, Huge, Colossal. Two steps bigger cannot be grappled or shoved.

**G64. Downtime**
- Depends on it: Proficiency points, crafting, healing.
- Evidence of intent: Draft: 'When taking downtime I as a dm will tell you how many points you can gain'.
- Proposed default: Per week pick one: train, craft, heal (closes one stabilised deep wound), work, investigate.

**G65. Social scenes, contacts, languages**
- Depends on it: Presence skills, Thieves Cant.
- Evidence of intent: Draft list: Status, Contacts, Blackmail, Resources, Hideout. Quest: 'DC 6 Presence + Persuasion'.
- Proposed default: Opposed Presence roll against Resolve + Insight; attitude moves one step per success beyond a tie.

**G66. Carrying capacity**
- Depends on it: Gear, Force Catapult weights.
- Evidence of intent: None.
- Proposed default: Items equal to 5 + Strength x 2; over that, half speed.

**G67. Sickness, curses, addiction clocks**
- Depends on it: Cure Affliction, Remove Curse, Blood Hunger.
- Evidence of intent: Voidglass and Blood Clot give partial clocks; 'successes needed rises with repeated use' has no number.
- Proposed default: One clock template: trigger, daily check (Fortitude + Toughness or Resolve + Focus), stages 1-4, cure. Rising need = +1 per use, resets after a clean week.

## 5. Questions only the author can answer

- What do real player sheets show for starting attributes, skills and arts? G3 is a placeholder.
- Is movement paid for with a half action, or free once per turn (C3)?
- Is concentration unlimited, or one spell (C14)?
- Does a Dodge cover one attack or one attacker (C6)?
- How do players at the table treat wounds and recover spell points today?
- Are the drops to 3 weapon dice, the glaive's block 0 and the dagger's -1 DC deliberate rebalances?
- Do level 9 spells go in the book (C34)?
- Should exotic materials (Beast Metal, Orichalcum, Cetus Hide, Soulgold, Jormungandr bone) go in? They are draft only and rely on undefined terms.
