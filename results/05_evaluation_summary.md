# 05_evaluation_summary.md (generated 2026-11-05T16:33:59)

- Season: `2025_26`; N=5 picks per approach per run; inclusive cap value <= 60; eligibility floor 180 recent-window minutes; weights per plan.md (frozen).
- Development dates [7, 13, 19], final dates [25, 31]; horizon 5 GWs.
- Primary metric: mean subsequent points per selected player. Secondary: points per GBP 1m at selection-time price.
- Interpretation rule (pre-registered in plan.md): higher / tie / lower OBSERVED performance; two final dates and two positions are a limited demonstration, not proof of general superiority.
- Dependence note (corrected in plan.md): outcome windows do not overlap between dates, but recurring players and teams are shared across runs, so date-level results are NOT independent.

## By decision date and position

| kind | date | pos | approach | n | mean pts | mean pts/1m | players |
|---|---|---|---|---|---|---|---|
| dev | GW7 | MID | method | 5 | 17.80 | 3.12 | Yéremy Pino Santos; David Brooks; Dango Ouattara; Yankuba Minteh; Carlos Henrique Casimiro |
| dev | GW7 | MID | baseline | 5 | 16.60 | 3.10 | Jaidon Anthony; Ryan Gravenberch; James Garner; Josh Cullen; Moisés Caicedo Corozo |
| dev | GW7 | FWD | method | 5 | 12.40 | 2.17 | Norberto Bercique Gomes Betuncal; Dominic Calvert-Lewin; Igor Thiago Nascimento Rodrigues; Niclas Füllkrug; Wilson Isidor |
| dev | GW7 | FWD | baseline | 5 | 13.60 | 2.42 | Igor Thiago Nascimento Rodrigues; Wilson Isidor; Lyle Foster; Dominic Calvert-Lewin; Norberto Bercique Gomes Betuncal |
| dev | GW13 | MID | method | 5 | 11.40 | 2.06 | Yéremy Pino Santos; Tomáš Souček; Marcus Tavernier; Curtis Jones; Jhon Arias |
| dev | GW13 | MID | baseline | 5 | 18.00 | 3.49 | Carlos Henrique Casimiro; Kiernan Dewsbury-Hall; Mats Wieffer; Elliot Anderson; João Maria Lobo Alves Palhares Costa Palhinha Gonçalves |
| dev | GW13 | FWD | method | 5 | 9.40 | 1.75 | Lukas Nmecha; Junior Kroupi; Norberto Bercique Gomes Betuncal; Callum Wilson; Igor Jesus Maciel da Cruz |
| dev | GW13 | FWD | baseline | 5 | 8.80 | 1.68 | Junior Kroupi; Zian Flemming; Callum Wilson; Lukas Nmecha; Wilson Isidor |
| dev | GW19 | MID | method | 5 | 16.00 | 2.92 | Tijjani Reijnders; Yéremy Pino Santos; Samuel Chukwueze; Harry Wilson; Diego Gómez Amarilla |
| dev | GW19 | MID | baseline | 5 | 19.20 | 3.64 | Harry Wilson; Anton Stach; Tijjani Reijnders; Ryan Gravenberch; Ethan Ampadu |
| dev | GW19 | FWD | method | 5 | 15.60 | 2.77 | Dominic Calvert-Lewin; Igor Jesus Maciel da Cruz; Eddie Nketiah; Armando Broja; Thierno Barry |
| dev | GW19 | FWD | baseline | 5 | 15.60 | 2.77 | Dominic Calvert-Lewin; Igor Jesus Maciel da Cruz; Armando Broja; Eddie Nketiah; Thierno Barry |
| final | GW25 | MID | method | 5 | 11.00 | 2.07 | Marcus Tavernier; Yéremy Pino Santos; Mathias Jensen; Carlos Henrique Casimiro; Lewis Miley |
| final | GW25 | MID | baseline | 5 | 17.00 | 3.20 | Yasin Ayari; Crysencio Summerville; Alex Scott; Brenden Aaronson; Elliot Anderson |
| final | GW25 | FWD | method | 5 | 13.80 | 2.62 | Dominic Calvert-Lewin; Mateus Mané; Valentín Castellanos; Junior Kroupi; Tolu Arokodare |
| final | GW25 | FWD | baseline | 5 | 10.20 | 1.95 | Mateus Mané; Brian Brobbey; Junior Kroupi; Thierno Barry; Igor Jesus Maciel da Cruz |
| final | GW31 | MID | method | 5 | 9.80 | 1.76 | Marcus Tavernier; Dango Ouattara; Leon Bailey; Crysencio Summerville; Samuel Chukwueze |
| final | GW31 | MID | baseline | 5 | 8.00 | 1.60 | João Victor Gomes da Silva; Diego Gómez Amarilla; Jaidon Anthony; Hannibal Mejbri; Archie Gray |
| final | GW31 | FWD | method | 5 | 19.80 | 3.86 | Lukas Nmecha; Thierno Barry; Junior Kroupi; Dominic Calvert-Lewin; Norberto Bercique Gomes Betuncal |
| final | GW31 | FWD | baseline | 5 | 16.40 | 3.16 | Zian Flemming; Adam Armstrong; Lukas Nmecha; Norberto Bercique Gomes Betuncal; Valentín Castellanos |

## Final-dates overall (mean over GW25 and GW31, both positions)

- method: 13.60 pts/player, 2.58 pts per GBP1m
- baseline: 12.90 pts/player, 2.48 pts per GBP1m
- Verdict by the pre-registered rule: HIGHER observed performance.

## Documented limitations

- Players with no rows in the outcome window (injury free or blanked gameweeks) count as 0 points; no selected player is removed after selection.
- Postponed matches are attributed to the gameweek in which they were actually played (row `round` = played round), so postponements can shift points out of a measured window.
- Method and baseline share the identical candidate pool (asserted per run), price source, eligibility floor, tie-breaks and cutoffs (src/fpl_common.py).