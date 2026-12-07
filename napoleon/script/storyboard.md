# Napoleon Bonaparte: Storyboard v1 (DRAFT, awaiting review)

Companion to `script.md`. Timings are estimates until Kokoro narrates the approved script.

---

## 0. Style bible: "Candlelit Cut-Paper"

One look for all 14 scenes, extending the test video.

**Look**
- Flat vector shapes arranged in 4 to 5 depth layers (far sky, far land, mid, near, foreground), moved at different speeds for parallax.
- Soft paper-grain overlay and a dark vignette on every scene (a fixed texture, no random flicker, so renders are repeatable).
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

**Typography:** Cardo (regular and italic, already vendored). Wide-tracked small caps for kickers, large serif for titles, italic for subtitles. Lower-third captions use the gold rule plus place name plus gold year, as in the test.

**Recurring devices (what makes it feel like one film)**
1. **Year ticker:** a thin gold line along the bottom edge with a small year marker that advances from 1769 to 1821 across the film.
2. **Parchment map inserts:** gold line-drawn routes animate across parchment for Italy, Egypt, Russia and Europe. All maps share one style.
3. **Lower-third captions** for every named place and date.
4. **Napoleon silhouette:** a faceless figure with one consistent anatomy and a signature hand-in-waistcoat pose. He is recognised by costume and posture, never by a drawn face. Costume by period:

| Scenes | Costume |
|---|---|
| 1, 9 | Emperor: ermine-trimmed robe, laurel crown |
| 2 | Cadet coat |
| 3, 4, 5, 6, 7 | Officer coat with tricolour sash, bicorne hat |
| 8 | Embroidered red consular coat |
| 10, 11, 12 | Plain grey greatcoat, bicorne |
| 13 | Plain dark coat, no hat |

5. **Crowds and armies** are repeating rhythmic blocks of identical small silhouettes (as in the test), never individual faces.
6. **Colour shift as storytelling:** warm gold and ember through the rise and power (scenes 1 to 9). The palette cools to slate in Russia (scene 10) and stays cold through the fall and exile (scenes 11 to 13). Warmth returns for the legacy dawn (scene 14).

**Motion language**
- Slow push-ins, lateral tracks and parallax drifts. Maximum one primary camera move per scene.
- No fast cuts. Transitions are ember dissolves, smoke wipes and a "page-turn" wipe at act boundaries.
- Chaos (battles) uses a controlled, deterministic shake.
- All motion is GSAP timelines, so it is seekable and renders the same every time.

**Audio plan (global)**
- One recurring musical theme in a major key for the rise, restated in minor at Waterloo, with a quiet solo-cello version for Saint Helena.
- Narration sits on top with music ducked about 12 dB under voice.
- Music and sound effects are suggestions. They need a source (see Decisions at the end).

---

## 1. Scene cards

### Scene 1: The Crown (0:00 - 0:20), Hook
- **Narration:** December second, eighteen oh-four... a man takes a crown, and places it on his own head. Nearly twenty years earlier, he was a sixteen-year-old artillery officer from a small island. This is the story of Napoleon Bonaparte.
- **Visuals:** Opens on black. A candle flare reveals the nave of Notre-Dame in cut-paper layers: tall Gothic arches, shafts of gold light, rows of crowd silhouettes. A robed figure stands on the altar steps. After "small island" the image dissolves to a dusk Corsican coastline with one tiny cadet silhouette on the shore. Title card ("A Documentary / NAPOLEON BONAPARTE / The Rise of an Emperor") over the coast in the last 5 s.
- **Characters and action:** Napoleon (emperor robe) lifts a golden circlet from an altar cushion, raises it, lowers it onto his own head. A seated Pope silhouette in the background stays still. Crowd rows sway slightly.
- **Camera:** Slow push-in from the wide nave to a medium shot of the crowning (0:03 - 0:11). On the dissolve, a pull-back from the crown glint to the small island.
- **Background and transition:** Nave interior in warm gold, then dusk sea in plum and ember. Ember flare to the next scene.
- **Sound and music:** Single sustained low string drone, distant choir hum, a soft bell as the crown lands, a held silence before the title, then a low timpani heartbeat.
- **On-screen text:** "Notre-Dame, Paris, 2 December 1804". Year ticker at 1804.

