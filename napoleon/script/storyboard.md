# Napoleon Bonaparte: Storyboard v2 (DRAFT, awaiting approval)

Companion to `script.md`. Scene times come from `timings.json`, which was measured by narrating the approved text with Kokoro `bm_george` (total 5:13.2). Narration text lives in `narration.json`.

**What changed since v1:** new Scene 9 (balanced section on slavery, press control and political opposition); the Civil Code moved from the Consulate scene into the Emperor scene so the order is chronological (March 1804, then the coronation); the Legacy scene now reflects both sides; English subtitles added; sound plan reworked around synthesized ambience plus music you supply. Scenes are renumbered 1 to 15.

---

## 0. Style bible: "Candlelit Cut-Paper"

One look for all 15 scenes, extending the 10-second test.

**Look**
- Flat vector shapes in 4 to 5 depth layers (far sky, far land, mid, near, foreground) moved at different speeds for parallax.
- Fixed paper-grain overlay and a dark vignette on every scene (a static texture, no random flicker, so renders are repeatable).
- Warm ember and candle light. Shadows are deep plum, never pure black.
- All artwork is original SVG/HTML drawn for this project. No copied paintings or photographs.
- Output: 1920x1080, 30 fps, H.264 MP4.

**Palette**

| Token | Hex | Use |
|---|---|---|
| Ink | `#140d0a` | ground, deepest shadow |
| Plum | `#3a1d2a` | mid shadows, hills |
| Ember | `#d9743a` | sunsets, fire, muzzle flash |
| Gold | `#d9a441` | rules, maps, crowns, highlights |
| Parchment | `#f3e6c8` | text, map paper |
| Tricolour accents | `#2f4f9e` blue, `#e8e0d0` white, `#b8312f` red | French flags and uniforms only, used sparingly |
| Slate | `#5b6b7a` | cold scenes (Russia, Saint Helena) |

**Typography:** Cardo (regular and italic, already vendored). Wide-tracked small caps for kickers, large serif for titles, italic for subtitles. Lower-third captions use a gold rule, place name and gold year, as in the test.

**Recurring devices**
1. **Year ticker:** a thin gold line along the very bottom edge with a year marker that advances from 1769 to 1821.
2. **Parchment map inserts:** gold line-drawn routes on parchment for Italy, Egypt, Saint-Domingue and Russia, all in one style.
3. **Lower-third captions** for every named place and date.
4. **Napoleon silhouette:** a faceless figure with one consistent anatomy and a hand-in-waistcoat pose. He is recognised by costume and posture, never by a drawn face.

| Scenes | Costume |
|---|---|
| 1, 10 | Emperor: ermine-trimmed robe, laurel crown |
| 2 | Cadet coat |
| 3 to 7 | Officer coat with tricolour sash, bicorne hat |
| 8, 9 | Embroidered red consular coat |
| 11, 12, 13 | Plain grey greatcoat, bicorne |
| 14 | Plain dark coat, no hat |

5. **Crowds and armies** are repeating blocks of identical small silhouettes, never individual faces.
6. **Colour as storytelling:** warm gold and ember through the rise and power (scenes 1 to 8). **Scene 9 desaturates to ink on parchment** with a single ember accent, so the film visibly pauses to look at the cost of power. Warmth returns for the Austerlitz peak (scene 10), then cools to slate for Russia, the fall and exile (scenes 11 to 14). Warmth returns for the legacy dawn (scene 15).

**Motion language**
- Slow push-ins, lateral tracks and parallax drifts. At most one primary camera move per scene.
- No fast cuts. Transitions are ember dissolves, smoke wipes, and a page-turn wipe at act boundaries.
- Battle shake is controlled and deterministic.
- All motion is GSAP timelines, so it is seekable and renders identically every time.

**Handling of sensitive content (Scene 9)**
- No depiction of enslaved people suffering. The scene is told through documents, ships, maps, a ledger and abstract motion.
- Text on screen states facts plainly and carries dates.
- Tone is quiet and serious: sparse sound, no music melody, no dramatic flourishes.

---

## 1. English subtitles (built and checked)

Files: `napoleon/script/subtitles.srt`, `subtitles.vtt` and `subtitles.json`, made by `tools/subtitles.py`.

