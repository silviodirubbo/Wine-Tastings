# Christmas Night 2026: research dossier

Branch `christmas-night-draft` only. One section per wine, in order of
service: what the slide carries, where each fact comes from, what was not
found, and where the brief was corrected. Nothing here is on the slides
unless it is listed under "On the slide".

## Update, 10 December 2026 (read before the sections below)

- Lineup change (a5cfdf3 on main): wine 1 is now Domaine de la Taille
  aux Loups, Triple Zéro, Montlouis-sur-Loire AOC, NV; wine 2 is the
  Marnes Blanches Crémant du Jura Réserve 2022; the Frédéric Levin
  Champagne is out of the lineup. The per-wine sections below still
  follow the earlier lineup and have not been rewritten.
- Triple Zéro facts are as in `_data/christmas_night_2026.yml`. The
  grapes (100% Chenin Blanc) and the zero dosage rest on retailers and
  the back label, not on the producer. QR target, set by the host on 10 December:
  jacky-blot.fr (the `url` in the data file), decoded back to that
  exact URL.
- The Triple Zéro now has a bottle image:
  `assets/tastings/christmas-night-2026/bottle_taille-aux-loups.png`
  (250 x 750, transparent, same trim as the other bottles), cut from the
  photo uploaded on 10 December. The untouched upload is kept in
  `assets/tastings/christmas-night-2026/_originals/`, which the site
  build skips. Its maps come from the Vouvray and Montlouis tasting:
  France, Loire, Montlouis, then Montlouis vineyards (added 10 December:
  the domaine at Husseau and its lieux-dits Clos Michet, Clos Mosny,
  Les Défrocs, Les Borderies, Les Bournais).
- The bottle and QR files of the wine that left the lineup were removed
  from the repo on 10 December.

## How this was checked (read first)

Research ran on 6 December 2026 from a sandbox whose network allowed web
search but blocked direct fetches of almost every producer, importer and
retailer site (DNS refused). Only two pages were opened in full:
bbr.com (Niellon village 2020) and ventealapropriete.com (Fargues 1998).
Every other fact below was read in search-engine excerpts of the cited
pages, not on the page itself. Facts were kept for the slide only where
an excerpt states them plainly; where sources disagree, the field is left
off the slide and the disagreement is recorded. Before the evening it is
worth opening the URLs below once, from a normal connection, for the
fields marked "excerpt".

QR codes: each one was generated from the `url` in
`_data/christmas_night_2026.yml` and decoded back to that exact URL. That
the target pages load could not be tested from the sandbox; every target
appeared as a live, indexed page in search results.

Grades used below: **page** (opened and read), **excerpt** (search
excerpt of the cited page), **conflict** (sources disagree, left off).

---

## 1. Lorenzo and Vincenzo

**Domaine des Marnes Blanches, Crémant du Jura Réserve 2022**

On the slide: Crémant du Jura AOC; 2022; 100% Chardonnay; Area Sainte-Agnès,
south Revermont; Soil white marl, limestone topsoil; Method traditional
method, base wine in old oak; Dosage none. ABV and farming are researched
below but no longer shown (rows removed 7 December).

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Producer | Pauline and Géraud Fromont, 3 Les Carouges, 39190 Sainte-Agnès, south Revermont | excerpt | closdesspiritueux.com (domaine page and Réserve page); jura-tourism.com |
| Appellation | Crémant du Jura AOC (recognised 9 October 1995) | excerpt | inao.gouv.fr/node/5336 |
| Vintage | 2022 | excerpt | demainlesvins.com listing "Crémant du Jura Réserve 2022"; vinofino.co.nz 2022 sheet |
| Grapes | 100% Chardonnay | excerpt | closdesspiritueux.com; leonandsonwine.com. Flatiron Wines lists 80% Chardonnay, 20% Pinot Noir for an older NV bottling: not this wine |
| Soil, vines | white marl with limestone topsoil, vines planted 1983 at Cesancey | excerpt, one source | leonandsonwine.com. Vine age left off the slide (one retailer only) |
| Method | traditional method, vinified in casks; direct press, base wine over winter in old oak | excerpt | closdesspiritueux.com; leonandsonwine.com |
| Dosage | zero | excerpt | xtrawine.com ("Réserve Zero Dosage"); mareehaute.vin. An older forum post gives 4 g/L, probably another lot |
| Time on lees | **not verified**: 30 months in one listing, 15 to 30, 18 to 30 and 30 to 48 months elsewhere, 15 months for a 2022 lot | conflict | 75-centilitres.fr, vinibee.com, mareehaute.vin, cellartracker.com |
| ABV | 12.5% | excerpt | idealwine.com |
| Farming | certified organic since 2013 | excerpt | fr.gaultmillau.com (artisans/domaine-des-marnes-blanches) |
| Lieu-dit | none (blend; no single site named) | | |
| Producer URL | QR target, set by the host on 7 December: lacaveduchateau.com/domaines/domaine-des-marnes-blanches-0.html (own QR `christmas-night-2026/qr_marnes-blanches.png`; the Pinot Noir deck keeps its own file) | | |