### Scene 2: An Island Boy (0:20 - 0:41)
- **Narration:** He was born on the fifteenth of August, seventeen sixty-nine, in Ajaccio, Corsica... graduated in seventeen eighty-five, ranked forty-second of fifty-eight, and joined the artillery.
- **Visuals:** Parchment map of the western Mediterranean, a gold ring pulses around Ajaccio. Dissolve to pastel harbour houses at dawn. A stone military-school facade with arched windows. A ledger page where ink writes "42 / 58". Final frame: a young officer beside a cannon.
- **Characters and action:** A boy in a cadet coat walks through a school gate. A quill scratches the ranking onto the ledger. The young officer salutes beside a cannon.
- **Camera:** Map pan (0:20 - 0:27), then a tilt up the school facade, then a slow push toward the officer.
- **Background and transition:** Dawn lilac warming to gold. Page-turn wipe into Scene 3.
- **Sound and music:** Solo cello with a light plucked-string pattern, gulls, a distant school bell, quill scratch, a wooden cannon-wheel creak.
- **On-screen text:** "Ajaccio, Corsica, 15 August 1769" and "Paris, 1785". Ticker runs 1769 to 1785.

### Scene 3: Toulon (0:41 - 1:07)
- **Narration:** Then the Revolution changed everything... royalists handed the port of Toulon to the British... midnight on the sixteenth of December... at twenty-four, he was a general.
- **Visuals:** Night harbour: lantern-lit British ship silhouettes, a hill fort outlined against the stars, artillery batteries on the slope. A midnight assault with muzzle flashes and climbing infantry columns. Dawn: a tricolour is raised over the fort and ships leave burning. A brief insert of a general's sash and epaulette.
- **Characters and action:** Captain Bonaparte (officer coat) points at the fort and directs the gun crews. Gunners ram, load and fire in sequence. Infantry climbs the slope. The flag rises.
- **Camera:** Wide on the harbour, a lateral track along the battery line, a push toward the fort during the assault with a controlled shake on each gun, then a crane up into the dawn.
- **Background and transition:** Night indigo to dawn ember. Smoke wipe to Scene 4.
- **Sound and music:** Low war drums, cannon booms landing on the beat, wood creaks, fire crackle, strings rising at dawn.
- **On-screen text:** "Toulon, December 1793" and "Brigadier General, aged 24".

### Scene 4: Whiff of Grapeshot (1:07 - 1:23)
- **Narration:** In October seventeen ninety-five, royalists marched on the government in Paris... met them with cannon fire. His reward was command of the army in Italy.
- **Visuals:** A narrow Paris street at dusk beside the Tuileries. Rows of crowd silhouettes with raised arms advance. A line of cannon in the foreground. A flash, then smoke fills the frame and clears to an empty street with scattered hats. No gore.
- **Characters and action:** Napoleon on horseback beside the guns. The crowd advances, the crew lights the fuse, a single blast, and Napoleon turns away.
- **Camera:** Low angle behind the cannon looking down the street. A hold, a push into the smoke, then a slow pull-back over the empty street.
- **Background and transition:** Dusk plum with an ember rim. The smoke dissolves into the parchment map of Italy.
- **Sound and music:** Crowd murmur, a snare roll, one cannon blast, ringing silence, wind.
- **On-screen text:** "Paris, 5 October 1795 (13 Vendémiaire)".

### Scene 5: Italy (1:23 - 1:45)
- **Narration:** In March seventeen ninety-six, aged twenty-six... married Joséphine days before leaving. Within two years, victories at Lodi, Arcole and Rivoli helped force Austria to sign the Treaty of Campo Formio. France had a new hero.
- **Visuals:** Parchment map of northern Italy, a gold route line running Nice, Montenotte, Lodi, Arcole, Rivoli, Mantua, Campo Formio. Small scene windows open on the route: a column crossing the Lodi bridge, an alpine plateau at Rivoli, a victory banner.
- **Characters and action:** A Joséphine silhouette waves from a coach (brief and tasteful). Napoleon (officer coat) rides at the head of a column. A bridge charge plays in miniature.
- **Camera:** Top-down map with a moving route line, dipping into each battle window, then pulling back to the full map.
- **Background and transition:** Parchment with ember highlights. The map folds into the next map.
- **Sound and music:** Fife and drum march, accelerating snare, then the first full statement of the main theme in brass.
- **On-screen text:** Battle labels with dates: Montenotte 12 April 1796, Lodi 10 May 1796, Arcole 15-17 November 1796, Rivoli 14 January 1797, Campo Formio 17 October 1797.