- **Content:** exactly the narration text from `narration.json`, so subtitles and voice cannot diverge. Spoken numbers are shown as numerals ("seventeen ninety-nine" becomes "1799", "the fifth of May" becomes "5 May").
- **Result:** 82 cues. Median reading speed 14.9 characters per second, maximum 17.7. Shortest cue 1.4 s, longest 5.8 s. No overlaps, no line over 42 characters, at most 2 lines per cue. Line breaks avoid splitting names ("Bank of France"), dates ("15 August, 1769") and avoid ending a line on words like "the" or "of". Every line was read through by me.
- **How the timing was found:** Whisper `base.en` is installed and transcribes the narration accurately, but this model build gives no word-level timestamps. So the timing comes from the narration audio itself: real pauses are detected in each scene's audio and matched to the script's phrase boundaries, and words inside a phrase are spread by length. Cue starts and ends are accurate to roughly a tenth of a second. Per-word highlighting (karaoke style) would not be reliable, and the film does not use it.
- **Check:** Whisper re-transcribed the audio slice of every one of the 82 cues. 78 matched the subtitle text at 80% or better. The other 4 are Whisper mishearing names or homophones ("Ajaccio" heard as "a Jaxxio", "Les Invalides" as "less invalid", "Consul" as "counsel", "autocrat" with a hyphen), not timing errors.
- **One approximation:** after "Elsewhere," in Scene 9 the narrator makes no audible pause, so that one phrase boundary is interpolated. It sits inside a single cue, so nothing on screen is affected.
- **Layout on screen:** centred at the bottom, Cardo regular about 44 px, parchment text on a soft dark plate (about 55% opacity). Lower-third captions sit higher (about 190 px from the bottom) and subtitles at about 64 px, so they never overlap. The year ticker stays on the bottom edge.
- **Delivery:** burned into the main MP4, plus the separate `.srt` and `.vtt` files for reuse or translation.
- **If the narration text or voice changes:** run `tools/narrate.py`, then `tools/build_timings.py`, then `tools/subtitles.py`.

---

## 2. Audio plan

**Voice: `bm_george` (LOCKED, chosen by you).** Compared against `bm_lewis` and `am_michael` on the same paragraph. Pronunciation test still to run on the final text (Ajaccio, Joséphine, Marengo, Austerlitz, Les Invalides, Pratzen); respelling goes in the TTS text only, never the subtitles.

**Music:** cinematic orchestral, supplied by you (royalty-free). I cannot generate orchestral music here. Until then, the render uses a quiet synthesized drone as a clearly marked temporary bed. Cue plan, so you can choose or commission tracks:

| Cue | Scenes | Character |
|---|---|---|
| A: Opening | 1 | Sustained strings, distant choir, a held silence before the title |
| B: Rise theme (major) | 2 to 8, peaks in 5 and 10 | Brass and strings, building from pastoral to triumphant |
| C: The Other Ledger | 9 | No melody: low sustained strings, a clock tick, sparse and uneasy |
| D: Fanfare | 10 | Full statement of the theme at the Austerlitz peak |
| E: Theme in minor | 11 to 13 | Slow, cold, timpani; fades to silence at Waterloo's end |
| F: Solo cello | 14 | Quiet cello and piano, a final low bell |
| G: Resolution | 15 | Solemn brass chorale resolving to a major tonic and a long fade |

Level: music about 12 dB under the voice, ducked further during on-screen numbers.

**Synthesized ambience and effects (made here with FFmpeg).** I confirmed FFmpeg can generate noise and tones in this environment. What is realistic, by quality:

| Quality | Sounds |
|---|---|
| Good | wind, sea and waves, rain, fire crackle, low drones, bells, cannon boom, drum hits and rolls, clock tick, quill scratch, paper turns, stamp thumps |
| Rough | musket volleys, boots and marching, horses, crowd murmur, wood creaks |
| Not feasible | orchestral music, choir, convincing voices or shouting crowds |

Where a sound is rough, the plan uses a simpler cue (for example one cannon boom instead of a crowd). Real sound-effect files you supply will replace any synthesized one.

---

## 3. Scene cards

Format: **Narration** is the exact script text. All times are from `timings.json`.

