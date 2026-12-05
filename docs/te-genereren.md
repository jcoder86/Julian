# Te genereren: de lijst

Wat er aan beeld en geluid gemaakt moet worden als er vissen of kaarten
bijkomen, en hoe het ervoor staat. Nieuwe wensen komen onderaan; wat klaar
is blijft staan, met de datum erbij.

## Ronde van 12 oktober 2026: Frankrijk en de nieuwe vislijsten

Alles hieronder is op 12 oktober 2026 gemaakt en zit in het spel.

### Beeld (Codex, `python scripts/gen_art.py <naam>`)

| Wat | Naam | Klaar |
|---|---|---|
| Kaart Frankrijk: het bergmeer met drijvend ponton | `france` | ja |
| Vangstscherm Frankrijk, Julian & Dirk | `catch-julian-france` | ja |
| Vangstscherm Frankrijk, James & Boaz | `catch-guest-france` | ja |
| Wolken Frankrijk, dichtbij en ver weg | `clouds-france-front-1..2`, `clouds-france-back-1..2` | ja |
| Bewegend water Frankrijk (Veo, betaald) | `python scripts/make_water.py france` | ja |
| Zwartbekgrondel | `fish-goby` | ja |
| Schubkarper (de oude karper leek een graskarper) | `fish-carp` | ja |
| Spiegelkarper | `fish-mirrorcarp` | ja |
| Paling | `fish-eel` | ja |
| Snoek (de grote is zwaarder gebouwd dan de kleine, maar blijft een lange snoek; de eerste poging was te dik) | `fish-pike` | ja |
| Riviergrondel | `fish-gudgeon` | ja |
| Elrits | `fish-minnow` | ja |
| Barbeel | `fish-barbel` | ja |
| Vlagzalm | `fish-grayling` | ja |
| Regenboogforel | `fish-rainbowtrout` | ja |
| Beekridder | `fish-char` | ja |
| Zalm | `fish-salmon` | ja |
| Steur | `fish-sturgeon` | ja |
| Haringhaai (de oude haai was een blauwe haai) | `fish-shark` | ja |

Niet opnieuw gemaakt, want het klopte al: de blauwvintonijn (het plaatje
was al een blauwvin), de bruine forel (de oude "Forel"), de grootbekbaars
(de oude "Forelbaars"), de kopvoorn en de meerval.

De spelersplaatjes van het startscherm (elk duo samen in een bol) zijn niet
geschilderd maar samengesteld uit de bestaande figuren:
`python scripts/make_characters.py badges`.

### Geluid (ElevenLabs, stem Hugo V, zie "De stem bij een vangst")

Een opname, `vissen-3`: per naam "een kleine ...!", "een ...!" en "een
grote ...!!", en daarna de kaartnamen.

| Wat | Gesproken | Klaar |
|---|---|---|
| Nieuw in Naarden-Vesting | zwartbekgrondel, spiegelkarper, paling | ja |
| Nieuw in Frankrijk | riviergrondel, elrits, barbeel, vlagzalm, regenboogforel, beekridder, zalm, steur | ja |
| Preciezere naam | schubkarper (was karper), grootbekbaars (was forelbaars), bruine forel (was forel), blauwvintonijn (was tonijn), haringhaai (was haai) | ja |
| Kaartnamen, bij het kiezen van een kaart | Naarden-Vesting, Frankrijk, Noordzee | ja |

Frankrijk gebruikt voorlopig de achtergrondgeluiden van Naarden-Vesting
(vogels, een plons, kerkklokken in de verte).

## Ronde van 12 oktober 2026 (middag): kunstaas in zoet water, ontsnapte vis

| Wat | Hoe | Klaar |
|---|---|---|
| Kunstaas voor zoet water: spinner, shad en kunstvlieg, elk hangend aan de lijn en liggend | Codex, `fresh-lures`, daarna `python scripts/split_atlas.py lures-fresh` | ja |
| Stem: "Helaas! De vis is ontsnapt!" | ElevenLabs, opname `stem-spel` | ja |