### Scene 6: Egypt (1:45 - 2:10)
- **Narration:** In seventeen ninety-eight, he led forty thousand men to Egypt. At the Pyramids, his squares broke the charge of the Mamluk cavalry. But eleven days later, Nelson destroyed the French fleet at the Nile... slipped past the British navy and sailed home.
- **Visuals:** Mediterranean map with a fleet route from Toulon to Alexandria. Desert at the Pyramids: infantry squares drawn as hollow rectangles of tiny soldiers, with Mamluk cavalry as swirling ochre shapes. Night at Aboukir Bay: British ships with cannon flashes, a French flagship glowing ember. Final: one frigate slipping past dark ships under the moon.
- **Characters and action:** Napoleon watches from a rise. Squares hold, cavalry waves break against them. At the end he stands at the frigate's stern.
- **Camera:** A map pan, a wide lateral desert track, a locked frame as cavalry washes against the squares, a pan across the harbour, then a slow dolly-out on the tiny frigate.
- **Background and transition:** Ochre desert day, then midnight blue sea. Fade through dark to Scene 7.
- **Sound and music:** Desert wind, a frame-drum pulse, hoofbeats, musket volleys, then distant cannon rumble, creaking rigging, then near silence.
- **On-screen text:** "Battle of the Pyramids, 21 July 1798" and "Battle of the Nile, 1-3 August 1798".

### Scene 7: Brumaire (2:10 - 2:35)
- **Narration:** The Directory was failing. On the ninth of November, seventeen ninety-nine... When his speech faltered, his brother Lucien and General Murat sent in the grenadiers. By the end of the next day, France had a new government, and he was First Consul.
- **Visuals:** A council hall at Saint-Cloud, benches of silhouettes. A speaker's podium. Rows of grenadiers with fixed bayonets entering. The hall empties. Final: a lit window of the Luxembourg Palace at night, a figure at a desk.
- **Characters and action:** Napoleon addresses the benches, legislators rise with raised fists, he steps back. Lucien on the podium points to the doors. Grenadiers advance in lockstep.
- **Camera:** Push-in on the hall, controlled shake during the shouting, a pull-back wide as the grenadiers advance, then a slow tilt up to the lit window.
- **Background and transition:** Hall in warm candle gold, then night plum. The candle is snuffed, black, then a fade.
- **Sound and music:** Murmuring crowd, a gavel, a swelling shout, a drum, boots in unison, silence, a ticking clock, low strings.
- **On-screen text:** "Saint-Cloud, 10 November 1799 (19 Brumaire)" and "First Consul".

### Scene 8: The Consul (2:35 - 2:59)
- **Narration:** As First Consul, he rebuilt France. Even a narrow escape at Marengo was sold as glory. He founded the Bank of France, signed a Concordat with the Pope, and in eighteen oh-two, a vote made him Consul for life. Then came a Civil Code that would carry his name.
- **Visuals:** A diorama of five paper panels sliding past in order: an alpine army glowing like a propaganda poster (Marengo), bank vault doors with gold coin stacks, church doors opening to a Pope silhouette, a ballot box and a "Consul for life" scroll, and a large open book (the Code) with gold letters.
- **Characters and action:** Napoleon in the red consular coat stands on a plinth at centre. Each panel animates once: coins stack, doors open, ballots drop, pages turn.
- **Camera:** A steady horizontal slide through the five panels like a stage diorama.
- **Background and transition:** Warm parchment and gold. A panel slide transitions into Scene 9.
- **Sound and music:** Light harpsichord and plucked strings, coin clinks, a church organ chord, a stamp, page turns, a quill scratch.
- **On-screen text:** "Marengo, 14 June 1800", "Bank of France, 1800", "Concordat, 1801", "Consul for life, 1802", "Civil Code, 1804".