### Scene 1: The Crown (0:00.0 - 0:20.7), Hook
- **Narration:** December second, eighteen oh-four. Inside Notre-Dame, a man takes a crown, and places it on his own head. Nearly twenty years earlier, he was a sixteen-year-old artillery officer from a small island. This is the story of Napoleon Bonaparte.
- **Timing note:** narration starts at 2.0 s after a short silent open.
- **Visuals:** Opens on black. A candle flare reveals the nave of Notre-Dame in cut-paper layers: tall Gothic arches, shafts of gold light, rows of crowd silhouettes. A robed figure stands on the altar steps. At "small island" the image dissolves to a dusk Corsican coastline with one tiny cadet silhouette on the shore. Title card ("A Documentary / NAPOLEON BONAPARTE / The Rise of an Emperor") over the coast from 0:16.0, as the last sentence begins.
- **Characters and action:** Napoleon (emperor robe) lifts a golden circlet from an altar cushion, raises it, lowers it onto his own head. A seated Pope silhouette stays still. Crowd rows sway slightly.
- **Camera:** Slow push-in from wide nave to medium shot of the crowning, then a pull-back from the crown glint to the small island.
- **Background and transition:** Nave in warm gold, then dusk sea in plum and ember. Ember flare into scene 2.
- **Sound and music:** Cue A. Low string drone, distant choir hum (music), a soft bell as the crown lands (synth), a held silence before the title, then a low timpani heartbeat (synth).
- **On-screen text:** "Notre-Dame, Paris, 2 December 1804". Ticker at 1804.

### Scene 2: An Island Boy (0:20.7 - 0:40.3)
- **Narration:** He was born on the fifteenth of August, seventeen sixty-nine, in Ajaccio, Corsica, just as the island came under French rule. Sent to military schools in France, he graduated in seventeen eighty-five, ranked forty-second of fifty-eight, and joined the artillery.
- **Visuals:** Parchment map of the western Mediterranean, a gold ring pulses around Ajaccio. Dissolve to pastel harbour houses at dawn. A stone military-school facade with arched windows. A ledger page where ink writes "42 / 58". Final frame: a young officer beside a cannon.
- **Characters and action:** A boy in a cadet coat walks through a school gate. A quill writes the ranking. The young officer salutes beside a cannon.
- **Camera:** Map pan, a tilt up the school facade, then a slow push toward the officer.
- **Background and transition:** Dawn lilac warming to gold. Page-turn wipe into scene 3 (act boundary).
- **Sound and music:** Cue B begins softly (solo cello and plucked strings). Gulls, school bell, quill scratch (synth).
- **On-screen text:** "Ajaccio, Corsica, 15 August 1769" and "Paris, 1785". Ticker runs 1769 to 1785.

### Scene 3: Toulon (0:40.3 - 1:03.6)
- **Narration:** Then the Revolution changed everything. In August seventeen ninety-three, royalists handed the port of Toulon to the British fleet. Captain Bonaparte, commanding the artillery, targeted the hill forts above the harbor. The assault began at midnight on the sixteenth of December. Two days later, Toulon fell, and at twenty-four, he was a general.
- **Visuals:** Night harbour: lantern-lit British ship silhouettes, a hill fort against the stars, artillery batteries on the slope. Midnight assault with muzzle flashes and climbing infantry columns. Dawn: a tricolour rises over the fort and ships leave. A brief insert of a general's sash and epaulette.
- **Characters and action:** Captain Bonaparte (officer coat) points at the fort and directs gun crews. Gunners ram, load and fire in sequence. Infantry climbs the slope. The flag rises.
- **Camera:** Wide on the harbour, a lateral track along the battery line, a push toward the fort during the assault with a controlled shake on each gun, then a crane up into the dawn.
- **Background and transition:** Night indigo to dawn ember. Smoke wipe to scene 4.
- **Sound and music:** Cue B with war drums (synth drum hits), cannon booms on the beat (synth), fire crackle, strings rising at dawn.
- **On-screen text:** "Toulon, August 1793" then "Toulon, December 1793" and "Brigadier General, aged 24".

### Scene 4: Whiff of Grapeshot (1:03.6 - 1:18.4)
- **Narration:** In October seventeen ninety-five, royalists marched on the government in Paris. Bonaparte, summoned by Paul Barras, met them with cannon fire. His reward was command of the army in Italy.
- **Visuals:** A narrow Paris street at dusk beside the Tuileries. Rows of crowd silhouettes advance. A line of cannon in the foreground. A flash, smoke fills the frame and clears to an empty street with scattered hats. No gore.
- **Characters and action:** Napoleon on horseback beside the guns. The crowd advances, the crew lights the fuse, one blast, Napoleon turns away. A Barras silhouette gestures from a balcony.
- **Camera:** Low angle behind the cannon looking down the street, a hold, a push into the smoke, then a slow pull-back over the empty street.
- **Background and transition:** Dusk plum with an ember rim. Smoke dissolves into the parchment map of Italy.
- **Sound and music:** Crowd murmur (rough), a snare roll (synth), one cannon blast (synth), ringing silence, wind.
- **On-screen text:** "Paris, 5 October 1795 (13 Vendémiaire)".

