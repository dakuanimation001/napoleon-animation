# Napoleon Bonaparte: The Rise of an Emperor
### Script v2 (DRAFT, awaiting approval)

- **Runtime:** 3:09.3 (189 s). Measured, not estimated: Kokoro narrated all 15 scenes (418 words, 170 s of speech), plus 1.0 s after each scene, a 2 s lead-in and a 3 s end card.
- **Voice:** `bm_george` at speed 0.95. Chosen by you after comparing `bm_lewis` and `am_michael`.
- **Single source of truth:** the narration lives in `narration.json`. This file is generated from it and `timings.json` by `tools/build_timings.py`. Edit the JSON, not this file.
- **Facts:** every claim is listed in `../sources/fact-check.md` with a status and a source.

| # | Scene | Act | Start | Dur | Words |
|---|---|---|---|---|---|
| 1 | The Crown | Hook | 0:00.0 | 16 s | 30 |
| 2 | An Island Boy | I | 0:15.8 | 12 s | 22 |
| 3 | Toulon | I | 0:27.7 | 9 s | 20 |
| 4 | Whiff of Grapeshot | I | 0:36.6 | 11 s | 23 |
| 5 | Italy | I | 0:47.2 | 10 s | 21 |
| 6 | Egypt | I | 0:56.8 | 13 s | 32 |
| 7 | Brumaire | II | 1:10.2 | 9 s | 21 |
| 8 | The Consul | II | 1:18.8 | 10 s | 25 |
| 9 | The Other Ledger | II | 1:29.0 | 23 s | 56 |
| 10 | Emperor | II | 1:52.2 | 15 s | 35 |
| 11 | Russia | III | 2:06.8 | 12 s | 27 |
| 12 | The Fall | III | 2:18.7 | 9 s | 21 |
| 13 | Waterloo | III | 2:28.1 | 12 s | 28 |
| 14 | Saint Helena | Conclusion | 2:40.1 | 8 s | 18 |
| 15 | Legacy | Conclusion | 2:47.7 | 22 s | 39 |

Turning points: Toulon (1793), Brumaire (1799), Austerlitz (1805, the peak), Russia (1812, the break), Waterloo (1815, the end). Scene 9 is the balancing section on slavery, press control and political opposition.

---

## HOOK

### Scene 1: The Crown (0:00.0 - 0:15.8)
December second, eighteen oh-four. Inside Notre-Dame, a man crowns himself emperor. Twenty years earlier, he was an unknown officer from a small island. This is the story of Napoleon Bonaparte.

## ACT I: THE RISE

### Scene 2: An Island Boy (0:15.8 - 0:27.7)
Napoleon was born in Ajaccio, Corsica, in seventeen sixty-nine. He trained at French military schools and joined the artillery in seventeen eighty-five.

### Scene 3: Toulon (0:27.7 - 0:36.6)
In seventeen ninety-three, at Toulon, his guns drove the British fleet from the harbor. At twenty-four, he was a general.

### Scene 4: Whiff of Grapeshot (0:36.6 - 0:47.2)
In October seventeen ninety-five, he crushed a royalist uprising in Paris with cannon fire, and was given command of the army in Italy.

### Scene 5: Italy (0:47.2 - 0:56.8)
In Italy, he married Joséphine, and won victories at Lodi, Arcole and Rivoli. Austria made peace. France had a new hero.

### Scene 6: Egypt (0:56.8 - 1:10.2)
In seventeen ninety-eight, he led an army to Egypt. Victory at the Pyramids was followed by disaster at the Nile, where Nelson destroyed the French fleet. He slipped away and sailed home.

## ACT II: THE POWER

### Scene 7: Brumaire (1:10.2 - 1:18.8)
On the ninth of November, seventeen ninety-nine, he and his allies seized power. By the next day, he was First Consul.

### Scene 8: The Consul (1:18.8 - 1:29.0)
As First Consul, he rebuilt France: a national bank, a Concordat with the Pope, and in eighteen oh-two, a vote making him Consul for life.

### Scene 9: The Other Ledger (1:29.0 - 1:52.2)
But power had a price. In eighteen oh-two, he moved to restore slavery in the French colonies. In Saint-Domingue, his army was defeated, and Haiti became independent. Elsewhere, slavery lasted until eighteen forty-eight. At home, political clubs were banned, and the newspapers of Paris shrank from more than seventy to just four, all under government control.

### Scene 10: Emperor (1:52.2 - 2:06.8)
His Civil Code gave France one set of laws, though it strengthened men's authority over their families. At Austerlitz, he split a larger Russian and Austrian army, and crushed it. It was his greatest victory.

## ACT III: THE FALL

### Scene 11: Russia (2:06.8 - 2:18.7)
But ambition grew. In eighteen twelve, he invaded Russia with roughly half a million men. Moscow burned, no surrender came, and hunger and cold destroyed the army.

### Scene 12: The Fall (2:18.7 - 2:28.1)
Europe rose against him. Beaten at Leipzig, he abdicated in April eighteen fourteen, and was sent to the island of Elba.

### Scene 13: Waterloo (2:28.1 - 2:40.1)
He escaped in eighteen fifteen, and the soldiers sent to stop him joined him instead. But at Waterloo, Wellington held, the Prussians arrived, and the Imperial Guard broke.

## CONCLUSION

### Scene 14: Saint Helena (2:40.1 - 2:47.7)
He was exiled to Saint Helena, and died there on the fifth of May, eighteen twenty-one, aged fifty-one.

### Scene 15: Legacy (2:47.7 - 3:09.3)
His remains returned to Paris, and rest beneath Les Invalides. His wars cost countless lives, and his rule silenced opposition. Yet his Civil Code shaped laws across Europe. Soldier, reformer, autocrat: Napoleon remains one of history's most debated figures.

---

## Editorial notes for review

1. **Balance (new, Scene 9).** The script now states that Napoleon moved to restore slavery in 1802, that France's attempt to retake Saint-Domingue failed and Haiti became independent, that slavery in the remaining French colonies ended only in 1848, and that political clubs were banned, critics watched and Paris newspapers cut from more than seventy to four. The Legacy scene (15) reflects this in one line. Wording was kept factual and brief.
2. **Left out on purpose** to keep Scene 9 short: the 1804 seizure and execution of the Duke of Enghien, the 1801 deportation of about 100 Jacobin militants to Guiana, the capture and death of Toussaint Louverture (1802-1803), and the 1802 vote totals. Each is sourced in the fact-check file if you want any added.
3. **Rounded figures.** Austerlitz is "about seventy thousand" against "some ninety thousand" and Russia is "roughly half a million", because sources differ. See the fact-check file.
4. **Nuance on 1794.** The 1794 abolition decree never took effect in every colony (Martinique was British-occupied, and landowners resisted in the Indian Ocean). The narration says the Revolution "had abolished" slavery, which is accurate as a decree. Say if you want a more precise line.
5. **Pronunciation.** The pronunciation of Ajaccio, Joséphine, Marengo, Austerlitz, Les Invalides and Pratzen is checked on the final narration. Respelling goes in the TTS text only, never the subtitles.