### Scene 9: Emperor (2:59 - 3:23)
- **Narration:** On the second of December, eighteen oh-four, he became Emperor of the French. A year later, to the day, at Austerlitz, about sixty-eight thousand Frenchmen faced nearly ninety thousand Russians and Austrians. Napoleon split their army at the Pratzen Heights, and crushed it. It was his greatest victory.
- **Visuals:** A quick echo of the crown glint from Scene 1. Then a frosty Moravian morning with fog filling a valley and a pale plateau (Pratzen Heights). The sun rises through the fog. French columns emerge and drive a wedge that splits the Allied line, shown as two colour blocks (blue and white against dark green and grey). A small number graphic: "about 68,000 against about 90,000".
- **Characters and action:** Napoleon (emperor robe under a greatcoat) stands on a hill with a spyglass. Columns march up the slope. The wedge splits the line.
- **Camera:** A crane up above the fog to reveal the formations, then a slow push toward the splitting point.
- **Background and transition:** Cold pale blues warming to gold as the sun rises. A sunburst flare to white, then a desaturating fade into the cold palette of Scene 10.
- **Sound and music:** Quiet fog hush, building drums, musket crackle, a brass fanfare with the full theme at the peak.
- **On-screen text:** "Notre-Dame, 2 December 1804", "Austerlitz, 2 December 1805".

### Scene 10: Russia (3:23 - 3:51)
- **Narration:** But victory fed ambition. In June eighteen twelve, he marched into Russia with roughly half a million men, drawn from across his empire. He reached Moscow in September, but the city burned, and no surrender came. After a month, he turned back. Hunger, cold and Cossack raids destroyed the army. Only a fraction came home.
- **Visuals:** The palette cools to slate. A pontoon bridge over the Niemen with an endless column crossing. A Moscow skyline of domes glowing ember against the cold sky. Empty streets and drifting smoke. Then the retreat: a thin line of tiny figures crossing snow, fallen horses, ravens, Cossack riders on the ridge. A route line on a parchment map with a shrinking army icon.
- **Characters and action:** Napoleon (grey greatcoat) stands at a window watching Moscow burn, then walks at the rear of the retreat. Figures slowly thin out along the line.
- **Camera:** A wide aerial pan along the column, a slow zoom into the burning skyline, then a long lateral track along the retreat with snow drifting through the frame.
- **Background and transition:** Slate and ice blue with ember fire as the one warm accent. Fades to a colder dark for Scene 11.
- **Sound and music:** Low timpani, wind howl, distant bells, fire crackle, boots in snow, then silence. The theme returns slow and in minor.
- **On-screen text:** "Niemen, 24 June 1812", "Moscow, 14 September 1812", "Retreat begins, 19 October 1812". Army label "about 500,000" at the start only.

### Scene 11: The Fall (3:51 - 4:10)
- **Narration:** Europe rose against him. In October eighteen thirteen, at Leipzig, the Battle of the Nations, he was beaten. Paris fell in March, and in April eighteen fourteen, he abdicated and was sent to the island of Elba.
- **Visuals:** Leipzig as a plain covered in many small coloured flags (a blue French mass against a many-coloured coalition). Paris skyline with foreign flags. A candlelit desk at Fontainebleau where a hand signs a paper. A ship heading to a small fortress island.
- **Characters and action:** Napoleon (grey greatcoat) signs, sets down the quill, bows his head. The ship sails left to right.
- **Camera:** A slow tilt down across the battlefield, a push-in on the desk, a slow zoom-out on the ship.
- **Background and transition:** Cold slate and candle gold. A fade to the dark sea of Scene 12.
- **Sound and music:** Distant battle rumble, church bells, a quill scratch, waves, a solo cello.
- **On-screen text:** "Leipzig, 16-19 October 1813", "Paris, 31 March 1814", "Abdication, 6 April 1814", "Elba".

### Scene 12: Waterloo (4:10 - 4:34)
- **Narration:** Less than a year later, he escaped... landed in France with about a thousand men, and the soldiers sent to stop him joined him instead. But on the eighteenth of June, at Waterloo, Wellington held, the Prussians arrived, and the Imperial Guard broke.
- **Visuals:** Small boats with about a thousand soldiers leaving Elba at night. A road scene where a line of soldiers lowers their muskets as Napoleon steps forward. A Tuileries window with a king's carriage leaving. Then Waterloo: a rain-soaked ridge, a red line holding in squares, waves of French cavalry, Prussian columns arriving from the right as dark-blue arrows, the Imperial Guard in bearskins advancing and breaking into smoke.
- **Characters and action:** Napoleon opens his grey coat before the soldiers who lower their muskets. At Waterloo he lowers his spyglass.
- **Camera:** A slow lateral track, a pull-back wide over the battlefield, and a final slow zoom to Napoleon alone on a ridge.
- **Background and transition:** Night sea, dawn road, then rain-grey battlefield. A slow fade to the isolation of Scene 13.
- **Sound and music:** Waves, whispering soldiers, a drumbeat crescendo, a cannonade, rain, the theme in minor, then silence.
- **On-screen text:** "Landing near Cannes, 1 March 1815", "Paris, 20 March 1815", "Waterloo, 18 June 1815".