### Scene 5: Italy (1:18.4 - 1:39.0)
- **Narration:** In March seventeen ninety-six, aged twenty-six, he took over an underfunded, demoralized army, and married Joséphine days before leaving. Within two years, victories at Lodi, Arcole and Rivoli helped force Austria to sign the Treaty of Campo Formio. France had a new hero.
- **Visuals:** Parchment map of northern Italy, a gold route line running Nice, Montenotte, Lodi, Arcole, Rivoli, Mantua, Campo Formio. Small scene windows open along the route: a column crossing the Lodi bridge, an alpine plateau at Rivoli, a victory banner.
- **Characters and action:** A Joséphine silhouette waves from a coach (brief and tasteful). Napoleon (officer coat) rides at the head of a column. A bridge charge plays in miniature.
- **Camera:** Top-down map with a moving route line, dipping into each battle window, then pulling back to the full map.
- **Background and transition:** Parchment with ember highlights. The map folds into the next map.
- **Sound and music:** Cue B, first full statement of the theme in brass. Fife and drum feel from synthesized drums only.
- **On-screen text:** Montenotte 12 April 1796, Lodi 10 May 1796, Arcole 15-17 November 1796, Rivoli 14 January 1797, Campo Formio 17 October 1797. Also "Paris, 9 March 1796" at the marriage.

### Scene 6: Egypt (1:39.0 - 2:00.7)
- **Narration:** In seventeen ninety-eight, he led forty thousand men to Egypt. At the Pyramids, his squares broke the charge of the Mamluk cavalry. But eleven days later, Nelson destroyed the French fleet at the Nile, stranding the army. In seventeen ninety-nine, Bonaparte slipped past the British navy and sailed home.
- **Visuals:** Mediterranean map with a fleet route from Toulon to Alexandria. Desert at the Pyramids: infantry squares as hollow rectangles of tiny soldiers, Mamluk cavalry as swirling ochre shapes. Night at Aboukir Bay: British ships with cannon flashes, a French flagship glowing ember. Final: one frigate slipping past dark ships under the moon.
- **Characters and action:** Napoleon watches from a rise. Squares hold, cavalry waves break against them. At the end he stands at the frigate's stern.
- **Camera:** Map pan, wide lateral desert track, a locked frame as cavalry breaks against the squares, a pan across the harbour, then a slow dolly-out on the tiny frigate.
- **Background and transition:** Ochre desert day, then midnight blue sea. Fade through dark to scene 7.
- **Sound and music:** Desert wind (synth), frame-drum pulse (synth), distant cannon rumble (synth), creaking rigging (rough), then near silence.
- **On-screen text:** "Battle of the Pyramids, 21 July 1798" and "Battle of the Nile, 1-3 August 1798".

### Scene 7: Brumaire (2:00.7 - 2:20.5)
- **Narration:** The Directory was failing. On the ninth of November, seventeen ninety-nine, Bonaparte and his allies moved to seize power. When his speech faltered, his brother Lucien and General Murat sent in the grenadiers. By the end of the next day, France had a new government, and he was First Consul.
- **Visuals:** A council hall at Saint-Cloud, benches of silhouettes, a podium. Rows of grenadiers with fixed bayonets enter. The hall empties. Final: a lit window of the Luxembourg Palace at night, a figure at a desk.
- **Characters and action:** Napoleon addresses the benches, legislators rise with raised fists, he steps back. Lucien on the podium points to the doors. Grenadiers advance in lockstep.
- **Camera:** Push-in on the hall, a controlled shake during the shouting, a pull-back as the grenadiers advance, then a slow tilt up to the lit window.
- **Background and transition:** Hall in warm candle gold, then night plum. The candle is snuffed, black, then a fade. Page-turn wipe into scene 8.
- **Sound and music:** Cue B darkens. A gavel (synth), a swelling murmur (rough), a drum (synth), silence, a ticking clock (synth), low strings.
- **On-screen text:** "Saint-Cloud, 10 November 1799 (19 Brumaire)" and "First Consul".