De automatische luistercontrole van deze laatste zin kon eerst niet (het
tegoed van de Gemini-sleutel was op) en is na het aanvullen alsnog gedaan:
verstaan zoals geschreven.

## Nog te doen

Niets.

## Ronde van 20 oktober 2026 (later): exotischer

Op verzoek ("juist de exotische uitschieters zijn het leukst"): vissen die
op andere kaarten al voorkwamen of erop leken eruit, vreemde en kleurige
erin. Alles hieronder is gemaakt en zit in het spel.

| Wat | Hoe | Klaar |
|---|---|---|
| Griekenland erbij: mediterrane papegaaivis, koraalduivel, zwaardvis | Codex, `fish-parrotfish`, `fish-lionfish`, `fish-swordfish` | ja |
| Zuidpool erbij: bijlvis, spookhaai, koningsvis, riemvis | Codex, `fish-hatchetfish`, `fish-chimaera`, `fish-opah`, `fish-oarfish` | ja |
| Zuidpool opnieuw geschilderd, naar de poster: lantaarnvis (met lantaarntje), ijsvis (glazig), draakvis (zwart, hoektanden), plundervis, rotskabeljauw (rood), tandvis | Codex, `fish-<id>` | ja |
| Stem: de zeven nieuwkomers (klein, gewoon, groot) | ElevenLabs, `vissen-7` | ja |
| Stem: "Wow! Een gigantische ...!" voor die zeven | ElevenLabs, `vissen-gigant-4` | ja |

## Ronde van 20 oktober 2026 (avond): de Zuidpool

Alles hieronder is op 20 oktober 2026 gemaakt en zit in het spel.

| Wat | Hoe | Klaar |
|---|---|---|
| Kaart Zuidpool: de rand van het ijs met een iglo en een vuurkorf, pinguins, ijsberen op een schots, ijsbergen | Codex, `antarctica` | ja |
| Vangstscherm Zuidpool, beide duo's | Codex, `catch-julian-antarctica`, `catch-guest-antarctica` | ja |
| Wolken Zuidpool | Codex, `clouds-antarctica-front-1..2`, `clouds-antarctica-back-1..2` | ja |
| Bewegend water en vuur (Veo, betaald) | `python scripts/make_water.py antarctica` | ja |
| Krill en de lichtjig | Codex, `antarctica-baits`, daarna `python scripts/split_atlas.py baits-antarctica` | ja |
| Twaalf vissen: zilvervis, lantaarnvis, makreelijsvis, ijsvis, draakvis, plundervis, puitaal, slakdolf, gemarmerde rotskabeljauw, sterrog, grenadiervis, tandvis | Codex, `fish-<id>` | ja |
| Stem: de twaalf vissen (klein, gewoon, groot) en "Zuidpool!" | ElevenLabs, `vissen-6` | ja |
| Stem: "Wow! Een gigantische ...!" voor die twaalf | ElevenLabs, `vissen-gigant-3` | ja |
| Knisperend vuur (gemengd met de Griekse golfjes), een afbrekende ijsberg | ElevenLabs Sound Effects, `ice-water`, `ice-calving` | ja |

Niet gelukt, en daarom weggelaten: pinguingeluid (kwam uit als schel
gekrijs of als geen vogel) en golfjes speciaal voor het ijs (klonken als
een fontein of als roeien).

## Ronde van 20 oktober 2026: Griekenland

Alles hieronder is op 20 oktober 2026 gemaakt en zit in het spel.