Brief check: "no dosage" confirmed; "30 months on lees" not confirmed (see
above). Surname spelled Frémont by Gault&Millau, Fromont elsewhere.

---

## 2. Silvio

**Frédéric Levin, Carte des Étoiles, Champagne Premier Cru Brut NV**

On the slide: Champagne AOC, Premier Cru, Brut; NV; Meunier, Pinot Noir,
Chardonnay (no percentages); Area Montagne de Reims; Method bottle-fermented,
chalk cellars 8 m deep. No Lieu-dit: Trois-Puits, Montbré and Cormontreuil
are villages, not a named parcel, and the village list was dropped.

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Producer | Maison Frédéric Levin. One Signorvino listing names "Champagne Blondel, 11 rue du Petit-Trois-Puits, 51500 Trois-Puits" as manufacturer or distributor: **unresolved** | excerpt | signorvino.com (producer page FREDERIC_LEVIN and product pages) |
| Vineyards | 8.5 ha, Premier Cru, in Trois-Puits, Montbré and Cormontreuil | excerpt | signorvino.com |
| Classification | Champagne AOC, Premier Cru, Brut, NV | excerpt | signorvino.com; viniou.com |
| Blend | **not verified**: the brief gives 53% Meunier, 24% Pinot Noir, 23% Chardonnay (label); winepedia.it gives 42% Chardonnay, 36% Pinot Noir, 22% Meunier. No other source. Grapes only on the slide | conflict | winepedia.it. If the back label in hand reads 53/24/23, the percentages can go in `blend` |
| Method | refermented in bottle, chalk cellars about 8 m deep | excerpt | signorvino.com |
| Time on lees | 36 months in winepedia.it only (same page as the disputed blend): left off | conflict | |
| Dosage | not found | | |
| Soil | not found | | |
| ABV | 12.5% | excerpt | signorvino.com; viniou.com |
| Lieu-dit | none | | |
| Producer URL | no official site found; QR to the Signorvino producer page | | signorvino.com/it/en/cantine-vinicole/FREDERIC_LEVIN.html |

Note: a similarly named house, Frédéric Levant, publishes 55% Meunier,
35% Chardonnay, 10% Pinot Noir; it is a different producer.

---

## 3. Federico and Laura

**Étienne Bodet, Clos Durandière, Graippeaux 2024, Saumur blanc**