### Scene 8: The Consul (2:20.5 - 2:37.3)
- **Narration:** As First Consul, he rebuilt France. Even a narrow escape at Marengo was sold as glory. He backed the creation of the Bank of France, signed a Concordat with the Pope, and in eighteen oh-two, a vote made him Consul for life.
- **Visuals:** A diorama of four paper panels sliding past in order: an alpine army glowing like a propaganda poster (Marengo), bank vault doors with gold coin stacks, church doors opening to a Pope silhouette, a ballot box and a "Consul for life" scroll.
- **Characters and action:** Napoleon in the red consular coat stands on a plinth at centre. Each panel animates once: coins stack, doors open, ballots drop.
- **Camera:** A steady horizontal slide through the four panels like a stage diorama.
- **Background and transition:** Warm parchment and gold. At the end the last panel's colour drains to ink and parchment, which becomes scene 9.
- **Sound and music:** Cue B, lighter (harpsichord and plucked strings). Coin clinks, church organ chord (music), a stamp (synth).
- **On-screen text:** "Marengo, 14 June 1800", "Bank of France, 18 January 1800", "Concordat, 1801", "Consul for life, 1802".

### Scene 9: The Other Ledger (2:37.3 - 3:05.3), balanced section
- **Narration:** But power had a price. In eighteen oh-two, he moved to restore slavery in the French colonies, which the Revolution had abolished in seventeen ninety-four. In Saint-Domingue, his army was defeated, and Haiti became independent. Elsewhere, slavery lasted until eighteen forty-eight. At home, political clubs were banned, critics were watched, and the newspapers of Paris shrank from more than seventy to just four, all under government control.
- **Visuals (all desaturated ink on parchment, one ember accent):**
  1. A ledger book opens on a dark desk by candlelight. A quill writes "1802".
  2. A parchment law fills the frame, a wax seal is pressed on it.
  3. A Caribbean map with Saint-Domingue outlined. Small French ship icons arrive, then turn and retreat. The island lights gold and the label changes to "Haiti, independent".
  4. A long gold line draws across the screen from "1802" to "1848" with a year counter running, ending at "slavery ends in the remaining French colonies".
  5. A closing club door with a padlock. A shadowy ministry window with a figure watching a street of small silhouettes.
  6. A wall of about 70 tiny newspaper icons. Stamps fall in batches until only 4 remain, each stamped "government-controlled".
- **Characters and action:** Napoleon (consular coat) as a silhouette signing the law, shown only as a hand with a quill and a shadow. No other human figures. No depiction of suffering.
- **Camera:** Top-down on the ledger, a push into the law, a pull-back onto the map, a lateral track along the timeline line, and a static top-down on the newspaper wall.
- **Background and transition:** Parchment and ink with ember used only for the seal and the stamps. The last frame (four newspapers) fades slowly to ink, then the golden dawn palette returns for scene 10.
- **Sound and music:** Cue C, no melody. Low drone, a clock tick (synth), quill scratch (synth), a seal thump (synth), wave swell and ship creak (synth), stamp thumps (synth), silence at the end.
- **On-screen text:** "Law of 20 May 1802", "Saint-Domingue, 1802-1803", "Haiti, independent 1 January 1804", "Slavery ends in the remaining French colonies, 1848", "Paris newspapers: more than 70 (1799), 4 (1811)".

### Scene 10: Emperor (3:05.3 - 3:32.1)
- **Narration:** In March eighteen oh-four, his Civil Code gave France one set of laws, equal for all male citizens, though it strengthened men's authority over their families. That December came the coronation. A year later, to the day, at Austerlitz, about seventy thousand Frenchmen faced some ninety thousand Russians and Austrians. He split their army at the Pratzen Heights, and crushed it. It was his greatest victory.
- **Visuals:** A large open book (the Code) with gold letters, a candle beside it, pages turning. A fast echo of the crown glint from scene 1. Then a frosty Moravian morning with fog filling a valley and a pale plateau (Pratzen Heights). The sun rises through the fog. French columns emerge and drive a wedge that splits the Allied line, shown as two colour blocks. A small graphic: "about 70,000 against about 90,000".
- **Characters and action:** Napoleon (emperor robe under a greatcoat) stands on a hill with a spyglass. Columns march up the slope. The wedge splits the line.
- **Camera:** A push-in on the book, a crane up above the fog to reveal the formations, then a slow push toward the splitting point.
- **Background and transition:** Warm book glow, then cold pale blues warming to gold as the sun rises. A sunburst flare to white, then a desaturating fade into the cold palette of scene 11.
- **Sound and music:** Page turns (synth), fog hush (synth), building drums (synth), then Cue D, the full fanfare at the peak.
- **On-screen text:** "Civil Code, 21 March 1804", "Coronation, 2 December 1804", "Austerlitz, 2 December 1805".