| Wat | Hoe | Klaar |
|---|---|---|
| Kaart Griekenland: de kust vanaf een kalkstenen rots, met een kaap met dennen en een witte kapel, eilanden in de verte | Codex, `greece` | ja |
| Vangstscherm Griekenland, Julian & Dirk en James & Boaz | Codex, `catch-julian-greece`, `catch-guest-greece` | ja |
| Wolken Griekenland | Codex, `clouds-greece-front-1..2`, `clouds-greece-back-1..2` | ja |
| Bewegend water Griekenland (Veo, betaald) | `python scripts/make_water.py greece` | ja |
| Garnaal, inktvis, plug en werpjig | Codex, `greece-baits`, daarna `python scripts/split_atlas.py baits-greece` | ja |
| Tien nieuwe vissen: goudbrasem, witte zeebrasem, harder, gestreepte zeebarbeel, mediterrane horsmakreel, geelstaartbarracuda, bonito, tandbrasem, amberjack, murene | Codex, `fish-<id>` | ja |
| Stem: de tien nieuwe vissen (klein, gewoon, groot) en "Griekenland!" | ElevenLabs, `vissen-5` | ja |
| Stem: "Wow! Een gigantische ...!" voor die tien | ElevenLabs, `vissen-gigant-2` | ja |
| Golfjes tegen de rotsen, cicaden | ElevenLabs Sound Effects, `greece-waves`, `greece-cicadas` | ja |

De klok van de kapel is die van Naarden-Vesting (`lake-bells`): een eigen
kapelklokje kwam bij ElevenLabs steeds uit als rinkelbelletjes.

## Ronde van 13 oktober 2026: gigantische vissen

| Wat | Hoe | Klaar |
|---|---|---|
| Stem: "Wow! Een gigantische ...!" voor alle 35 vissoorten | ElevenLabs, `python scripts/make_voice_atlas.py vissen-gigant` | ja |

Stralen, glinsteringen en de lichtveeg over een gigantische vis zijn geen
plaatjes maar worden door het spel zelf getekend (`addRays`, `addGlints` in
`src/systems/Ui.js`).

## Ronde van 8 november 2026: de Grote oceaan

Het grote eindlevel: vissen vanaf een varende boot. Alles hieronder is op
8 november 2026 gemaakt en zit in het spel.

| Wat | Hoe | Klaar |
|---|---|---|
| Kaart Grote oceaan: het achterdek van een sportvisboot op volle zee | Codex, `ocean` | ja |
| Wolken Grote oceaan | Codex, `clouds-ocean-*` | ja |
| De weegplaats in de haven, de hangweegschaal | Codex, `weigh`, `ui-scale`, daarna `python scripts/make_trophy.py` | ja |
| Julian en James staand en wijzend (Boaz en Dirk hadden al zo'n houding) | Codex, `char-julian-stand`, `char-james-stand`, daarna `make_trophy.py` | ja |
| Vijf sleepazen: rokjeslure, duikplug, ballyhoo, makreel, haaienaas | Codex, `ocean-baits`, daarna `python scripts/split_atlas.py baits-ocean` | ja |
| Elf vissen: goudmakreel, wahoo, geelvintonijn, zeilvis, blauwe marlijn, mako-haai, hamerhaai, tijgerhaai, maanvis, witte haai, walvishaai (de zwaardvis kwam uit Griekenland) | Codex, `fish-<id>` | ja |
| Stem: de elf vissen, "Grote oceaan!" en "Vis aan!" | ElevenLabs, `vissen-8` | ja |
| Stem: "Wow! Een gigantische ...!" voor die elf | ElevenLabs, `vissen-gigant-5` | ja |
| Motoren en kielzog (lus) | ElevenLabs Sound Effects, `ocean-boat` | ja |
| Grote plons, cameraklik, ketting van de weegschaal | ElevenLabs Sound Effects, `python scripts/make_sfx.py` | ja |
| Gillende reel | gemaakt uit het eigen reel-geluid, `make_sfx.py` | ja |
| Muziek: rustig en spannend | ElevenLabs Music, `python scripts/make_music.py` | ja |
| Bewegend water (het kielzog) | Gemini Omni, `python scripts/make_water.py ocean` | ja |

Niet gelukt: een gillende reel uit ElevenLabs (werd een zoemer, een
telefoon, vogels, een ballon of een spuitbus) en een "zware ijzeren
ketting" (werd een sleutelbos; de gebruikte is een krakende veer met een
klap van metaal).

## Ronde van 8 november 2026 (later): de boot logisch

Na het eerste testen: de visstoel stond onder Dirk, de hengels in de
houders stonden precies waar de hengel naar achteren zwaait, en je wierp
dwars van de boot af. Alles hieronder is gemaakt en zit in het spel.