On the slide: Saumur AOC; 2024; 100% Chenin Blanc; Lieu-dit Les Graippeaux
(the commune and size, Ternay and 1.2 ha, are kept below but not shown);
Soil chalk under a clay-silt layer. Vines, élevage and the 2024 note are
kept below but no longer shown.

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Producer | Étienne Bodet, estate set up at Montreuil-Bellay in 2020 (Maison Bodet-Hérold sparkling since 2017) | excerpt | vintageandvine.com/etienne-bodet; vinsetmillesimes.com |
| Appellation | Saumur AOC (blanc) | excerpt | paramourduvin.com ("Graippeaux AOP Saumur Blanc"); idealwine.com lots |
| Grape | 100% Chenin Blanc | excerpt | several retailers |
| Parcel | Les Graippeaux, 1.2 ha at **Ternay** (the brief says Montreuil-Bellay, which is the estate's base) | excerpt | mareehaute.vin (Les Graippeaux 2024) |
| Vines | massale selection, about 70 years; another source gives plantings of 1953 and 1957 | excerpt | mareehaute.vin; vintageandvine.com |
| Soil | green chalk (craie verte) under a clay-silt layer | excerpt | mareehaute.vin; closdesspiritueux.com |
| Élevage | 2024: 21 months in barrels, mostly 400 L; 2023: about 22 months in 228 to 600 L | excerpt | buveurdevin.com (2024); paramourduvin.com, closdesspiritueux.com (2023) |
| 2024 | "a transition vintage, with grapes from a new parcel added" | excerpt | buveurdevin.com |
| Farming | biodynamic in one retailer text only: left off | excerpt, one source | joliscrus.com |
| ABV | not found | | |
| Lieu-dit | shown as "Parcel": sources call Les Graippeaux a parcel and a parcel cuvée; none calls it a cadastral lieu-dit | | |
| Producer URL | QR target, set by the host on 7 December: mareehaute.vin/en/products/les-graippeaux-2024-etienne-bodet | | |

Brief check: "70-year-old massale selection" confirmed for the parcel;
for 2024 the new parcel means the wine is not only that selection.

---

## 4. Filippo

**Domaine Pierre Labet, Bourgogne Chardonnay Vieilles Vignes 2023**

On the slide: Bourgogne AOC; 2023; 100% Chardonnay; Area Beaune and
Chorey-lès-Beaune (communes, not named parcels, so Area rather than
Lieu-dit).

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Producer | Domaine Pierre Labet, François and Édouard Labet, based in Beaune; élevage in Château de la Tour's cellars inside the Clos de Vougeot | excerpt | comptoirdesmillesimes.com (estate presentation); burgundy-report.com |
| Appellation | Bourgogne AOC | excerpt | decanter.com; jancisrobinson.com tasting 300419 (2023) |
| Parcels | Beaune and Chorey-lès-Beaune, small parcels | excerpt | decanter.com (2018); wine.com |
| Vines | over 50 years | excerpt | wine.com; delectable.com |
| Élevage | barrels; size and new oak vary by vintage (2018: 10% new 350 L; 2020: 350 and 450 L, 30% new; 2021: 10% new). 2023 not found, so no figures on the slide | conflict for 2023 | decanter.com; winehog.org; bibendum.com.au |
| Farming | organic in profiles; 2023 marked certified biodynamic by Jancis Robinson. Left off (could not read the entry) | excerpt | jancisrobinson.com 300419 |
| ABV | not found for 2023 (13% for 2018) | | |
| Soil | not found | | |
| Lieu-dit | none (regional blend) | | |
| Producer URL | QR target, set by the host on 7 December: weibelweine.ch/en/winzer/pierre-labet | | |

---

## 5. Carlo

**Domaine Michel Niellon, Chassagne-Montrachet 1er Cru Les Vergers 2020**

On the slide: Chassagne-Montrachet 1er Cru AOC; 2020; 100% Chardonnay;
Climat Les Vergers, north of the village towards Saint-Aubin; Soil clay and
gravelly limestone; Cellar Michel Coutoux, son-in-law, since 1991.

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Producer | Domaine Michel Niellon, Chassagne-Montrachet; Michel Coutoux co-runs the cellar since 1991; Michel Niellon died in 2020 | excerpt | tastingbook.com; search summary of insideburgundy.com |
| Appellation | Chassagne-Montrachet Premier Cru, climat Les Vergers | excerpt | finevines.com; idealwine.com (2020) |
| Climat | gentler part of the slope north of the village, towards Saint-Aubin | excerpt | finevines.com; firstleaf.com |
| Soil | clay and gravelly limestone | excerpt | finevines.com |
| Vines | planted 2001 in one listing only: left off | excerpt, one source | firstleaf.com |
| Élevage | stainless steel, then small barrels for the end of fermentation and malolactic; 8 to 9 months; 20 to 30% new (importer, 2019 sheet). Domaine-wide 20 to 30% new by cuvée. SommPicks says about a third new | excerpt; 2020 not found | terlato.com; tastingbook.com; sommpicks.com |
| ABV | not found for Les Vergers 2020 (13% for the village 2020) | page (village wine only) | bbr.com |
| Producer URL | QR target, set by the host on 7 December: chassagne-montrachet.com/en/producteurs/domaine-michel-niellon-2/ | | |

---

## 6. Quentin

**Domaine Nicolas Rossignol, Beaune 1er Cru Clos des Mouches 2017**

On the slide: Beaune 1er Cru AOC; 2017; 100% Pinot Noir; Climat Clos des
Mouches, on the slope towards Pommard; Soil clay and limestone over hard
Jurassic limestone; Domaine Volnay, founded 1997.

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Producer | Nicolas Rossignol, fifth generation of a Volnay family; own domaine from 1997 | excerpt | alliancewine.com; leaandsandeman.co.uk |
| Appellation | Beaune Premier Cru, climat Clos des Mouches, red | excerpt | bibendum-wine.co.uk (2017); comptoirdesmillesimes.com |
| Climat | on the hillside, close to Pommard 1er Cru Pézerolles and Épenots | excerpt | comptoirdesmillesimes.com |
| Soil | the domaine: clay and limestone over a hard Jurassic limestone layer; a retailer: red, iron-rich, rolled stones. Domaine text used | excerpt | nicolas-rossignol.com; comptoirdesmillesimes.com |
| Vines | domaine: 20 and 50 years; retailer: about 50 years, one block. Left off (undated, conflicting) | conflict | |
| Vinification, élevage | not found for this cuvée (domaine-wide figures only: 50% whole bunch, 15 to 50% new oak by level) | | bourgogne-info.eu; vinous.com |
| ABV | not found for 2017 | | |
| Producer URL | QR target, set by the host on 7 December: nicolas-rossignol.com/en/home-2/ | | |

The vineyard name is shared with other producers (Drouhin, Chanson hold
parts of Clos des Mouches); sources about them were not used.

---

## 7. Stefania

**Pintia 2021, Bodegas y Viñedos Pintia (Tempos Vega Sicilia)**

On the slide: DO Toro; 2021; 100% Tinta de Toro; Soil sand and rolled
pebbles on Duero terraces; Winery San Román de Hornija, Valladolid.
Altitude, harvest, élevage and ABV are kept below but no longer shown.

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Appellation (brief asked) | **DO Toro** (Denominación de Origen Toro) | excerpt | elcorteingles.es ("Vino tinto Pintia 2021 Toro", D.O. Toro); bodeboca.com |
| Producer | Bodegas y Viñedos Pintia, San Román de Hornija (Valladolid), founded 1997 by Vega Sicilia | excerpt | spanishwinelover.com; vinopremier.com |
| Grape | 100% Tinta de Toro (the local Tempranillo) | excerpt | bodeboca.com; spanishwinelover.com |
| Altitude | about 700 m | excerpt | vinoseleccion.com |
| Soil | poor, stony and sandy; rolled pebbles and alluvial deposits of the Duero's upper terraces | excerpt | vinoseleccion.com; paradegustar.com |
| Vine age | 35 years (Bodeboca) or 40 years (Decantalo): left off | conflict | |
| Harvest | by hand, 11 September to 4 October 2021 | excerpt | bodeboca.com |
| Élevage | French and American oak (Decantalo, Vinissimus). Time: 11 months (one source, 15% steel, barrels and foudres, 75% new), 12 months (Vinissimus), 14 months (Gourmet Hunters): time left off | conflict on time | decantalo.com; vinissimus.com; gourmethunters.com |
| Bottling | April 2023 | excerpt, one source | |
| ABV | 15.0% | excerpt | bodeboca.com |
| Map | Spain (`christmas-night-2026/map_spain.png`), Castilla y León with DO Toro (`christmas-night-2026/map_castilla_y_leon.png`), supplied 7 December | | |
| Producer URL | QR target, set by the host on 7 December: temposvegasicilia.com/es/vino/233/pintia | | |

---

## 8. Francesco

**Luigi Tecce, Poliphemo Riserva Vecchie Vigne 2016**

On the slide: Taurasi Riserva DOCG; 2016; 100% Aglianico; Area
Paternopoli, two parcels, about 1 ha (the parcels are not named, so Area
rather than Lieu-dit; altitude dropped); Soil sandy clay-limestone with
volcanic pyroclastic deposits; Making native yeasts in open chestnut vats,
about 40 days.

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Denomination of the 2016 (brief asked) | **Taurasi Riserva DOCG**. The 2016 is sold as "Poliphemo Vecchie Vigne Taurasi Riserva" | excerpt | bottlebarn.com; shop.tala.wine; tomorrowswine.com |
| Leaving the DOCG | the importer's sheets for 2018 and 2020 name the wine "Poliphemo Viti Vecchie R18 / R20, Campania Aglianico", so the change applies from the 2018 vintage. Decanter still lists the 2018 under Taurasi. Not relevant to the 2016 | excerpt; page (Decanter 2018) | portovino.com tech sheets; decanter.com |
| Grape | 100% Aglianico | page (2018) / excerpt | decanter.com; bottlebarn.com |
| Vineyard | two parcels in Paternopoli, 1 ha, 550 m | excerpt | portovino.com tech sheet |
| Soil | sandy and clay limestone, enriched by pyroclastic deposits | excerpt | portovino.com |
| Vines | 80+ years (importer profile) or 100+ years (tech sheets); slide says "over 80"; raggiera avellinese training | excerpt | portovino.com |
| Vinification | native yeasts, open chestnut vats, about 40 days | excerpt | portovino.com |
| Élevage | 12 months in 500 L tonneaux then 12 months in 50 hL botti on one sheet, other versions longer: vintage not stated, left off | conflict | portovino.com |
| ABV | not found for 2016 (14.5% for 2018) | page (2018) | decanter.com |
| Producer URL | QR target, set by the host on 7 December: triplea.it/it/produttori-vino/luigi-tecce/luigi-tecce-69.html | | |

---

## 9. Quentin

**Château de Fargues 1998, Sauternes AOC**

On the slide: Sauternes AOC; 1998; 80% Sémillon, 20% Sauvignon Blanc; Owners
Lur Saluces family, since 1472; Sugar 125 g/L. Harvest, élevage and ABV are
kept below but no longer shown.

| Field | Value | Grade | Source |
| --- | --- | --- | --- |
| Appellation | Sauternes | page | ventealapropriete.com FAR0001 |
| Owners | Alexandre de Lur Saluces, family owners since 1472 | page | ventealapropriete.com |
| Grapes | 80% Sémillon, 20% Sauvignon Blanc | page | ventealapropriete.com; harrods.com |
| Harvest | four successive passes, 22 September to 28 October | page and excerpt | ventealapropriete.com; chateaudefargues.com/en/?p=2212 |
| Sugar | 125 g/L | excerpt | chateaudefargues.com (1998 page) |
| Acidity | 4.10 g/L | excerpt | chateaudefargues.com |
| Bottles | 25,000 | excerpt | chateaudefargues.com |
| Élevage | official page: three-year-old barrels; retailer: one- and two-year-old barrels, aged 30 months. Slide says only "fermented and aged in barrel" | conflict on detail | chateaudefargues.com; ventealapropriete.com |
| ABV | 13.5% | page and excerpt | ventealapropriete.com; chateaudefargues.com |
| Soil, vineyard size | not found (size given as 15 to 21 ha by different sources) | conflict | |
| Producer URL | QR target, set by the host on 7 December: chateaudefargues.com/ | | |

---

## Maps

Each wine's `maps` list in `_data/christmas_night_2026.yml`, broad to
close, one slide per entry (updated 7 December). Maps are referenced in
place, not copied.

| Wine | Maps, in order | Missing |
| --- | --- | --- |
| 1 | France (`chateauneuf-du-pape-the-reds/map_france.jpg`), Jura (`pinot-noir-across-regions/map_jura.jpg`) | |
| 2 | France, Champagne (`christmas-night-2026/map_champagne.png`), Montagne de Reims (`christmas-night-2026/map_montagne_de_reims.jpg`) | |
| 3 | France, Loire (`saumur-champigny/map_loire.jpg`), Anjou & Saumur (`saumur-champigny/map_anjou_saumur.jpg`) | |
| 4 | France, Burgundy (`bourgogne-chardonnay-brunello/map_bourgogne.jpg`), Côte de Beaune (`.../map_cote_de_beaune.jpg`) | |
| 5 | as 4, then Chassagne-Montrachet · Les Vergers (`christmas-night-2026/map_chassagne_les_vergers.jpg`) | |
| 6 | as 4, then Beaune · Clos des Mouches (`christmas-night-2026/map_beaune_clos_des_mouches.png`) | |
| 7 | Spain (`christmas-night-2026/map_spain.png`), Castilla y León (`christmas-night-2026/map_castilla_y_leon.png`) | |
| 8 | Italy (`bourgogne-chardonnay-brunello/map_italy.png`), Campania (`fiano-horizontal/map_campania.jpg`), Irpinia (`fiano-horizontal/map_irpinia.jpg`) | |
| 9 | France, Bordeaux (`christmas-night-2026/map_bordeaux.jpg`), Sauternes (`christmas-night-2026/map_sauternes_barsac.jpg`) | |

Italy: of the two Italy maps in the repo, `bourgogne-chardonnay-brunello/map_italy.png`
was chosen, as it is drawn like the France map (coloured wine regions,
blue sea, region names); `syrah-rhone-cortona/map_italy.jpg.png` is a
physical map. The Spain, Castilla y León, Champagne, Montagne de Reims,
Bordeaux and Sauternes maps, then the Les Vergers and Clos des Mouches
climat maps, were supplied on 7 December and live in
`assets/tastings/christmas-night-2026/`.

## Corrections to the brief

- Wine 1: 30 months on lees not confirmed (sources range 15 to 48).
- Wine 2: blend percentages not confirmed; a second source disagrees.
- Wine 3: the Graippeaux parcel is at Ternay; Montreuil-Bellay is the estate.
  2024 includes grapes from a new parcel.
- Wine 7: appellation confirmed as DO Toro; grape is Tinta de Toro.
- Wine 8: the 2016 is labelled Taurasi Riserva DOCG; the move to
  "Campania Aglianico" shows from the 2018 vintage.