### Scene 11: Russia (3:32.1 - 3:54.4)
- **Narration:** But victory fed ambition. In June eighteen twelve, he marched into Russia with roughly half a million men, drawn from across his empire. He reached Moscow in September, but the city burned, and no surrender came. After a month, he turned back. Hunger, cold and Cossack raids destroyed the army. Only a fraction came home.
- **Visuals:** The palette cools to slate. A pontoon bridge over the Niemen with an endless column crossing. A Moscow skyline of domes glowing ember against a cold sky. Empty streets and drifting smoke. Then the retreat: a thin line of tiny figures crossing snow, fallen horses, ravens, Cossack riders on the ridge. A route line on a parchment map with a shrinking army icon.
- **Characters and action:** Napoleon (grey greatcoat) watches Moscow burn, then walks at the rear of the retreat. Figures slowly thin out along the line.
- **Camera:** A wide aerial pan along the column, a slow zoom into the burning skyline, a long lateral track along the retreat with snow drifting through the frame.
- **Background and transition:** Slate and ice blue with ember fire as the single warm accent. Fade to a colder dark for scene 12.
- **Sound and music:** Cue E. Low timpani (synth), wind howl (synth), distant bells (synth), fire crackle (synth), then silence. The theme returns slow and in minor.
- **On-screen text:** "Niemen, 24 June 1812", "Moscow, 14 September 1812", "Retreat begins, 19 October 1812". Army label "about 500,000" at the start only.

### Scene 12: The Fall (3:54.4 - 4:11.3)
- **Narration:** Europe rose against him. In October eighteen thirteen, at Leipzig, the Battle of the Nations, he was beaten. Paris fell at the end of March, and in April eighteen fourteen, he abdicated and was sent to the island of Elba.
- **Visuals:** Leipzig as a plain covered in many small coloured flags (a blue French mass against a many-coloured coalition). Paris skyline with foreign flags. A candlelit desk where a hand signs a paper. A ship heading to a small fortress island.
- **Characters and action:** Napoleon (grey greatcoat) signs, sets down the quill, bows his head. The ship sails left to right.
- **Camera:** A slow tilt down across the battlefield, a push-in on the desk, a slow zoom-out on the ship.
- **Background and transition:** Cold slate and candle gold. A fade to the dark sea of scene 13.
- **Sound and music:** Cue E, a distant battle rumble (synth), church bells (synth), quill scratch (synth), waves (synth), a solo cello (music).
- **On-screen text:** "Leipzig, 16-19 October 1813", "Paris, 31 March 1814", "Abdication, 6 April 1814", "Elba".

### Scene 13: Waterloo (4:11.3 - 4:30.7)
- **Narration:** Less than a year later, he escaped. In March eighteen fifteen, he landed in France with about a thousand men, and the soldiers sent to stop him joined him instead. But on the eighteenth of June, at Waterloo, Wellington held, the Prussians arrived, and the Imperial Guard broke.
- **Visuals:** Small boats with about a thousand soldiers leaving Elba at night. A road scene where a line of soldiers lowers their muskets as Napoleon steps forward. Then Waterloo: a rain-soaked ridge, a red line holding in squares, waves of French cavalry, Prussian columns arriving from the right as dark-blue arrows, the Imperial Guard in bearskins advancing and breaking into smoke.
- **Characters and action:** Napoleon opens his grey coat before the soldiers, who lower their muskets. At Waterloo he lowers his spyglass.
- **Camera:** A slow lateral track, a pull-back wide over the battlefield, a final slow zoom to Napoleon alone on a ridge.
- **Background and transition:** Night sea, dawn road, then rain-grey battlefield. A slow fade into the isolation of scene 14.
- **Sound and music:** Waves (synth), a drumbeat crescendo (synth), a cannonade (synth), rain (synth), Cue E in minor, then silence.
- **On-screen text:** "Landing near Cannes, 1 March 1815", "Waterloo, 18 June 1815".