| Wat | Hoe | Klaar |
|---|---|---|
| Nieuw schilderij: de kuip met een leeg dek, de jongens kijken naar de spiegel, het kielzog erachter | Codex, `ocean` (met de indelingsschets `layout-ocean.png`), daarna `make_paintings.py`, `make_sky_mask.py` | ja |
| Bewegend water voor het nieuwe schilderij | Gemini Omni, `python scripts/make_water.py ocean` | ja |
| De vijf sleepazen opnieuw geknipt (de kleine plaatjes hadden een stuk van de grote erbij) | `python scripts/split_atlas.py baits-ocean` | ja |

## Ronde van 8 november 2026 (avond): een echte achterkant, doorlopend water

Na het tweede testen: de schuine hoek leek de voorkant van de boot en sloot
niet aan op het kielzog, en het water bewoog met horten en stoten (de film
van Gemini Omni bewoog twee seconden, sprong, en stond daarna bijna stil).

| Wat | Hoe | Klaar |
|---|---|---|
| Nieuw schilderij: de rechte spiegel dwars door beeld, het kielzog midden erachter | Codex, `ocean` (nieuwe indelingsschets) | ja |
| Bewegend water | Veo 3.1 in ElevenLabs (Image & Video, 1080p, 8 s, begin- en eindbeeld `work/veo-ocean-frame.jpg`), opgeslagen als `work/veo-ocean.mp4`, daarna `python scripts/make_water.py ocean --compose` | ja |

Het Gemini-tegoed was op (8 november 2026): zonder tegoed geen Omni en
geen `listen.py`. Opwaarderen in AI Studio (aistudio.google.com, Billing).

## Ronde van 8 november 2026 (nacht): de weegplaats zonder decor

Bij een grote vis werden de kinderen kleiner maar de koelbox, het touw, de
galg en de weegschaal niet: de verhoudingen klopten niet.

| Wat | Hoe | Klaar |
|---|---|---|
| Weegplaats opnieuw: alleen een leeg dok, de haven in de verte (geen galg, koelbox of touw) | Codex, `weigh` (met de eerste versie, `work/weigh-ocean-v1.png`, als voorbeeld), daarna `make_paintings.py weigh-ocean` | ja |

De weegschaal schaalt nu mee (ongeveer 70 cm), en de ketting loopt door
tot de staart van de vis.

## Ronde van 9 november 2026: vier boten

Op de Grote oceaan is de dobberknop een bootknop. Alles hieronder is gemaakt
en zit in het spel.

| Wat | Hoe | Klaar |
|---|---|---|
| Witte vissersboot, piratenschip (dichte houten reling: door spijlen zou stilstaande zee te zien zijn), speedboot | Codex, `boat-vissersboot`, `boat-piratenschip`, `boat-speedboot`, daarna `python scripts/make_boats.py` | ja |
| Schone schilderijen | `python scripts/make_paintings.py backdrop-ocean-<boot>` | ja |
| Bewegend water per boot (dezelfde film) | `python scripts/make_water.py ocean --compose --painting backdrop-ocean-<boot>` | ja |

## Ronde van 9 november 2026 (middag): meer boot per boot

Na het testen: een strookje stilstaand water boven de reling (bij de andere
boten breder), de kinderen tegen de hoge wand van de vissersboot en het
piratenschip, te weinig eigens aan elke boot, en een bootknop die alleen een
stuk dek liet zien.

| Wat | Hoe | Klaar |
|---|---|---|
| De bovenkant van elke reling gemeten; de zee en de waterfilm tot precies daar | `RAIL_LINES` in `scripts/make_boats.py`, daarna `make_boats.py`, `make_paintings.py`, `make_water.py ocean --compose [--painting ...]` | ja |
| Elke hele boot van buiten, voor de bootknop en het bootmenu | Codex, `boat-icon-<boot>`, daarna `python scripts/make_boat_props.py` | ja |
| Spullen per boot: vechtstoel en wimpel; viskratten, net en meeuwen; schatkist, kanon, piratenvlag en papegaai; koelbox met wakeboard en geblokte vlag | Codex, `prop-<boot>-<ding>`, daarna `python scripts/make_boat_props.py` (een vlag wordt in mast en doek geknipt: alleen het doek wappert) | ja |