### Scene 13: Saint Helena (4:34 - 4:53)
- **Narration:** He was exiled to Saint Helena, a remote island in the South Atlantic. There, he dictated his memoirs. He died on the fifth of May, eighteen twenty-one, aged fifty-one. The cause of death is still debated.
- **Visuals:** A lone dark island in an endless slate sea at dusk. A small house. A figure walking the cliff edge. A candlelit table with a secretary silhouette writing as Napoleon speaks. The candle burns low and goes out. A final stormy sky.
- **Characters and action:** Napoleon (plain dark coat, no hat) paces, dictates, then sits still. The candle is snuffed.
- **Camera:** A long slow pull-back from the figure on the cliff until the island is tiny in a vast sea.
- **Background and transition:** Slate, cold and nearly monochrome. Fade to black, then a gold dawn into Scene 14.
- **Sound and music:** Waves, wind, a slow clock tick, quiet solo cello and piano, a final low bell.
- **On-screen text:** "Saint Helena, 1815-1821" and "5 May 1821".

### Scene 14: Legacy (4:53 - 5:13)
- **Narration:** Nineteen years later, France brought his remains home to Les Invalides in Paris. His wars cost countless lives, yet his laws still shape the modern world. Soldier, ruler, reformer, tyrant: Napoleon remains one of history's most debated figures.
- **Visuals:** A winter-day funeral procession along the Champs-Elysées with a dark carriage and lined crowds. The golden dome of Les Invalides glowing at dawn. A slow parade of symbols: the open Civil Code, a laurel wreath, a scale. End card: "NAPOLEON BONAPARTE 1769 - 1821" and a small source credit line.
- **Characters and action:** The procession moves left to right as people remove their hats. No Napoleon figure; the empty carriage carries the coffin.
- **Camera:** A parallax pan with the carriage, then a slow crane up to the dome, holding on the end card.
- **Background and transition:** Cold winter light warming into a gold dawn, returning to warmth. A slow fade to black.
- **Sound and music:** A solemn brass chorale, bells, the theme in major resolving to a final low tonic, a long fade-out.
- **On-screen text:** "Paris, 15 December 1840", then the end card.

---

## 2. Reusable asset list (for production planning)

- **Characters:** Napoleon in 6 costumes (emperor, cadet, officer, consul, grey greatcoat, plain coat). Supporting silhouettes: Pope, Joséphine, Lucien, Murat, Barras, Nelson, Wellington, grenadier, gunner, legislator, Cossack, Mamluk rider.
- **Crowd blocks:** infantry column, infantry square, cavalry wave, civilian crowd, hat-in-hand crowd.
- **Props and landmarks:** cannon, bicorne, spyglass, tricolour flag, ship, frigate, pontoon bridge, Notre-Dame nave, Les Invalides dome, Pyramids, Moscow domes, Saint Helena cliff, quill and ledger, Civil Code book.
- **Maps:** 4 parchment maps in one style (Mediterranean/Corsica, Northern Italy, Egypt route, Russia route).
- **Effects:** smoke, muzzle flash, fog, snow, rain, candle flicker, paper grain, vignette (all deterministic).

## 3. Production estimate

- 14 scene files in `napoleon/scenes/` plus a root composition that sequences them.
- Rendering: the 10-second test took about 44 s (about 4.4 s per second of video), so the full film is about 23 minutes of rendering. Scenes are rendered one at a time and joined.
- Order of work after approval: calibrate narration and timings, build the asset library, build scenes one act at a time with a review after each act, then music and sound, then the final render.

## 4. Decisions needed from you

1. **Script and tone:** approve, or list changes, including whether to add the slavery and censorship points.
2. **Voice:** keep `bm_george` or compare 2 or 3 other Kokoro voices on one paragraph.
3. **Music and sound effects:** the cloud network blocks most music and sound sites. Options: (a) you upload royalty-free tracks and effects, (b) I synthesise simple ambience and effects with FFmpeg (limited quality), (c) narration only with a light synthesised bed.
4. **Length:** keep about 5:13, or trim toward 5:00.
5. **On-screen language:** English only, or add subtitles in another language.