### Scene 14: Saint Helena (4:30.7 - 4:46.5)
- **Narration:** He was exiled to Saint Helena, a remote island in the South Atlantic. There, he dictated his memoirs. He died on the fifth of May, eighteen twenty-one, aged fifty-one. The cause of death is still debated.
- **Visuals:** A lone dark island in an endless slate sea at dusk. A small house. A figure walking the cliff edge. A candlelit table with a secretary silhouette writing as Napoleon speaks. The candle burns low and goes out. A final stormy sky.
- **Characters and action:** Napoleon (plain dark coat, no hat) paces, dictates, then sits still. The candle is snuffed.
- **Camera:** A long slow pull-back from the figure on the cliff until the island is tiny in a vast sea.
- **Background and transition:** Slate, cold and nearly monochrome. Fade to black, then a gold dawn into scene 15.
- **Sound and music:** Cue F. Waves (synth), wind (synth), a slow clock tick (synth), quiet solo cello and piano (music), a final low bell (synth).
- **On-screen text:** "Saint Helena, 1815-1821" and "5 May 1821".

### Scene 15: Legacy (4:46.5 - 5:13.2)
- **Narration:** Nineteen years later, France brought his remains home to Paris. They rest today beneath the dome of Les Invalides. His wars cost countless lives, and his rule silenced opposition. Yet his Civil Code influenced laws across Europe and beyond. Soldier, reformer, autocrat: Napoleon remains one of history's most debated figures.
- **Visuals:** A winter-day funeral procession along the Champs-Elysées with a dark carriage and lined crowds. The golden dome of Les Invalides glowing at dawn. Then a balance scale: on one pan the open Civil Code and a laurel wreath, on the other a cannonball and a newspaper page crossed by a censor's black bar. The scale settles level and holds. End card: "NAPOLEON BONAPARTE 1769 - 1821" and a small source credit line (3 s).
- **Characters and action:** The procession moves left to right as people remove their hats. No Napoleon figure. The empty carriage carries the coffin.
- **Camera:** A parallax pan with the carriage, a slow crane up to the dome, a gentle push on the scale, then a hold on the end card.
- **Background and transition:** Cold winter light warming into a gold dawn, returning to warmth. A slow fade to black.
- **Sound and music:** Cue G. A solemn brass chorale (music), bells (synth), the theme in major resolving to a final low tonic, a long fade-out.
- **On-screen text:** "Paris, 15 December 1840", then the end card.

---

## 4. Reusable asset list

- **Characters:** Napoleon in 6 costumes. Supporting silhouettes: Pope, Joséphine, Lucien, Murat, Barras, Nelson, Wellington, grenadier, gunner, legislator, Cossack, Mamluk rider.
- **Crowd blocks:** infantry column, infantry square, cavalry wave, civilian crowd, hat-in-hand crowd.
- **Props and landmarks:** cannon, bicorne, spyglass, tricolour flag, ship, frigate, pontoon bridge, Notre-Dame nave, Les Invalides dome, Pyramids, Moscow domes, Saint Helena cliff, quill and ledger, Civil Code book, sealed law, newspaper icon, padlocked door, balance scale.
- **Maps:** 5 parchment maps in one style (Mediterranean and Corsica, Northern Italy, Egypt route, Caribbean with Saint-Domingue, Russia route).
- **Effects:** smoke, muzzle flash, fog, snow, rain, candle flicker, paper grain, vignette (all deterministic).
- **Subtitle component:** one reusable HTML component driven by the `.srt` data.

## 5. Production estimate

- 15 scene files in `napoleon/scenes/` plus a root composition that sequences them.
- Rendering: the 10-second test took about 44 s (about 4.4 s per second of video), so the full film is about 23 minutes of rendering, done scene by scene and joined.
- Order of work after approval: install Whisper and build word-level subtitle timing; lock the voice and narrate the final text; build the asset library; build scenes one act at a time with a review after each act; synthesize ambience and effects; mix with your music; final render.

## 6. Decisions still needed

1. **Script v2 and scene 9:** approve the wording, or list changes. Optional additions are listed in `script.md` (Enghien execution, 1801 deportations, Toussaint Louverture).
2. **Voice:** done. `bm_george` is locked.
3. **Storyboard:** approve the visual treatment of Scene 9 (documents, ships, maps and ledger; no depictions of suffering), or ask for a different approach.