## Ronde van 9 november 2026 (avond): een grote aasvis

In plaats van nog een kunstaas (de lichtjig) op de oceaan: een grote
levende aasvis voor de tandbaars, de diepzeehengelvis en de mantarog.

| Wat | Hoe | Klaar |
|---|---|---|
| Grote aasvis (blue runner aan een cirkelhaak), hangend en liggend | Codex, `bait-groteaasvis`, daarna `python scripts/split_atlas.py bait-groteaasvis` | ja |

## Ronde van 9 november 2026: zestien vissen op de Grote oceaan

Het laatste level heeft meer vissen dan de andere: zestien. Zijn bladzijde
in het vissenboek heeft een vierde rij. De vissen van de diepte vang je
met een grote aasvis (de dag ervoor was dat de lichtjig van de Zuidpool,
zie hieronder).

| Wat | Hoe | Klaar |
|---|---|---|
| Orka, mantarog (van boven), diepzeehengelvis, tandbaars | Codex, `fish-orca`, `fish-mantaray`, `fish-anglerfish`, `fish-grouper`, daarna `python scripts/split_atlas.py fish-orca fish-mantaray fish-anglerfish fish-grouper` | ja |
| Stem: "een kleine tandbaars!" enzovoort, voor die vier | ElevenLabs, `vissen-9` | ja |
| Stem: "Wow! Een gigantische ...!" voor die vier | ElevenLabs, `vissen-gigant-6` | ja |

De stemmen zijn niet door Gemini nagekeken (`--check`): het Gemini-tegoed
was op.

## Ronde van 4 december 2026: Boaz vist ook

In het team James & Boaz kan nu ook Boaz de hengel vasthouden (een knop in
het spel wisselt ze). Alles hieronder is gemaakt en zit in het spel.

| Wat | Hoe | Klaar |
|---|---|---|
| Boaz met de hengel op zijn rode viskistje, negen houdingen | Codex, `char-boazrod-<houding>` (eerst `ready`), daarna `python scripts/make_characters.py boazrod` | ja |
| James staand naast Boaz, vier houdingen | Codex, `char-jamesbuddy-<houding>` (eerst `watch`), daarna `python scripts/make_characters.py jamesbuddy` | ja |
| Vangstschermen met Boaz trots met de hengel en James naast hem | Codex, `catch-guest-boaz-<kaart>`, daarna `python scripts/make_paintings.py` | ja |
| De gezichten op de wisselknop | `python scripts/make_characters.py badges` (`angler_james.png`, `angler_boaz.png`) | ja |

## Ronde van 5 december 2026: Ollie erbij

Julians kleine broertje Ollie hoort bij Julian & Dirk; ook Ollie kan vissen
(de wisselknop, net als bij James & Boaz). Dirk is er altijd bij. Julian is
opnieuw geschilderd naar nieuwe foto's (`work/photos/julian-4.jpg`,
`ollie-julian-1/2.jpg`), iets meer zoals hij echt is.

| Wat | Hoe | Klaar |
|---|---|---|
| Julian opnieuw: negen houdingen met hengel en staand voor de weegplaats | Codex, `char-julian-<houding>` (eerst `ready`), `char-julian-stand`, daarna `make_characters.py julian`, `make_trophy.py` | ja |
| Ollie met de hengel op zijn gele viskistje, negen houdingen | Codex, `char-ollierod-<houding>`, daarna `make_characters.py ollierod` | ja |
| Ollie staand naast Julian, Julian staand naast Ollie, elk vier houdingen | Codex, `char-olliebuddy-*`, `char-julianbuddy-*`, daarna `make_characters.py olliebuddy julianbuddy` | ja |
| Vangstschermen met Julian, Ollie en Dirk; en met Ollie trots met de hengel | Codex, `catch-julian-<kaart>`, `catch-julian-ollie-<kaart>`, daarna `make_paintings.py` | ja |
| Teamknop met drie hoofden, gezichten op de wisselknop | `make_characters.py badges` | ja |

