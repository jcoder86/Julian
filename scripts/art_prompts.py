"""
The briefs behind the generated artwork -- one entry per image.

    python scripts/gen_art.py --list            # what can be generated
    python scripts/gen_art.py fish-cod          # (re)generate one image
    python scripts/gen_art.py fish-cod fish-ray # ...or several, side by side

Each entry says where the image goes (`out`), which existing artwork the
image model is shown (`refs`, for layout, composition or style) and what
to paint (`brief`). After generating, run the asset pipeline
(`python scripts/split_atlas.py`, `python scripts/make_sky_mask.py ...`)
as described in docs/art-brief.md.

Keep these in step with the game: a painting's composition (where the pier
is, how high the horizon lies) is matched by numbers in src/data/maps.js.
"""

# ---------------------------------------------------------------------------
# Fish: one strip per species, like assets/raw/fish-catfish.webp
# ---------------------------------------------------------------------------

FISH_STRIP = """\
A sprite sheet for a fishing game, in exactly the same layout and the same
realistic natural-history painting style as the attached reference image
(which shows a catfish).

Subject: {subject}. {view}, with the head on the RIGHT, facing right. Three
specimens in a row from left to right: a small young one, a medium adult
and a large trophy specimen -- each clearly bigger than the one before.

Layout: wide landscape image, about 3:1. Solid flat pure green chroma-key
background (#00FF00) everywhere. Each animal sits inside its own thin white
rectangular outline; the three rectangles stand side by side. The whole
animal -- every fin, the tail, any barbel -- stays well inside its
rectangle and never touches the white line.

No shadows on the background, no water, no text, no labels, no numbers.
Crisp clean edges against the green.{extra}
"""

SIDE = "Side view"
ABOVE = "Seen from directly above (the dark upper side), lying flat"

FISH = {
    "herring":  ("an Atlantic herring (Clupea harengus): slim silver fish, blue-green back, "
                 "single dorsal fin, deeply forked tail", SIDE, ""),
    "whiting":  ("a whiting (Merlangius merlangus): slender cod-family fish, sandy-olive back, "
                 "silver flanks, white belly, three dorsal fins, a small dark spot at the base "
                 "of the pectoral fin", SIDE, ""),
    "mackerel": ("an Atlantic mackerel (Scomber scombrus): blue-green back with dark wavy bars, "
                 "silver belly, small finlets before the forked tail", SIDE, ""),
    "flounder": ("a European flounder (Platichthys flesus): flatfish, oval diamond-shaped body, "
                 "dull olive-brown mottled upper side, both eyes on the upper side, rounded "
                 "tail fin", ABOVE, ""),
    "plaice":   ("a European plaice (Pleuronectes platessa): flatfish, smooth brown upper side "
                 "with bright orange spots, both eyes on the upper side, rounded tail fin",
                 ABOVE, ""),
    "garfish":  ("a garfish (Belone belone): very long, thin, needle-like fish with a long "
                 "pointed beak full of small teeth, green-blue back, silver flanks, dorsal and "
                 "anal fin set far back near the forked tail", SIDE,
                 "\nThe body is drawn straight and horizontal."),
    "seabass":  ("a European sea bass (Dicentrarchus labrax): sturdy silver fish with a "
                 "grey-blue back, a spiny first dorsal fin and a second soft dorsal fin, large "
                 "mouth", SIDE, ""),
    "cod":      ("an Atlantic cod (Gadus morhua): heavy-bodied, olive-brown and speckled with a "
                 "pale lateral line, white belly, three dorsal fins, two anal fins and a single "
                 "barbel under the chin", SIDE, ""),
    "ray":      ("a thornback ray (Raja clavata): kite-shaped flat body with broad pointed "
                 "wings, sandy-brown upper side with darker and lighter blotches and small "
                 "thorns, a thin tail", ABOVE,
                 "\nThe snout points right and the thin tail points left."),
    "conger":   ("a European conger eel (Conger conger): long, thick, muscular, scaleless "
                 "eel-shaped fish, dark slate-grey back, pale belly, one long continuous fin "
                 "along back and tail, large mouth", SIDE,
                 "\nThe body is drawn almost straight and horizontal, with only a gentle curve."),
    "tuna":     ("an Atlantic bluefin tuna (Thunnus thynnus): massive torpedo-shaped body, "
                 "dark metallic blue back, silver-white belly, a row of small yellow finlets, "
                 "crescent-shaped tail", SIDE, ""),
    # The sea's shark is a porbeagle ("haringhaai"), the big shark that does
    # live in the North Sea. (It was painted as a blue shark at first.)
    "shark":    ("a porbeagle shark (Lamna nasus): a stout, heavy, spindle-shaped mackerel "
                 "shark -- thick in the middle, not slender. Dark blue-grey back sharply set "
                 "off from the white belly, a short conical pointed snout, a large black eye, "
                 "five gill slits, a big upright triangular first dorsal fin with a clear "
                 "WHITE patch on its free rear tip, short broad pectoral fins, and a "
                 "crescent-shaped tail with almost equal lobes; mouth slightly open", SIDE, ""),

    # --- The moat of Naarden-Vesting (what joined the first lake fish) ---------
    "goby":     ("a round goby (Neogobius melanostomus): a small, stout bottom fish with a "
                 "big blunt head, thick lips and high-set frog-like eyes; mottled grey-brown "
                 "body with darker blotches, two dorsal fins with a distinct black spot at the "
                 "rear of the first one, large fan-shaped pectoral fins and a rounded tail",
                 SIDE, ""),
    "carp":     ("a common carp of the fully scaled kind (Cyprinus carpio): a deep, heavy, "
                 "high-backed body covered evenly with large, regular golden-bronze scales, "
                 "one long dorsal fin running along most of the back, a thick-lipped "
                 "down-turned mouth with two pairs of barbels, dark olive back, yellowish "
                 "belly and reddish lower fins", SIDE, ""),
    "mirrorcarp": ("a mirror carp (Cyprinus carpio): a deep, heavy, pot-bellied carp whose "
                   "smooth, leathery olive-golden skin is almost scaleless -- only a few very "
                   "large, irregular, shiny mirror-like scales in a row along the back and "
                   "scattered near the tail and behind the gill; one long dorsal fin, a "
                   "thick-lipped mouth with two pairs of barbels", SIDE, ""),
    "eel":      ("a European eel (Anguilla anguilla): a long, slender, snake-like fish, dark "
                 "olive-brown back, yellowish belly, a small head with a slightly protruding "
                 "lower jaw, small pectoral fins and one continuous low fin running along the "
                 "back, around the pointed tail and under the belly", SIDE,
                 "\nThe body is drawn almost straight and horizontal, with only a gentle S-curve."),
    # The pike: the small and the medium one are slim, but a pike of over a
    # metre is a heavy old female, not a long thin one. (The first attempt
    # at that came out as round as a carp: "about five times as long as it
    # is deep" keeps it a pike.)
    "pike":     ("a northern pike (Esox lucius): olive-green body with rows of pale yellow "
                 "oval spots, a long flat duck-bill snout, dorsal and anal fins set far back "
                 "near the tail, reddish-brown dark-barred fins", SIDE,
                 "\nIMPORTANT -- the three differ in BUILD as well as in size. The small and "
                 "the medium one are slim. The large trophy specimen is a big old female of "
                 "well over a metre: noticeably heavier than the others, with a deeper belly "
                 "and a broader head and back -- but still plainly a long, torpedo-shaped "
                 "pike, about five times as long as it is deep. Solid, not round and not "
                 "pot-bellied."),

    # --- The mountain lake in France -------------------------------------------
    "gudgeon":  ("a gudgeon (Gobio gobio): a small, slender, cylindrical bottom fish, "
                 "grey-brown back, silvery flanks with a row of dark round blotches along the "
                 "side, one small barbel at each corner of the down-turned mouth, spotted "
                 "dorsal and tail fins", SIDE, ""),
    "minnow":   ("a common minnow (Phoxinus phoxinus): a very small, slim fish, olive-brown "
                 "back, golden flanks with a row of dark vertical bars merging into a dark "
                 "stripe, pale belly, small rounded fins and tiny scales", SIDE, ""),
    "barbel":   ("a barbel (Barbus barbus): a long, muscular, streamlined river fish with a "
                 "flat belly, olive-bronze back and golden flanks, an underslung fleshy mouth "
                 "with four distinct barbels, a tall pointed dorsal fin, reddish-orange lower "
                 "fins and a forked tail", SIDE, ""),
    "grayling": ("a grayling (Thymallus thymallus): an elegant, slim, silver-grey fish with "
                 "rows of fine dark dots along the flanks, a small mouth, a small adipose fin "
                 "and, above all, a very tall and long sail-like dorsal fin with rows of "
                 "red-purple and dark spots", SIDE, ""),
    "rainbowtrout": ("a rainbow trout (Oncorhynchus mykiss): a silvery trout densely covered "
                     "with small black spots, also all over the dorsal fin and the tail; "
                     "olive-green back and a broad pink-red band along the flank and on the "
                     "gill cover; small adipose fin", SIDE, ""),
    "char":     ("an Arctic char (Salvelinus alpinus): a trout-shaped fish with a dark "
                 "grey-green back sprinkled with pale cream-pink spots, a vivid orange-red "
                 "belly, and orange-red lower fins with a bright white front edge; small "
                 "adipose fin, slightly forked tail", SIDE, ""),
    "salmon":   ("an Atlantic salmon (Salmo salar): a powerful, streamlined, bright silver "
                 "fish with a blue-grey back, a few small black x-shaped spots above the "
                 "lateral line, a narrow tail wrist, a slightly forked tail and a small "
                 "adipose fin; the large one has a slightly hooked lower jaw", SIDE, ""),
    "sturgeon": ("a European sea sturgeon (Acipenser sturio): a very long, armoured, "
                 "prehistoric-looking fish with five rows of pale bony plates along the body, "
                 "a long pointed snout with four barbels in front of an underslung mouth, "
                 "olive-grey back, pale belly, and a shark-like tail with a much longer upper "
                 "lobe", SIDE,
                 "\nThe body is drawn straight and horizontal."),
}

# The fish of the rocky Greek coast (map "greece", October 2026). The sea
# bass and the garfish are the North Sea's own strips.
FISH.update({
    "gilthead": ("a gilthead sea bream (Sparus aurata): a deep, oval, silver-grey sea bream "
                 "with a steep forehead, a bright GOLDEN band across the forehead between the "
                 "eyes, a dark blotch at the top of the gill cover, thin dark lengthwise lines "
                 "along the sides and a dark-edged forked tail", SIDE, ""),
    "whitebream": ("a white sea bream (Diplodus sargus): an oval, flattened, bright silver "
                   "sea bream with eight or nine faint dark VERTICAL bars, a black saddle spot "
                   "on the tail stalk, a black-edged forked tail and a small mouth with thick "
                   "lips", SIDE, ""),
    "mullet": ("a thicklip grey mullet (Chelon labrosus): a long, torpedo-shaped fish with a "
               "broad flat head, a thick upper lip and a small mouth, blue-grey back, silver "
               "sides with faint dark lengthwise stripes, two separate small dorsal fins and a "
               "forked tail", SIDE, ""),
    "redmullet": ("a striped red mullet (Mullus surmuletus): a small, elongated, ROSY-RED fish "
                  "with a steep head profile, two long whisker-like barbels under the chin, "
                  "a few yellow lengthwise stripes along the side and a first dorsal fin with "
                  "dark stripes", SIDE, ""),
    "horsemackerel": ("a Mediterranean horse mackerel (Trachurus mediterraneus): a slender, "
                      "streamlined silvery fish with a blue-green back, a LARGE eye, a row of "
                      "hard bony scutes along the lateral line that dips down halfway, a small "
                      "dark spot on the gill cover and a deeply forked tail", SIDE, ""),
    "barracuda": ("a yellowmouth barracuda (Sphyraena viridensis): a long, slender, "
                  "torpedo-shaped predator with a long pointed head, a jutting lower jaw and "
                  "sharp fang-like teeth, silver with irregular dark vertical bars on the upper "
                  "half of the body, two widely separated dorsal fins and a yellowish forked "
                  "tail", SIDE, "\nThe body is drawn straight and horizontal."),
    "bonito": ("an Atlantic bonito (Sarda sarda): a streamlined, tuna-like fish, steel-blue "
               "back with dark STRIPES running obliquely down and forward, a silvery-white "
               "belly, a row of small finlets before the deeply forked crescent tail", SIDE, ""),
    "dentex": ("a common dentex (Dentex dentex): a big, robust, deep-bodied sea bream, "
               "pinkish-bronze to grey-silver with many small blue spots on the upper body, a "
               "large head with strong canine teeth visible at the front of the jaws; the "
               "large trophy specimen has a noticeably steeper, humped forehead", SIDE, ""),
    "amberjack": ("a greater amberjack (Seriola dumerili): a powerful, elongated, "
                  "deep-chested jack with an olive-blue back, silver sides and belly, an "
                  "AMBER-YELLOW stripe along the side from the eye to the tail, a dark diagonal "
                  "band through the eye, and a big forked tail", SIDE, ""),
    "moray": ("a Mediterranean moray (Muraena helena): a long, thick, snake-like, scaleless "
              "eel without pectoral fins, dark chocolate-brown densely marbled and speckled "
              "with yellow-cream spots, a slightly open mouth with small sharp teeth and a "
              "small eye; the low fin runs along back and belly into the pointed tail", SIDE,
              "\nThe body is drawn straight and horizontal, with at most a gentle wave."),
    # October 2026, second round: the Greek coast gets three fish that look
    # like nothing else in the game (instead of the North Sea's sea bass and
    # garfish and the tuna-like bonito).
    "parrotfish": ("a Mediterranean parrotfish (Sparisoma cretense), a female in her bright "
                   "colours: an oval, robust fish with large scales, a vivid SCARLET-RED head "
                   "and body, a broad steel-grey band over the back, a bright YELLOW saddle "
                   "patch behind the head, and a small beak-like mouth of fused teeth",
                   SIDE, ""),
    "lionfish": ("a devil firefish / lionfish (Pterois miles): a spectacular fish banded all "
                 "over in red-brown and white zebra stripes, with a FAN of very long, separate, "
                 "feathery venomous spines on its back and huge wing-like striped pectoral "
                 "fins spread wide, little fleshy tentacles above the eyes", SIDE,
                 "\nAll spines and fins stay inside the box."),
    "swordfish": ("a broadbill swordfish (Xiphias gladius): a huge, powerful, streamlined "
                  "fish with a very long, flat, sword-like bill -- a third of its length --, a "
                  "big eye, a tall, rigid, sickle-shaped first dorsal fin, dark bronze-purple "
                  "back, silvery-grey belly, and a big crescent tail", SIDE,
                  "\nThe body and the sword are drawn straight and horizontal."),
})


# The big ocean (map "ocean", November 2026): the giants of the open sea,
# fished from a boat -- the game's last, biggest level. (The swordfish is
# the Greek coast's strip.)
FISH.update({
    "mahimahi": ("a mahi-mahi / common dolphinfish (Coryphaena hippurus), a big bull: a "
                 "steep, very high, blunt square forehead, one long dorsal fin running from "
                 "the head all the way to the tail, a dazzling GOLDEN-YELLOW and green-blue "
                 "body sprinkled with bright blue spots, and a deeply forked tail", SIDE, ""),
    "wahoo": ("a wahoo (Acanthocybium solandri): a long, slim, torpedo-shaped speed fish with "
              "a long, pointed, beak-like snout full of small teeth, an iridescent steel-blue "
              "back, silver sides with vivid electric-blue vertical TIGER STRIPES, small "
              "finlets and a sickle-shaped tail", SIDE,
              "\nThe body is drawn straight and horizontal."),
    "yellowfin": ("a yellowfin tuna (Thunnus albacares): a powerful, torpedo-shaped tuna with "
                  "a dark metallic blue back, silver belly, a golden-yellow stripe along the "
                  "side, and very long, bright YELLOW second dorsal and anal fins that sweep "
                  "back like sickles; yellow finlets and a crescent tail", SIDE, ""),
    "sailfish": ("an Indo-Pacific sailfish (Istiophorus platypterus): a slim billfish with a "
                 "long spear-like bill and an ENORMOUS, tall, SAIL-like dorsal fin raised "
                 "high along its back, cobalt blue with dark spots in the sail, vertical rows "
                 "of light-blue dots on its silver-blue sides, a deeply forked tail", SIDE,
                 "\nThe body and the bill are drawn straight and horizontal."),
    "bluemarlin": ("a blue marlin (Makaira nigricans): a massive, powerful billfish with a "
                   "long spear bill, a cobalt-blue back with pale blue vertical stripes, a "
                   "silver-white belly, a pointed dorsal fin and a huge crescent tail", SIDE,
                   "\nThe body and the bill are drawn straight and horizontal."),
    "mako": ("a shortfin mako shark (Isurus oxyrinchus): a sleek, streamlined shark, "
             "metallic INDIGO-blue on top and snow-white below, a pointed conical snout, a big "
             "black eye, long curved dagger-like teeth showing in a slightly open mouth, and a "
             "crescent tail with nearly equal lobes", SIDE, ""),
    "hammerhead": ("a great hammerhead shark (Sphyrna mokarran): a big bronze-grey shark with "
                   "the iconic wide, flat, HAMMER-shaped head with an eye at each end, a very "
                   "tall, sickle-shaped first dorsal fin and a white belly", SIDE,
                   "\nSeen from the side and a little from above, so that the hammer-shaped "
                   "head shows clearly."),
    "tigershark": ("a tiger shark (Galeocerdo cuvier): a huge, heavy-bodied shark with a broad, "
                   "blunt, square snout, a grey-brown back with dark TIGER STRIPES and "
                   "blotches, a white belly and a long upper tail lobe", SIDE, ""),
    "whiteshark": ("a great white shark (Carcharodon carcharias): a massive, torpedo-shaped "
                   "shark, slate-grey on top sharply set off from a pure white belly, a "
                   "conical snout, a black eye, rows of big serrated triangular teeth in a "
                   "half-open mouth, a tall triangular dorsal fin and a crescent tail", SIDE, ""),
    "sunfish": ("an ocean sunfish (Mola mola): an enormous, flat, ROUND, disc-shaped fish that "
                "looks like a giant head with fins -- very tall dorsal and anal fins set far "
                "back, no real tail but a short wavy frill, rough silvery-grey skin with pale "
                "mottling, a small round open mouth and a big eye", SIDE, ""),
    "whaleshark": ("a whale shark (Rhincodon typus), the biggest fish in the world: a gigantic, "
                   "gentle shark with a very wide, flat head and a huge wide mouth right at the "
                   "front, a dark blue-grey back covered in a pattern of white SPOTS and pale "
                   "stripes, ridges along its sides, a white belly and a tall crescent tail",
                   SIDE, "\nThe body is drawn straight and horizontal."),
    # Four more for the big ocean (November 2026): it shows off with
    # sixteen fish instead of twelve.
    "orca": ("an orca / killer whale (Orcinus orca), a big bull: a huge, sleek, powerful "
             "black-and-white sea animal with a glossy jet-black back and sides, a pure "
             "white belly and chin, the white oval patch behind the eye, a grey saddle "
             "patch behind the very tall, straight, triangular dorsal fin, broad paddle-"
             "shaped flippers and a wide horizontal tail fluke", SIDE,
             "\nThe body is drawn straight and horizontal, the head on the right."),
    "mantaray": ("a giant oceanic manta ray (Mobula birostris): an enormous, graceful, flat "
                 "ray with huge, broad, pointed wings, a jet-black upper side with a white "
                 "shoulder patch on each side of the head, the two curled horn-like head fins "
                 "in front of its wide mouth, and a short thin tail", ABOVE,
                 "\nThe head points right and the short tail points left; the wings spread "
                 "wide up and down."),
    "anglerfish": ("a deep-sea anglerfish (Melanocetus johnsonii): a strange, round, "
                   "glossy BLACK deep-sea fish with a huge gaping mouth full of long, thin, "
                   "glassy needle teeth, tiny eyes, small dark fins and, on a long thin "
                   "stalk growing from its head, a bright GLOWING blue-white lantern bulb that "
                   "dangles in front of its mouth", SIDE,
                   "\nThe glowing lure on its stalk is clearly visible above and in front of the head."),
    "grouper": ("a giant grouper (Epinephelus lanceolatus), a huge old one: a massive, heavy, "
                "deep-bodied fish with an enormous wide mouth and a jutting lower jaw, small "
                "eyes, thick lips, mottled olive-brown and greyish skin with yellow spots and "
                "dark blotches, rounded fins and a big rounded tail", SIDE, ""),
})

# The fish of the ice at the South Pole (map "antarctica", October 2026).
# All are real Antarctic species; the game calls them by their own name
# only ("Tandvis", not "Antarctische tandvis").
FISH.update({
    "toothfish": ("an Antarctic toothfish (Dissostichus mawsoni): a huge, heavy, elongated "
                  "cod-like fish, dark grey-brown to blackish with a faint mottled pattern, "
                  "a large broad head with a big mouth and small sharp teeth, a large eye, "
                  "two dorsal fins (the second one long), a long anal fin and a broad, "
                  "almost square tail", SIDE, ""),
    "icefish": ("a blackfin icefish (Chaenocephalus aceratus), the fish with clear blood: a "
                "ghostly, almost translucent pale whitish-grey fish with faint darker bands, "
                "a long, flat, crocodile-like head with a big toothy jaw, a large eye, and "
                "very large, fan-shaped BLACKISH pectoral and pelvic fins; a dark first "
                "dorsal fin and a long second one", SIDE, ""),
    "mackerelicefish": ("a mackerel icefish (Champsocephalus gunnari): a slim, silvery, "
                        "semi-translucent icefish with a long, pointed, flat crocodile-like "
                        "snout, a large eye, pale silver-grey sides with faint dark vertical "
                        "bars, a tall first dorsal fin, a long second dorsal fin and a "
                        "slightly forked tail", SIDE, ""),
    "dragonfish": ("an Antarctic dragonfish (Parachaenichthys charcoti): a long, slender, "
                   "cylindrical bottom fish with a long, flat, duck-bill-like snout and a "
                   "jutting lower jaw, a single long soft dorsal fin and a long anal fin, "
                   "olive-brown back with dark mottled saddles, a pale belly and a rounded "
                   "tail", SIDE, "\nThe body is drawn straight and horizontal."),
    "plunderfish": ("a barbeled plunderfish (Pogonophryne): a squat, chunky bottom fish with "
                    "a huge, broad, flat head and a wide mouth, a fleshy barbel hanging from "
                    "the chin, a short spiny first dorsal fin, big fan-like pectoral fins, "
                    "dark brown-grey body richly blotched and marbled with paler spots",
                    SIDE, ""),
    "silverfish": ("an Antarctic silverfish (Pleuragramma antarcticum): a small, slim, "
                   "herring-like schooling fish with a translucent, glittering silvery body "
                   "with a faint pinkish tinge, a large eye, a small pointed head and a forked "
                   "tail", SIDE, ""),
    "snailfish": ("an Antarctic snailfish (Paraliparis): a soft, tadpole-shaped, jelly-like "
                  "fish with a big round head, a small eye and a body that tapers into a long "
                  "thin tail; loose, smooth, translucent PINKISH-lilac skin without scales, "
                  "long soft dorsal and anal fins that run into the tail fin", SIDE, ""),
    "eelpout": ("an Antarctic eelpout (Lycodichthys dearborni): an eel-like, elongated fish "
                "with a big blunt head, fleshy lips, small eyes and large pectoral fins; the "
                "long dorsal and anal fins run together around the pointed tail; mottled "
                "grey-brown with darker blotches and a pale belly", SIDE,
                "\nThe body is drawn straight and horizontal, with at most a gentle wave."),
    "skate": ("an Antarctic starry skate (Amblyraja georgiana): kite-shaped flat body with "
              "broad wings, grey-brown upper side scattered with small pale and dark spots, "
              "a row of sharp thorns along the middle of the back and the tail, a thin tail",
              ABOVE, "\nThe snout points right and the thin tail points left."),
    "rockcod": ("a marbled rockcod (Notothenia rossii): a robust, heavy-bodied fish with a "
                "big head, a wide mouth with thick lips and a large eye, olive-brown to "
                "bronze MARBLED all over with darker irregular blotches and a golden sheen, "
                "two dorsal fins, broad pectoral fins and a rounded tail", SIDE, ""),
    "lanternfish": ("an Antarctic lanternfish (Electrona antarctica): a small, rather deep "
                    "bodied fish with a VERY large eye, a dark blue-black back, silvery sides, "
                    "and rows of small round glowing light organs along the belly and the "
                    "flanks, shining pale blue; a small adipose fin and a forked tail", SIDE, ""),
    "grenadier": ("an Antarctic grenadier (Macrourus whitsoni): a rattail -- a big head with "
                  "large eyes, a ridged snout and an underslung mouth with a short chin "
                  "barbel, a tall pointed first dorsal fin, and a body that tapers into a "
                  "very long, thin, pointed rat-like tail without a tail fin; grey-brown "
                  "with a silvery sheen", SIDE, "\nThe body is drawn straight and horizontal."),
})

# October 2026, second round: the South Pole made stranger, after the poster
# the user showed ("juist de exotische uitschieters zijn het leukst"). These
# replace the first paintings of the same ids, and four newcomers take the
# places of fish that looked like those of other maps.
FISH.update({
    "toothfish": ("an Antarctic toothfish (Dissostichus mawsoni), a fearsome deep-water "
                  "giant: a massive, heavy, elongated body, dark slate-grey to almost black "
                  "with a faint marbling, a huge head with a big GAPING mouth showing rows of "
                  "sharp teeth, a large pale eye, two dorsal fins (the second long), a long "
                  "anal fin and a broad tail", SIDE, ""),
    "icefish": ("a blackfin icefish (Chaenocephalus aceratus), the ghost of the ice: its "
                "body is almost TRANSPARENT and glassy white -- its blood is clear, not red "
                "--, so the pale backbone and the fine ribs show faintly through it; a long, "
                "flat, crocodile-like head with a big toothy jaw, a large dark eye, and very "
                "large, fan-shaped, smoky black pectoral and pelvic fins", SIDE, ""),
    "dragonfish": ("a black dragonfish (Idiacanthus atlanticus) of the deep Southern Ocean: "
                   "a long, slender, eel-like, JET-BLACK body with rows of tiny glowing "
                   "blue-violet light organs along its sides, a huge mouth full of long, "
                   "needle-sharp, curved fangs, and a long barbel hanging from its chin with "
                   "a glowing blue bulb at the end", SIDE,
                   "\nThe body is drawn straight and horizontal, with at most a gentle wave."),
    "plunderfish": ("a spiny barbeled plunderfish (Pogonophryne) from the deep: a squat, "
                    "warty little monster with an enormous broad head, a HUGE gaping mouth "
                    "full of small teeth, a thick fleshy barbel on the chin, spiky dorsal "
                    "fins, big fan-like pectoral fins, and a mottled brown body covered in "
                    "pale warts and bumps", SIDE, ""),
    "rockcod": ("a marbled rockcod, painted as a striking reef-like fish: a robust body with "
                "a big head, a wide mouth with thick lips and a large eye, a vivid RED-ORANGE "
                "colour boldly marbled with cream-white blotches, a tall spiny first dorsal "
                "fin, and spiky red fins", SIDE, ""),
    "lanternfish": ("a deep-sea lanternfish with a LANTERN: a slim, dark blue-black fish with "
                    "a very large shining eye, silvery flanks with rows of small round glowing "
                    "blue light spots, and -- its trademark -- a thin stalk growing from its "
                    "forehead that ends in a little glowing bulb of pale blue light, like a "
                    "lantern held out in front", SIDE, ""),
    "hatchetfish": ("a deep-sea hatchetfish (Argyropelecus): a tiny, extremely flat, deep and "
                    "short fish shaped like the blade of a hatchet, bright mirror-SILVER, with "
                    "big tubular eyes looking upward, a row of glowing blue light organs along "
                    "its sharp belly edge and a thin tail stalk", SIDE, ""),
    "chimaera": ("a ghost shark (a chimaera, Hydrolagus): a smooth, scaleless, pale "
                 "silvery-lilac fish with HUGE glowing green eyes, a rounded rabbit-like "
                 "snout with plate-like front teeth, big wing-like pectoral fins, a tall "
                 "spine in front of the first dorsal fin, and a body that tapers into a "
                 "long, thin whip of a tail", SIDE,
                 "\nThe body is drawn straight and horizontal."),
    "opah": ("a southern opah (Lampris immaculatus): a big, ROUND, disc-shaped fish, its "
             "body deep blue-silver above shading to rosy pink below, without spots, with "
             "bright CRIMSON-red fins, lips and jaws, a large golden eye and a tall "
             "sickle-shaped red dorsal fin", SIDE, ""),
    "oarfish": ("a giant oarfish (Regalecus glesne), the sea serpent: an extremely long, "
                "flat, ribbon-like silver body with a few faint dark streaks, a bright "
                "CRIMSON crest of long rays rising from the top of its head, a red dorsal fin "
                "running the whole length of its back, and two long red oar-like pelvic fin "
                "rays below the head", SIDE,
                "\nThe ribbon of a body is drawn straight and horizontal, filling its box from "
                "end to end."),
})

# ---------------------------------------------------------------------------
# Paintings
# ---------------------------------------------------------------------------

SEA_BACKDROP = """\
Repaint the attached lake scene as a view over the open sea from a stone
harbour pier. Keep the same camera position, the same composition and the
same rich, detailed painting style as the reference.

THE PIER. In the lower-left corner, exactly where the wooden jetty is in
the reference -- same position, same size, same viewing angle, same
footprint -- there is now the end of a massive STONE harbour pier: big
weathered grey granite blocks with mortar joints, a flat top surface of
worn stone paving, one rusty iron mooring bollard near the far corner,
seaweed and barnacles on the wall at the waterline. The wall goes straight
down into the sea. The middle of the top surface stays clear and empty (a
boy and a dog are added there later).

THE SEA. Everything else is open sea: deep blue-green water with a gentle
swell, small white-capped waves, soft foam where the water meets the stone.
The sea fills the picture up to a HIGH, perfectly straight, level horizon
that lies about one quarter of the way down from the top edge. No land in
the water, no rocks, no boats.

THE SKY. Clear blue with NO clouds at all, only a soft lighter haze just
above the horizon. A small red-and-white lighthouse on a low distant stone
breakwater at the far right, sitting on the horizon. Nothing else.

No people, no animals, no birds, no text. Bright summer daylight.
4:3 landscape.
"""

SEA_CATCH = """\
Repaint the attached top-down scene so that it takes place on a STONE
harbour pier by the sea. Keep the composition, the camera and the boy
exactly as they are: the same boy with the same face, clothes and pose,
sitting in the same spot in the upper-left, the same size, the same warm
light and the same painting style.

Replace the wooden planks with the top of a stone quay: large, flat, worn
granite paving slabs with clear joints, slightly damp here and there. The
big empty area in the middle and the lower half stays clear and uncluttered
(a caught fish is placed there later).

Replace the pond at the top with seawater: deep blue-green sea with small
waves and white foam lapping against the stone edge. No lily pads, no
pond plants.

Replace the wooden corner posts with rusty iron mooring bollards, and the
grass and plants along the sides with stone edging, a thick coiled mooring
rope and a little seaweed.

Keep the fishing rod lying at the left and the landing net lying at the
right. No text. 4:3 landscape.
"""

NAARDEN_BACKDROP = """\
Repaint the attached lake scene as the moat of Naarden-Vesting, the
17th-century Dutch star-fortress town. Keep the same camera position, the
same composition and the same rich, detailed painting style as the
reference.

KEEP EXACTLY AS IN THE REFERENCE: the wooden jetty in the lower-left corner
(same position, same size, same angle, same planks and posts); the area
covered by water; the clear shallow water with stones in the foreground;
and the height of the far bank -- the far edge of the water stays at the
same height across the whole width of the picture, about 40% down from the
top. The left bank keeps its shape and position.

REPLACE the pine forest and the mountains on the far side with
Naarden-Vesting: long, low, slanting red-brick fortress walls and bastions
rising straight out of the moat, topped with green grass ramparts and big
leafy trees; behind them old Dutch brick houses with red tiled roofs; and
as the landmark the tall square brick tower and long roof of the Grote
Kerk. At the far right a brick town gate with a small arched bridge. The
walls and trees are softly reflected in calm green-blue moat water.

On the left bank: reeds, bushes and a grassy rampart instead of pine trees.

Sky: clear blue with NO clouds at all.

No people, no animals, no boats, no text. Late-afternoon summer light.
4:3 landscape.
"""

FRANCE_BACKDROP = """\
Repaint the attached mountain-lake scene as a lake in the French Alps on a
summer afternoon -- the same place, made richer. Keep the same camera
position, the same composition and the same rich, detailed painting style
as the reference.

KEEP EXACTLY AS IN THE REFERENCE: the area covered by water -- the far edge
of the water stays at the same height across the whole width of the
picture, about 40% down from the top; the clear shallow water with stones
in the foreground; the snowy mountain range; the shape and position of the
left bank.

REPLACE THE JETTY in the lower-left corner by a different kind of landing
stage, in the same place and of about the same size: a FLOATING PONTOON. A
flat deck of pale, sun-bleached planks lies on big wooden wine barrels that
float in the water; it is moored with thick rope to two tall wooden mooring
poles painted with faded blue, white and red rings. The deck is flat and
empty and seen from the same angle as the old jetty; its left and lower
edges run off the picture.

ADD, on the far shore, what makes this France: a small old village of pale
stone houses with terracotta roofs and blue shutters and a slender church
spire; a little chateau with round, pointed-roofed towers on a hill above
it; an old stone bridge with arches where a stream runs into the lake;
tall slim poplars and a few dark cypresses among the pines; a field of
purple lavender and a strip of yellow sunflowers on the slope. On the left
bank a small blue wooden rowing boat lies pulled up among the reeds.
Everything is softly reflected in the calm blue-green water.

Sky: clear blue with NO clouds at all.

No people, no animals, no text, no flags. Late-afternoon summer light.
4:3 landscape.
"""

GREECE_BACKDROP = """\
Repaint the FIRST reference image (a view over the sea from a stone pier)
as a rocky coast in Greece on a hot, bright summer day. Keep the same
camera position, the same composition and the same rich, detailed painting
style as the first reference. The SECOND reference is a photo of the
place: take its atmosphere, its light and its colours from it.

THE ROCK. In the lower-left corner, exactly where the stone pier is in the
first reference -- same position, same size, same viewing angle, same
footprint -- there is now a natural ledge of pale, weathered LIMESTONE:
sun-bleached cream and light grey, with cracks, little hollows, a few dry
tufts of grass, its top flat enough to sit on. Its front drops off in
rough natural steps into the sea; at the waterline the rock is darker with
a fringe of green weed. The flat middle of its top stays clear and empty
(a boy and a dog are added there later).

THE WATER. Crystal clear. Near the rocks it is bright TURQUOISE, with pale
rock, sand and dark patches of sea grass shining through; further out it
becomes deep, saturated Mediterranean blue. Calm, with a gentle ripple and
small sparkles of sunlight; a touch of white foam only right at the rocks.

THE COAST. On the left, going back into the distance and taking up no more
than the left fifth of the picture above the rock: a low rocky headland of
pale limestone with umbrella pines and dark cypresses, and among them a
few white, flat-roofed houses; on the point a tiny white chapel with a
small red dome. All the rest of the picture is open water.

THE HORIZON. A HIGH, perfectly level horizon about one quarter of the way
down from the top edge, with long, low, hazy blue-grey islands and
mountains on it, as in the photo.

THE SKY. Clear blue with NO clouds at all, a soft pale haze just above the
islands.

No people, no animals, no boats, no text. Bright midday summer light.
4:3 landscape.
"""

ANTARCTICA_BACKDROP = """\
Repaint the attached picture (a view over the sea from a rock on a coast)
as the ICE of Antarctica on a bright, clear polar day. Keep the same camera
position, the same composition and the same rich, detailed painting style.

THE ICE EDGE. In the lower-left corner, exactly where the rock is in the
reference -- same position, same size, same viewing angle, same footprint
-- there is now the edge of a thick, flat sheet of ice covered in packed,
wind-sculpted white snow. Its top is level and smooth. Its front drops
into the sea as a low cliff of glassy blue-white ice with a few icicles;
at the waterline the ice glows turquoise.

THE CAMP. Right at the LEFT edge of the picture, on the ice and partly cut
off by the frame: a small round IGLOO of snow blocks with a dark arched
entrance. In the bottom-left corner, in front of the igloo and close to the
viewer, a small cheerful CAMPFIRE in a round black iron fire bowl standing
on three short legs on the snow, with a few logs and bright orange flames,
a warm orange glow on the snow around it and a thin wisp of grey smoke
rising. Between the igloo and the cliff edge, the flat middle of the ice
stays clear and empty (two children and a dog are added there later):
nothing in the area from one tenth to one third of the width, at the
height of the ice top.

THE WATER. Dark, deep, icy blue-teal, calm, with a gentle ripple and a few
sparkles of sunlight; near the ice edge it is clearer and turquoise. Only a
few small chunks of floating ice. All the open water stays open.

FURTHER OUT. On the left, in the middle distance, a low snowy shore of ice
with a group of about eight EMPEROR PENGUINS standing together, one fluffy
grey chick among them. On the right, in the middle distance, a flat white
ice floe with two POLAR BEARS on it, a mother and a cub. A few big, white
and blue icebergs scattered further out. Small, as far away as they are.

THE HORIZON. A HIGH, level horizon about one quarter of the way down from
the top edge, with a long line of white glaciers and snowy mountains on it.

THE SKY. Clear, pale polar blue with NO clouds at all, a soft golden glow
low down from a low sun.

No ships, no people, no text. 4:3 landscape.
"""

OCEAN_BACKDROP = """\
A painting for a children's fishing game, in exactly the same rich,
detailed, warm painting style as the FIRST attached image: the OPEN
OCEAN, seen from the open back deck (the cockpit) of a white big-game
sport-fishing boat that is sailing at speed.

The SECOND attached image is a LAYOUT GUIDE made of flat colour blocks.
Follow it exactly for WHERE everything is -- the horizon, the deck, the
boat's walls, the wake -- but paint everything for real: nothing of the
guide's flat colours or straight block edges may show.
- light blue (top): the sky
- dark blue: the open ocean
- white: the boat's wake
- tan: the teak deck of the cockpit
- light grey: the boat's white fibreglass walls
- pink: part of the teak deck that must stay COMPLETELY EMPTY (two
  children and a dog are added there later)

THE BOAT. We stand in the cockpit and look straight back over the STERN
of the boat. The stern is the boat's flat, square back wall (the
transom): a white fibreglass wall with a varnished teak cap rail that runs
STRAIGHT ACROSS the picture from left to right, level, as in the guide --
clearly the back of the boat, not a pointed bow and not a corner. In its
middle a small flush transom door; two empty chrome rod-holder tubes set
into the cap rail. At the far left and right edges the boat's two sides
come toward us. In front of the stern the clean, empty teak deck fills
the bottom of the picture: fine planks, a flush hatch, a chrome deck
drain. NOTHING stands on the deck: no fighting chair, no rods, no poles,
no outriggers, no buckets, no ropes, no people. Nothing rises above the
stern or the sides.

THE WAKE. Directly behind the MIDDLE of the stern, where the propellers
are, the sea is churned into a broad trail of boiling WHITE FOAM and pale
turquoise bubbling water that starts right at the stern and streams
straight back, away from us, to the horizon, narrowing and fading with
distance, exactly as in the guide: the boat is clearly moving fast,
straight ahead, away from where the wake goes.

THE OCEAN. Deep, saturated cobalt and ultramarine blue tropical ocean
everywhere else, with long swells, small white caps and dazzling sparkles
of sunlight.

FAR AWAY. A HIGH, level horizon about one fifth of the way down from the
top edge, exactly where the guide has it; on it, small and far, a green
tropical island with a volcano in the left half, and a flock of seabirds
diving over the water far away in the right half.

THE SKY. Clear, bright tropical blue with NO clouds at all, hazy just
above the horizon.

No people, no animals, no other boats, no text. 4:3 landscape.
"""

# The other boats of the big ocean (src/data/boats.js): the same picture,
# only the boat repainted. Above the back rail the sea is taken from the
# first painting afterwards anyway (scripts/make_boats.py), so that one
# water film, one fishing area and one set of places fit every boat.
BOAT_VARIANT = """\
Repaint ONLY the boat in the FIRST attached picture, in exactly the same
rich, detailed, warm painting style. Everything above the boat's back rail
-- the sky, the island, the sea and the wake -- stays EXACTLY as it is.
The back rail itself stays at exactly the same height and position,
straight across the picture, as in the first picture and in the layout
guide (the SECOND attached picture: light grey = the boat's walls, tan =
its deck, pink = deck that must stay empty). We still look straight back
over the stern from the deck; the deck fills the bottom of the picture.
The deck is completely EMPTY -- nothing stands on it (two children and a
dog are added there later); anything the boat has hangs on or is built
into its walls. Nothing rises above the back rail anywhere.

The boat is now {boat}

No people, no animals, no text, no letters, no numbers. 4:3 landscape.
"""

BOATS = {
    "vissersboot": (
        "a sturdy, cheerful classic WHITE FISHING BOAT: a white-painted "
        "wooden hull with a bright blue band along the top of the back wall, "
        "a simple scrubbed light wooden cap rail, a deck of worn, pale "
        "grey-brown planks, an orange life ring and a neatly coiled rope "
        "hanging on the back wall."),
    "piratenschip": (
        "a wooden PIRATE SHIP: the back wall is dark, polished old wood, "
        "SOLID all the way up to its thick wooden handrail -- no openings, no "
        "gaps and no see-through railing (carved wooden panels instead of "
        "balusters) -- small brass lanterns fixed on the wall below the handrail, "
        "a round wooden shield with a white skull and crossbones in the "
        "middle of the wall, ropes on iron hooks, and a deck of wide, old, "
        "dark planks with iron nails -- a proper treasure-hunting ship."),
    "speedboot": (
        "a cool, tough SPEEDBOAT: the back wall is glossy black with fiery "
        "red racing stripes and carbon-fibre panels, a polished chrome grab "
        "rail along its top, red padded cushions built into the wall, and a "
        "deck of light grey non-slip panels with thin red lines -- sporty "
        "and fast."),
}

WEIGH_BACKDROP = """\
Repaint the attached picture (the weighing station of a tropical sport-
fishing harbour at golden sunset) in exactly the same rich, detailed, warm
painting style, the same light and the same harbour behind -- but with
NOTHING in the foreground except the empty dock.

Straight on, at eye level. The ground is the dock: broad, weathered wooden
planks filling the lower fifth of the picture, seen from a little above,
completely EMPTY -- no cooler box, no rope, no buckets, no crates, nothing
on it. Remove the wooden gallows entirely: no posts, no crossbeam, nothing
standing up from the dock and nothing hanging from above; the sky shows
all the way to the top edge. Behind the dock, as in the reference: the calm
harbour glowing orange and gold in the low sun, moored white sport-fishing
boats with tall outrigger poles, palm trees, a small tackle hut with a
string of light bulbs, and the sun sinking into the sea -- all of it in
the distance.

(A big fish on a scale and children standing at their real height are
added later, at many different sizes: nothing near them may show how big
they are.) No people, no animals, no text, no signs with letters. 4:3
landscape.
"""

MAPSELECT_BACKGROUND = """\
A background painting for the "choose your fishing spot" screen of a
children's fishing game: the inside wall of a cosy fishing cabin, made of
weathered, sun-bleached horizontal wooden planks, seen straight on.

Decorations ONLY near the corners and edges: a fishing net with a few
glass floats draped in the top-left corner, a red-and-white lifebuoy in
the top-right corner, a coil of rope and some colourful fishing floats
along the bottom edge, a small brass ship's lantern at one side.

The whole central area -- about 80% of the width and 60% of the height --
is plain, empty, evenly lit wood: two framed pictures are hung there later.

Warm afternoon light, a soft dark vignette toward the edges. Rich, warm,
detailed digital painting. No text, no letters, no people, no animals.
4:3 landscape.
"""

# ---------------------------------------------------------------------------
# Clouds: painted into an empty copy of a map's own sky (the "plate" that
# `python scripts/make_clouds.py plates` writes), then lifted off it again
# by scripts/make_clouds.py. Two strips per layer.
# ---------------------------------------------------------------------------

SKY_CLOUDS = """\
The FIRST image is an EMPTY SKY: nothing but a smooth blue gradient, deep
blue at the top and pale at the bottom edge, where the horizon is. Paint
clouds into it.

{what}

Paint them the way a master of realistic landscape painting would, in the
style and the light of the SECOND reference image: {light}. They must look
soft and airy and belong in this sky -- softly feathered edges that melt
into the blue, gentle shading, a few wisps. Never a hard outline, never a
cut-out or sticker look.

Keep the sky itself exactly as it is everywhere between the clouds: the
same colours, the same smooth gradient. No cloud touches the left or the
right edge of the image; leave clear sky there. Nothing else in the
picture: no land, no sea, no horizon line, no sun, no birds, no aircraft,
no text. The same wide format as the first image.
"""

SKY_LIGHT = {
    "lake": ("a warm late afternoon in summer, low golden sun from the left -- cream "
             "and gold on the clouds' sunny side, soft lilac-grey in their shade"),
    "sea": ("a bright, clear summer day at noon -- clean white tops, soft blue-grey "
            "undersides"),
    "france": ("a golden late afternoon in the mountains, low warm sun from the left -- "
               "glowing cream and apricot on the clouds' sunny side, soft blue-violet in "
               "their shade"),
    "greece": ("a brilliant, hot Mediterranean summer day -- dazzling white fair-weather "
               "clouds with soft blue-grey shading, hazy and pale near the horizon"),
    "antarctica": ("a crisp, clear polar day with a low sun -- bright white clouds with cool "
                   "blue-grey shading and a faint golden-pink glow on their sunny side"),
    "ocean": ("a hot, brilliant tropical day over the open ocean -- towering, dazzling white "
              "trade-wind cumulus with soft blue-grey shading"),
}
SKY_PAINTING = {"lake": "assets/raw/backdrop-naarden.png", "sea": "assets/raw/backdrop-sea.png",
                "france": "assets/raw/backdrop-france.png", "greece": "assets/raw/backdrop-greece.png",
                "antarctica": "assets/raw/backdrop-antarctica.png",
                "ocean": "assets/raw/backdrop-ocean.png"}

# The near layer: a few big clouds, high up.  The far layer: small ones, low.
SKY_LAYERS = {
    "front": [
        "Three large cumulus clouds of clearly different sizes and shapes, loosely "
        "scattered across the upper two thirds of the sky, with wide stretches of open "
        "blue between them. One towers; one is long and low. The bottom third stays "
        "clear.",
        "Two large, majestic cumulus clouds and one small torn-off cloud, in the upper "
        "two thirds of the sky, with wide open blue around them. The bottom third stays "
        "clear.",
    ],
    "back": [
        "Distant clouds low in the sky: a loose band of small clouds across the bottom "
        "third, their flat bases at about the same height, smaller and paler toward the "
        "bottom edge. The upper two thirds stay clear.",
        "A few small, scattered, distant clouds in the bottom third, irregularly spaced, "
        "some merged into a low bank at one side, pale and hazy near the bottom edge. "
        "The upper two thirds stay clear.",
    ],
}

# ---------------------------------------------------------------------------
# The children and the dog: one painting per pose (scripts/make_characters.py
# cuts them out, lines the poses of one child up on his seat and finds the
# rod tip). A boy's own photos are reference material that lives only on
# the owner's computer (work/photos/, not in git).
# ---------------------------------------------------------------------------

STYLE_REF = "assets/raw/char-style.png"      # the look every character follows

CHAR_STYLE = """\
A character painting for a children's fishing game, in exactly the same
rich, realistic, warm storybook-painting style and the same light as the
FIRST reference image.
"""

GREEN = """\
BACKGROUND: solid flat pure green chroma-key (#00FF00) everywhere; no
shadow on it, no ground, no water, no fishing line, no text.
"""

BOYS = {
    "julian": dict(
        look=("a 4-year-old boy with very blond, straight hair with a long "
              "fringe, grey-blue eyes and a cheeky grin, wearing an "
              "olive-green hooded outdoor jacket with a round leaf badge on "
              "the sleeve, khaki cargo shorts, thick cream socks and brown "
              "lace-up hiking boots"),
        seat="the green tackle box with the fish and leaf stickers, exactly as in the first reference image",
        photos=["work/photos/kind-foto-5.jpg", "work/photos/kind-foto-6.jpg"]),
    "james": dict(
        look=("a 7-year-old boy -- clearly a schoolboy, taller and older "
              "than a toddler -- with thick, dark brown, wavy hair, blue "
              "eyes and an open, friendly face, wearing a grey-blue quilted "
              "zip-up jacket, light blue jeans and dark green rubber boots"),
        seat="a sturdy blue tackle box with a grey lid and a fish sticker on its side",
        photos=["work/photos/kind-foto-3.jpg", "work/photos/kind-foto-4.jpg"]),
}

BOY = CHAR_STYLE + """
WHO: {look}. The PHOTOS show the real boy: give the character HIS face,
HIS hair and HIS expression, so that his parents recognise him at once.
{same}
POSE: {pose}

He holds a slim fishing rod with a cork handle and a small spinning reel.

FRAMING: landscape image. He sits on {seat}, in the lower-left part of the
image, seen from the side-front (three-quarter view), his body turned to
the right. The ENTIRE fishing rod, from the butt of its handle to its very
tip, lies inside the image with clear green space around it. Full body,
complete from head to boots; nothing is cropped. He is alone: no dog, no
other people.
""" + GREEN

SAME = ("The LAST reference image is this same boy in the game: keep him "
        "exactly the same -- face, hair, clothes, the seat, the rod, his size "
        "in the image -- and change only the pose.")

BOY_POSES = {
    "ready": "He sits relaxed, the rod resting in both hands and pointing up and to the "
             "right at about 45 degrees, and looks straight at the viewer with a big, "
             "happy grin.",
    "castback": "The wind-up of a cast: he has swung the rod back over his shoulder, so "
                "that it points up and BACKWARDS, to the left, behind his head; both arms "
                "are raised and his body twists back a little. He looks ahead to the "
                "right, at the water, eager and concentrated.",
    "castfwd": "The end of a cast: he has just whipped the rod forward. Both arms are "
               "stretched out in front of him and the rod points forward to the right, "
               "almost level, slightly bent. He leans forward and looks where the bait "
               "will land, mouth open with excitement.",
    "wait": "He is fishing patiently: he holds the rod still in both hands, pointing up "
            "and to the right at about 30 degrees, and watches the water to the right "
            "with calm concentration and a little smile.",
    "wait2": "He is fishing: he holds the rod still in both hands, pointing up and to "
             "the right at about 30 degrees, and has turned his head to glance at the "
             "viewer with a mischievous smile and raised eyebrows.",
    "bite": "A fish bites! He jerks the rod upwards with both hands, so that it points "
            "steeply up and bends in an arc; he leans back, eyes wide open, mouth open "
            "in a surprised, delighted 'oh!'.",
    "reel": "He is fighting a fish: he leans back, the rod pointing up and to the right, "
            "bent in a strong arc; one hand grips the handle, the other turns the reel. "
            "He grins with clenched teeth from the effort.",
    "reel2": "He is fighting a fish: he leans forward, the rod lowered, pointing to the "
             "right and bent; one hand grips the handle, the other turns the reel fast. "
             "He looks along the rod at the water, laughing.",
    "cheer": "He cheers: one fist punched high in the air, the other hand holding the "
             "rod upright beside him; his head is thrown back a little and he laughs "
             "out loud with joy.",
}

BOAZ = CHAR_STYLE + """
WHO: a 4-year-old boy with light brown, tousled, slightly wavy hair, blue
eyes, rosy cheeks and a huge laugh, wearing a blue sweatshirt with a small
colourful print, grey-blue jeans and red rubber boots. The PHOTOS show the
real boy: give the character HIS face, HIS hair and HIS laugh, so that his
parents recognise him at once.
{same}
POSE: {pose}

FRAMING: he STANDS, seen from the side-front (three-quarter view), his body
turned to the right. Full body, complete from head to boots, filling most
of the image's height; nothing is cropped. He holds nothing. He is alone:
no dog, no other people.
""" + GREEN

BOAZ_PHOTOS = ["work/photos/kind-foto-1.jpg", "work/photos/kind-foto-2.jpg"]
BOAZ_POSES = {
    "watch": "He stands bent forward a little, hands on his knees, and peers "
             "curiously at something low down to the right, smiling.",
    # (Until December 2026 he was "rocking on his heels": the boys stood
    # with their toes in the air -- they stand flat now.)
    "look": "He stands upright and still, hands behind his back, BOTH FEET FLAT ON "
            "THE GROUND: the whole sole of each boot rests on the floor, heel and "
            "toe down (he is not rocking, not on his heels or his toes). He looks "
            "at the viewer with a broad, happy grin.",
    "point": "He points excitedly with an outstretched arm at something to the "
             "right, eyes wide, mouth open, the other hand on his cheek.",
    "cheer": "He jumps for joy: both arms thrown up in the air, both feet off the "
             "ground, laughing out loud.",
}

DIRK = CHAR_STYLE + """
A brindle French bulldog with a white chest and a white stripe between
his eyes -- the dog from the first reference image, exactly the same dog.
He sits, seen from the side-front (three-quarter view), turned to the
right, looking ahead to the right with bright eyes, mouth a little open.
He is alone. Full body, complete from the tips of his ears to his paws,
in the middle of a wide landscape image with plenty of green on all
sides; nothing is cropped.
""" + GREEN

# For the weighing station: the boy STANDING next to his catch (which is
# not in the picture), at his real height beside it in the game.
BOY_STAND = CHAR_STYLE + """
WHO: {look}. The PHOTOS show the real boy: give the character HIS face,
HIS hair and HIS expression, so that his parents recognise him at once.
The LAST reference image is this same boy in the game: keep his face,
hair and clothes exactly the same.
POSE: He STANDS proudly next to his enormous catch, which hangs just to his
RIGHT, outside the picture: his right arm stretched high, pointing up at
it, his left hand on his hip, and he laughs at the viewer.

FRAMING: he stands, seen from the side-front (three-quarter view), his
body turned a little to the right. Full body, complete from head to boots,
filling most of the image's height; nothing is cropped. He holds nothing:
no rod, no seat. He is alone: no dog, no fish, no other people.
""" + GREEN

# ---------------------------------------------------------------------------
# Paintings with the children in them: the title screen and, per team and
# per map, the "look what we caught" screen. The character paintings are
# passed along so the boys and the dog look the same as in the game.
# ---------------------------------------------------------------------------

CAST = {
    "julian": "JULIAN: 4 years old, very blond straight hair with a long fringe, "
              "olive-green hooded jacket, khaki shorts, cream socks, brown boots.",
    "james": "JAMES: 7 years old, the tallest -- a head taller than a 4-year-old; dark "
             "brown wavy hair, grey-blue quilted jacket, jeans, dark green rubber boots.",
    "boaz": "BOAZ: 4 years old, small; light brown tousled hair, blue sweatshirt with a "
            "colourful print, jeans, red rubber boots.",
    "dirk": "DIRK: a brindle French bulldog with a white chest.",
}


def who_is_who(*names):
    """The cast of one painting -- and nobody else may appear in it."""
    lines = "\n".join(f"- {CAST[n]}" for n in names)
    return ("WHO IS IN THE PICTURE (each is shown in his own reference image; keep "
            "faces, hair and clothes exactly as there) -- these and NOBODY else:\n" + lines + "\n")

START_SCREEN = """\
Repaint the title screen of the children's fishing game "Julian's
Visavontuur". The FIRST reference image is the current title screen: keep
its place (a sunny forest stream with a waterfall), its rich, warm,
realistic storybook-painting style, and above all its wooden title sign
with the words "Julian's Visavontuur" -- same lettering, same colours,
same spot in the upper right. The words must read exactly:
Julian's Visavontuur

New: instead of one boy there are now THREE friends and the dog, standing
together on the path at the left, all looking at the viewer and laughing:
Julian in front, holding a fishing rod upright; James behind him, a head
taller, one hand on Julian's shoulder; Boaz next to Julian, waving; Dirk
sitting at their feet. The three boys fill the left half of the picture,
from the bottom edge up to about three quarters of its height.

""" + who_is_who("julian", "james", "boaz", "dirk") + """
The lower right quarter of the picture stays calm and uncluttered --
just the stream -- because two buttons are placed there later.

No other people. No text other than the title sign. 4:3 landscape.
"""

CATCH_SCREEN = """\
Repaint the attached top-down scene (the FIRST reference image) with new
children in it. Keep everything else exactly as it is: the camera looking
straight down, the {ground}, the water along the top, the landing net at
the right, the light and the painting style.

Instead of the boy in the reference, {who} in the UPPER-LEFT corner,
looking up at the viewer and laughing -- small, the same size as the boy
in the reference, and no further right than a third of the picture's
width.

{cast}
The whole middle and the lower half of the picture stay empty and
uncluttered: a caught fish is laid there later. No fish in the painting.
No text. 4:3 landscape.
"""

CATCH_WHO = {
    "julian": ("Julian sits cross-legged with Dirk the dog lying beside him -- just the two of them",
               ["julian", "dirk"], ["char-julian-ready", "char-dirk"]),
    "guest": ("James and Boaz sit side by side, James clearly the taller, Boaz leaning against him",
              ["james", "boaz"], ["char-james-ready", "char-boaz-watch"]),
}
CATCH_GROUND = {
    "lake": ("wooden planks of the jetty", "assets/raw/catch.png"),
    "sea": ("stone slabs of the harbour quay", "assets/raw/catch-sea.png"),
    "france": ("pale, sun-bleached planks of a floating pontoon on a mountain lake -- at its "
               "edge a wooden mooring pole with faded blue, white and red rings and a loop "
               "of thick rope, and clear blue-green water around it", "assets/raw/catch.png"),
    "greece": ("pale, sun-warmed LIMESTONE rock of a Greek coast instead of the stone slabs -- "
               "flat, weathered, with cracks, a small rock pool and a coil of rope -- and "
               "crystal clear TURQUOISE seawater over pale stones and sea grass along the top",
               "assets/raw/catch-sea.png"),
    "antarctica": ("packed white SNOW on the flat ice of Antarctica instead of the stone "
                   "slabs -- with footprints, a few lumps of clear blue ice and a coil of "
                   "rope -- and dark, icy blue-teal water with small floating chunks of ice "
                   "along the top, the ice edge glowing turquoise",
                   "assets/raw/catch-sea.png"),
}

# ---------------------------------------------------------------------------
# Buttons and frames (scripts/make_ui.py cuts them out, and makes the blank
# boards of the menus from the START sign). Carved wood and rope, like the
# title sign.
# ---------------------------------------------------------------------------

WOOD_STYLE = """\
Style: exactly the chunky, friendly, hand-painted game art of the wooden
title sign in the reference image -- thick weathered planks with a darker
carved rim, warm brown wood grain, iron nails, a bit of rope.
"""

UI_START = """\
A START button for a children's fishing game, as one wide wooden sign.

""" + WOOD_STYLE + """
A single thick plank, about three times as wide as it is high, with
rounded corners. On its RIGHT two thirds stands the one word START in the
same fat, glossy, three-dimensional lettering as the word "Julian's" on
the reference sign (orange-yellow, dark outline, white shine). The LEFT
third of the plank is plain, empty wood: two round portraits are put
there later. The only text is: START

Seen straight from the front. Solid flat pure green chroma-key background
(#00FF00), no shadow on it, nothing else in the picture. Wide image.
"""

UI_RING = """\
A round picture frame for a portrait in a children's fishing game: a thick
ring of twisted ship's rope around a narrow rim of carved wood, seen
straight from the front, perfectly circular.

""" + WOOD_STYLE + """
The INSIDE of the ring is empty: pure flat green, like the background (a
portrait is put there later). The ring fills the square image almost to
its edges. Solid flat pure green chroma-key background (#00FF00), no
shadow, no text.
"""

UI_CARD = """\
A blank card of old, cream-coloured paper for a children's fishing game:
a rectangle slightly wider than it is high, with softly worn edges and
rounded corners, a faint paper texture, a little darker toward the edges,
held by a brass drawing pin at each top corner. NOTHING is written or
drawn on it.

Seen straight from the front, filling the image almost to its edges.
Solid flat pure green chroma-key background (#00FF00), no shadow on it,
no text.
"""

UI_WALL = """\
A background painting for a children's fishing game: the inside wall of a
fishing cabin, made of wide, weathered, honey-coloured horizontal wooden
planks, seen straight on. Plain and calm: NO decorations at all, nothing
hanging on it -- just the planks, their grain, a few knots and nail
heads. Evenly lit by warm afternoon light, slightly darker toward the
corners. Rich, warm, detailed painting in the same style as the reference
image. No text, no people, no objects. 4:3 landscape.
"""

UI_CONTINUE = """\
A big round game button in exactly the same style as the reference icon:
glossy, with a polished silver outer rim and a thin silver inner ring --
but bright GREEN where the reference is blue. In its centre, in white with
a soft dark outline: a fishing rod whose line ends in a red-and-white
float, and next to it a bold arrow pointing to the right (it means "go on
fishing"). Friendly, clear, readable for a four-year-old.

Seen straight from the front, perfectly circular, filling the square image
almost to its edges. Solid flat pure MAGENTA background (#FF00FF), no
shadow on it, no text.
"""

# Whoever plays as a guest has no face of his own: the round frame of the
# title screen shows this instead (scripts/make_characters.py turns the
# whole badge grey).
UI_GUEST = """\
A portrait for the "guest" player of a children's fishing game, when
nobody in particular is playing: the head and shoulders of a child wearing
a floppy fisherman's bucket hat, seen from the front, as a friendly
SILHOUETTE. One smooth, rounded, soft mid-grey shape with a slightly
lighter grey edge on one side -- no eyes, no mouth, no face at all, no
clothes details. Chunky and friendly like the reference picture's
figures, but without any features. Behind it a plain, pale grey-blue sky.

Square image, the head and hat filling most of it, the shoulders running
off the bottom edge. No frame, no text.
"""

# ---------------------------------------------------------------------------
# Tackle and icons
# ---------------------------------------------------------------------------

SEA_BAITS = """\
A sprite sheet of SEA-fishing baits and lures for a game, in exactly the
same layout and the same realistic painting style as the attached reference
sheet: 5 columns by 2 rows on a solid flat pure green (#00FF00)
chroma-key background.

Columns, left to right:
  1. a lugworm -- a thick reddish-brown marine worm
  2. a small silver bait fish (a sprat)
  3. a mackerel feather rig
  4. a silver spoon lure
  5. a blue-and-silver pilk jig -- a long, heavy, fish-shaped metal lure

TOP ROW, each item hanging vertically "on the line":
  1. the lugworm threaded on a single steel hook with its eye at the top
  2. the bait fish on a single steel hook, head down
  3. a short length of line with three feathered hooks one below the other
     (white, red and blue feathers), a small swivel at the top and a small
     lead weight at the bottom
  4. the spoon hanging from a steel swivel, a treble hook at its bottom
  5. the jig hanging from a steel swivel, a treble hook at its bottom

BOTTOM ROW, the same five items lying flat and horizontal:
  1. the lugworm alone   2. the bait fish alone
  3. ONE single feathered hook   4. the spoon   5. the jig
For 3, 4 and 5 the line eye is at the LEFT end and the hook at the RIGHT
end.

Every item is one solid, connected object, clearly separated from its
neighbours by plenty of plain green; nothing overlaps or touches. No
shadows on the background, no text, no labels, no grid lines. Crisp edges.
Landscape, about 3:2.
"""

# The lures of the two fresh-water maps. No green anywhere on them: the
# background is keyed out by its green.
FRESH_LURES = """\
A sprite sheet of FRESH-WATER fishing lures for a game, in the same
realistic painting style and the same kind of layout as the attached
reference sheet (which shows sea baits and lures): here 3 columns by 2 rows
on a solid flat pure green (#00FF00) chroma-key background.

Columns, left to right:
  1. a spinner -- a small classic spinner lure: a shiny golden-brass oval
     blade on a thin wire shaft, a body of red beads, a tuft of red wool
  2. a soft rubber shad -- a fish-shaped soft plastic lure with a round
     paddle tail, pearl-white belly and bright ORANGE back, a black eye
  3. a trout fly -- a classic artificial fly tied on a small hook: bushy
     red-brown and grey hackle feathers, upright pale wings, a red tail

TOP ROW, each item hanging vertically "on the line":
  1. the spinner hanging from a small steel swivel, a treble hook at its
     bottom
  2. the shad hanging head-up on a round lead jig head with one single
     hook coming out of its back
  3. the fly hanging from a short piece of fine line, hook bend at the
     bottom

BOTTOM ROW, the same three items lying flat and horizontal. For all three
the line eye is at the LEFT end and the hook or tail at the RIGHT end.

Nothing on any lure is green. Every item is one solid, connected object,
clearly separated from its neighbours by plenty of plain green; nothing
overlaps or touches. No shadows on the background, no text, no labels, no
grid lines. Crisp edges. Landscape, about 3:2.
"""

# The Greek coast: two baits for under the float and two lures.
GREECE_BAITS = """\
A sprite sheet of Mediterranean fishing baits and lures for a game, in
exactly the same realistic painting style and the same kind of layout as
the attached reference sheet: here 4 columns by 2 rows on a solid flat
pure green (#00FF00) chroma-key background.

Columns, left to right:
  1. a shrimp -- a small, whole, translucent grey-pink prawn with long
     feelers
  2. a strip of squid -- a pale, creamy-white, slightly translucent strip
     of squid with a few purple-brown speckles, cut in a long narrow
     triangle
  3. a minnow plug -- a hard plastic fish-shaped lure, about as long as a
     hand, with a metallic blue back, holographic silver sides, a big eye,
     a clear plastic diving lip at the front and two treble hooks
  4. a casting jig -- a slim, heavy, fish-shaped metal lure, polished
     silver with a PINK back and holographic flash, a single assist hook on
     a short cord at its front

TOP ROW, each item hanging vertically "on the line":
  1. the shrimp threaded on a single steel hook, eye at the top
  2. the squid strip hooked through its wide end on a single steel hook
  3. the plug hanging from a small steel snap at its nose, diving lip up
  4. the jig hanging from a steel ring at its front, hook at the top

BOTTOM ROW, the same four items lying flat and horizontal: 1. the shrimp
alone  2. the squid strip alone  3. the plug  4. the jig. For 3 and 4 the
line eye is at the LEFT end.

Nothing on any item is green. Every item is one solid, connected object,
clearly separated from its neighbours by plenty of plain green; nothing
overlaps or touches. No shadows on the background, no text, no labels, no
grid lines. Crisp edges. Landscape, about 3:2.
"""

# The South Pole: krill under the float, and a glow jig.
ANTARCTICA_BAITS = """\
A sprite sheet of fishing bait and a lure for a game, in exactly the same
realistic painting style and the same kind of layout as the attached
reference sheet: here 2 columns by 2 rows on a solid flat pure green
(#00FF00) chroma-key background.

Columns, left to right:
  1. krill -- three small Antarctic krill: shrimp-like, translucent
     ORANGE-PINK crustaceans with big black eyes, long feelers and many
     little legs
  2. a glow jig -- a slim, heavy metal jigging lure, as long as a finger,
     painted with LUMINOUS PALE ICE-BLUE glow paint that seems to shine,
     white dots and a red eye, with a treble hook at its lower end

TOP ROW, each item hanging vertically "on the line":
  1. the krill threaded on a single small steel hook, eye at the top
  2. the jig hanging from a steel ring at its top end, treble hook below

BOTTOM ROW, the same two items lying flat and horizontal: 1. the krill
alone  2. the jig, its line ring at the LEFT end.

Nothing on any item is green. Every item is one solid, connected object,
clearly separated from its neighbour by plenty of plain green; nothing
overlaps or touches. No shadows on the background, no text, no labels, no
grid lines. Crisp edges. Landscape, about 3:2.
"""

# The scale at the weighing station (drawn on by the game: its numbers
# and its needle).
UI_SCALE = """\
A single object for a children's fishing game, in a rich, realistic,
warm painting style: a big old-fashioned HANGING SCALE for weighing giant
fish at a harbour, seen straight on. A large round dial with a thick,
polished BRASS rim and a plain cream-white dial face that has only fine
black tick marks evenly spaced around its edge -- NO numbers, NO letters,
NO needle, nothing in the middle. A big iron ring on top to hang it from,
and a heavy iron hook hanging straight down from its bottom.

Solid flat pure green (#00FF00) background everywhere around it, no shadow
on the background, no text. Square image, the scale in the middle with
plenty of green around it.
"""

# The big ocean: trolled behind the boat.
OCEAN_BAITS = """\
A sprite sheet of big-game fishing lures and baits for a game, in exactly
the same realistic painting style and the same kind of layout as the
attached reference sheet: here 5 columns by 2 rows on a solid flat pure
green (#00FF00) chroma-key background.

Columns, left to right:
  1. a skirted trolling lure -- a bullet-shaped polished chrome head with
     big painted eyes and a long, flowing skirt of rubber tentacles in
     electric BLUE and PINK, a big stainless hook among the tentacles
  2. a big diving trolling plug -- a long, fat, hard fish-shaped lure with a
     long clear diving lip, a PURPLE-black back and mirror-silver flanks,
     two big treble hooks
  3. a rigged ballyhoo -- a slender silver baitfish with a long needle-like
     lower jaw and a small pink skirt over its head, a big hook through it
  4. a live mackerel bait -- a whole Atlantic mackerel with its wavy dark
     bars, hooked through the nose on a big circle hook
  5. a shark bait -- a big, deep-red chunk of tuna on a huge circle hook
     with a short steel wire leader

TOP ROW, each item hanging vertically "on the line", its line ring or
hook eye at the top. BOTTOM ROW, the same five items lying flat and
horizontal, line end at the LEFT.

Nothing on any item is green. Every item is one solid, connected object,
clearly separated from its neighbours by plenty of plain green; nothing
overlaps or touches. No shadows on the background, no text, no labels, no
grid lines. Crisp edges. Landscape, about 2:1.
"""

MAP_ICON = """\
A game HUD button in exactly the same style, size and framing as the
attached reference icon: a round, glossy blue button with a polished
silver outer rim and a thin inner silver ring. Instead of the wavy water,
the centre shows a classic compass rose with a red north point, lying on a
small rolled-out old paper map.

Solid flat pure green (#00FF00) background outside the button, no shadow
on the background, no text, no letters. Square image.
"""

# ---------------------------------------------------------------------------

JOBS = {
    "sea-backdrop": dict(out="assets/raw/backdrop-sea.png",
                         refs=["assets/raw/backdrop.png"], brief=SEA_BACKDROP),
    "sea-catch":    dict(out="assets/raw/catch-sea.png",
                         refs=["assets/raw/catch.png"], brief=SEA_CATCH),
    "naarden":      dict(out="assets/raw/backdrop-naarden.png",
                         refs=["assets/raw/backdrop.png"], brief=NAARDEN_BACKDROP),
    # The first painting of the game (a mountain lake) is the third map's
    # starting point.
    "france":       dict(out="assets/raw/backdrop-france.png",
                         refs=["assets/raw/backdrop.png"], brief=FRANCE_BACKDROP),
    # A rocky coast in Greece. The second reference is a photo of the place,
    # kept only on the owner's computer (work/, not in git).
    "greece":       dict(out="assets/raw/backdrop-greece.png",
                         refs=["assets/raw/backdrop-sea.png", "work/greece-sfeer.png"],
                         brief=GREECE_BACKDROP),
    "greece-baits": dict(out="assets/raw/baits-greece.png",
                         refs=["assets/raw/baits-sea.png"], brief=GREECE_BAITS),
    # The ice of the South Pole, from the composition of the Greek coast.
    "antarctica":   dict(out="assets/raw/backdrop-antarctica.png",
                         refs=["assets/raw/backdrop-greece.png"], brief=ANTARCTICA_BACKDROP),
    "antarctica-baits": dict(out="assets/raw/baits-antarctica.png",
                             refs=["assets/raw/baits-greece.png"], brief=ANTARCTICA_BAITS),
    # The big ocean, from the back deck of a boat under way; its weighing
    # station in the harbour, where a catch is shown; the scale; the baits.
    "ocean":        dict(out="assets/raw/backdrop-ocean.png",
                         refs=["assets/raw/backdrop-greece.png", "assets/raw/layout-ocean.png"],
                         brief=OCEAN_BACKDROP),
    # (Made from its own first version, which had a gallows, a cooler and a
    # rope in front: all of them gone, as they did not grow or shrink with
    # the children. The first version is kept in work/weigh-ocean-v1.png.)
    "boat-vissersboot": dict(out="assets/raw/boat-ocean-vissersboot.png",
                         refs=["assets/raw/backdrop-ocean.png", "assets/raw/layout-ocean.png"],
                         brief=BOAT_VARIANT.replace("{boat}", BOATS["vissersboot"])),
    "boat-piratenschip": dict(out="assets/raw/boat-ocean-piratenschip.png",
                         refs=["assets/raw/backdrop-ocean.png", "assets/raw/layout-ocean.png"],
                         brief=BOAT_VARIANT.replace("{boat}", BOATS["piratenschip"])),
    "boat-speedboot": dict(out="assets/raw/boat-ocean-speedboot.png",
                         refs=["assets/raw/backdrop-ocean.png", "assets/raw/layout-ocean.png"],
                         brief=BOAT_VARIANT.replace("{boat}", BOATS["speedboot"])),
    "weigh":        dict(out="assets/raw/weigh-ocean.png",
                         refs=["work/weigh-ocean-v1.png"], brief=WEIGH_BACKDROP),
    "ui-scale":     dict(out="assets/raw/ui-scale.png", refs=[], brief=UI_SCALE),
    "ocean-baits":  dict(out="assets/raw/baits-ocean.png",
                         refs=["assets/raw/baits-sea.png"], brief=OCEAN_BAITS),
    "mapselect-bg": dict(out="assets/raw/mapselect.png", refs=[], brief=MAPSELECT_BACKGROUND),
    "sea-baits":    dict(out="assets/raw/baits-sea.png",
                         refs=["assets/raw/baits.png"], brief=SEA_BAITS),
    "fresh-lures":  dict(out="assets/raw/lures-fresh.png",
                         refs=["assets/raw/baits-sea.png"], brief=FRESH_LURES),
    "icon-map":     dict(out="assets/raw/icon-map.png",
                         refs=["assets/clean/icon-float.png"], brief=MAP_ICON),
}
for _boy, _spec in BOYS.items():
    _master = f"assets/raw/char-{_boy}-ready.png"
    for _pose, _text in BOY_POSES.items():
        _first = _pose == "ready"
        JOBS[f"char-{_boy}-{_pose}"] = dict(
            out=f"assets/raw/char-{_boy}-{_pose}.png",
            refs=[STYLE_REF] + _spec["photos"] + ([] if _first else [_master]),
            brief=BOY.format(look=_spec["look"], seat=_spec["seat"], pose=_text,
                             same="" if _first else SAME),
        )
for _pose, _text in BOAZ_POSES.items():
    _first = _pose == "watch"
    JOBS[f"char-boaz-{_pose}"] = dict(
        out=f"assets/raw/char-boaz-{_pose}.png",
        refs=[STYLE_REF] + BOAZ_PHOTOS + ([] if _first else ["assets/raw/char-boaz-watch.png"]),
        brief=BOAZ.format(pose=_text, same="" if _first else SAME.replace("the seat, the rod, ", "")),
    )
JOBS["char-dirk"] = dict(out="assets/raw/char-dirk.png", refs=[STYLE_REF], brief=DIRK)
for _boy, _spec in BOYS.items():
    JOBS[f"char-{_boy}-stand"] = dict(
        out=f"assets/raw/char-{_boy}-stand.png",
        refs=[STYLE_REF] + _spec["photos"] + [f"assets/raw/char-{_boy}-ready.png"],
        brief=BOY_STAND.format(look=_spec["look"]))
JOBS["start"] = dict(
    out="assets/raw/start-friends.png",
    refs=["assets/raw/start.png", "assets/raw/char-julian-ready.png", "assets/raw/char-james-ready.png",
          "assets/raw/char-boaz-watch.png", "assets/raw/char-dirk.png"],
    brief=START_SCREEN)
for _team, (_who, _cast, _chars) in CATCH_WHO.items():
    for _map, (_ground, _layout) in CATCH_GROUND.items():
        JOBS[f"catch-{_team}-{_map}"] = dict(
            out=f"assets/raw/catch-{_team}-{_map}.png",
            refs=[_layout] + [f"assets/raw/{c}.png" for c in _chars],
            brief=CATCH_SCREEN.format(ground=_ground, who=_who, cast=who_is_who(*_cast)))
_SIGN = "assets/raw/start-friends.png"
JOBS["ui-start"] = dict(out="assets/raw/ui-start.png", refs=[_SIGN], brief=UI_START)
JOBS["ui-ring"] = dict(out="assets/raw/ui-ring.png", refs=[_SIGN], brief=UI_RING)
JOBS["ui-card"] = dict(out="assets/raw/ui-card.png", refs=[], brief=UI_CARD)
JOBS["ui-continue"] = dict(out="assets/raw/ui-continue.png",
                           refs=["assets/clean/icon-float.png"], brief=UI_CONTINUE)
JOBS["ui-wall"] = dict(out="assets/raw/ui-wall.png", refs=["assets/raw/mapselect.png"], brief=UI_WALL)
JOBS["ui-guest"] = dict(out="assets/raw/ui-guest.png", refs=[STYLE_REF], brief=UI_GUEST)
for _map, _light in SKY_LIGHT.items():
    for _layer, _variants in SKY_LAYERS.items():
        for _n, _what in enumerate(_variants, start=1):
            JOBS[f"clouds-{_map}-{_layer}-{_n}"] = dict(
                out=f"assets/raw/clouds-{_map}-{_layer}-{_n}.png",
                refs=[f"assets/raw/sky-plate-{_map}.png", SKY_PAINTING[_map]],
                brief=SKY_CLOUDS.format(what=_what, light=_light),
            )
for _id, (_subject, _view, _extra) in FISH.items():
    JOBS[f"fish-{_id}"] = dict(
        out=f"assets/raw/fish-{_id}.png",
        refs=["assets/raw/fish-catfish.webp"],
        brief=FISH_STRIP.format(subject=_subject, view=_view, extra=_extra),
    )

# ---------------------------------------------------------------------------
# The boats, more of each (November 2026): a picture of the WHOLE boat for
# the boat button and menu (a child must see at once that it is another
# boat, not another floor), and things that belong on each boat -- cut out
# on green, placed and moved by the game (`props` in src/data/boats.js), so
# that they never touch the rail, the water film or the children's place.
# Processed by scripts/make_boat_props.py.
# ---------------------------------------------------------------------------

BOAT_ICON = """\
A painting for a children's fishing game, in exactly the same rich,
detailed, warm painting style and the same bright tropical sunlight as the
attached picture -- which shows the back deck of this boat. Now paint the
WHOLE BOAT, seen from OUTSIDE: {boat}

It sails toward the right over the deep blue tropical ocean, seen from the
side and a little from behind and above, a curl of white wake behind it, a
small green island with a volcano far away on the horizon, a clear blue
sky. The boat is BIG in the picture and COMPLETE from bow to stern, with a
little sea all around it, so that a small child sees at a glance what kind
of boat it is.

No people, no animals, no text, no letters, no numbers. Square image.
"""

BOAT_ICONS = {
    "sportvis": (
        "a classic white SPORT-FISHING YACHT: a sleek white hull with a thin "
        "dark blue stripe, a flybridge with a tall chrome tuna tower on top, two "
        "long outrigger poles angled out to the sides, and at the stern an open "
        "teak cockpit with chrome rod holders and a white fighting chair."),
    "vissersboot": (
        "a sturdy, cheerful classic WHITE FISHING BOAT: a white-painted wooden "
        "hull with a bright blue band along its top, a small white wheelhouse "
        "with round windows, a short mast with a boom and green nets hanging "
        "from it, orange fish crates and an orange life ring on board."),
    "piratenschip": (
        "a wooden PIRATE SHIP: a dark polished wooden hull with carved "
        "decorations and brass lanterns at its high stern, two masts with "
        "patched cream-coloured sails, and a black flag with a white skull and "
        "crossbones flying from the top of the main mast."),
    "speedboot": (
        "a cool, tough SPEEDBOAT: a long, low, sleek pointed hull, glossy black "
        "with fiery red racing stripes, a raked chrome windscreen and two big "
        "black outboard engines at the stern, racing so fast that spray flies "
        "up and its bow lifts out of the water."),
}

BOAT_PROP = """\
A single object for a children's fishing game, painted in exactly the same
rich, detailed, warm painting style and the same bright tropical sunlight
as the attached picture (the back deck of the boat it belongs on): {what}

Seen as it would be on that deck: from a standing person's eye height, a
little from above. Sunlight from the upper left. The whole object is in
the picture with plenty of green around it; nothing is cropped.

Solid flat pure green (#00FF00) chroma-key background everywhere around it;
no shadow on the background, no floor, no deck, no water, no people, no
text, no letters, no numbers. {shape}
"""

FLAG = ("{flag}, flying from a thin {pole} flagpole. The pole stands "
        "upright along the LEFT edge of the picture, from the very top to the "
        "very bottom; the flag is fixed at the TOP of the pole and flies out "
        "to the RIGHT, seen flat from the side, filling the top half of the "
        "picture. Below the flag only the bare pole.")

BOAT_PROPS = {
    # sport-fishing boat
    "sportvis-chair": (
        "a big-game FIGHTING CHAIR as on a sport-fishing yacht: a wide white "
        "upholstered seat with a padded backrest and armrests on a polished "
        "chrome swivel pedestal with a round chrome foot plate, a teak "
        "footrest bar, a chrome rod socket at the front of the seat. Seen from "
        "BEHIND and a little from the left: its backrest faces us.",
        "Square image."),
    "sportvis-flag": (
        FLAG.format(flag="a small triangular royal-blue pennant with a white "
                    "leaping marlin silhouette on it", pole="polished chrome"),
        "Portrait image, twice as tall as wide."),
    # fishing boat
    "vissersboot-crates": (
        "a neat stack of three old, chipped ORANGE plastic fish crates -- two "
        "side by side at the bottom, one on top -- filled with crushed ice and "
        "shiny silver mackerel, a few red snappers peeking out.",
        "Square image."),
    "vissersboot-net": (
        "a loose heap of green FISHING NET with round orange floats and "
        "white corks tangled in it, a coil of thick rope beside it, and two "
        "red-and-white striped marker buoys leaning against the heap.",
        "Wide image, a little wider than tall."),
    "vissersboot-gulls": (
        "two white-and-grey SEAGULLS in flight, seen from below and a little "
        "from the side, side by side with plenty of green between them: the "
        "LEFT one with its wings raised high in a V, the RIGHT one with its "
        "wings swept down. Bright white bellies, grey backs, black wing tips, "
        "yellow beaks.",
        "Wide image, twice as wide as tall."),
    # pirate ship
    "piratenschip-chest": (
        "an old wooden TREASURE CHEST bound with iron bands and a big iron "
        "lock, its curved lid wide open, overflowing with shining gold coins, "
        "a few red and green jewels and a pearl necklace hanging over its "
        "edge.",
        "Square image."),
    "piratenschip-cannon": (
        "a black iron ship's CANNON on a heavy wooden carriage with four small "
        "wooden wheels, seen from BEHIND and a little from the left: its "
        "muzzle points away from us; a small pyramid of black cannonballs "
        "beside it on the left.",
        "Square image."),
    "piratenschip-flag": (
        FLAG.format(flag="a black PIRATE FLAG with a white skull and crossbones, "
                    "its free end frayed", pole="dark wooden"),
        "Portrait image, twice as tall as wide."),
    "piratenschip-parrot": (
        "a colourful PARROT -- a scarlet macaw, bright red with yellow and "
        "blue wings -- perched upright as if on a rail, seen from the side, "
        "its head turned toward us, its long tail feathers hanging down; its "
        "feet at the very bottom of the picture, gripping nothing.",
        "Portrait image, a little taller than wide."),
    # speedboat
    "speedboot-cooler": (
        "a sporty white-and-red COOLER BOX with its lid open, full of ice, "
        "cans of soft drinks and bottles of water; a bright orange WAKEBOARD "
        "with black bindings leaning upright against its side.",
        "Square image."),
    "speedboot-flag": (
        FLAG.format(flag="a black-and-white CHECKERED racing flag", pole="polished chrome"),
        "Portrait image, twice as tall as wide."),
}

_BOAT_PAINTING = {"sportvis": "backdrop-ocean", "vissersboot": "backdrop-ocean-vissersboot",
                  "piratenschip": "backdrop-ocean-piratenschip", "speedboot": "backdrop-ocean-speedboot"}
for _id, _boat in BOAT_ICONS.items():
    JOBS[f"boat-icon-{_id}"] = dict(
        out=f"assets/raw/boat-icon-{_id}.png",
        refs=[f"assets/raw/{_BOAT_PAINTING[_id]}.png"],
        brief=BOAT_ICON.format(boat=_boat),
    )
for _name, (_what, _shape) in BOAT_PROPS.items():
    JOBS[f"prop-{_name}"] = dict(
        out=f"assets/raw/prop-{_name}.png",
        refs=[f"assets/raw/{_BOAT_PAINTING[_name.split('-')[0]]}.png"],
        brief=BOAT_PROP.format(what=_what, shape=_shape),
    )

# The same whole boat, cut out, for the round boat button in the play
# screen: there, as on the fish and bait buttons, a thing on its own reads
# better than a little painting with sea and sky around it.
BOAT_BADGE = """\
The boat from the attached picture, ALONE, for a round button in a
children's fishing game: exactly the same boat -- the same shape, the same
colours and details, the same rich painting style -- seen the same way
(from the side and a little from behind and above, its bow to the right),
but now on a solid flat pure green (#00FF00) chroma-key background: no
sea, no wake, no spray, no sky, no island, no shadow on the background.
The WHOLE boat, from the bottom of its hull to the top of its highest mast,
tower or flag, fills the picture with a little green around it; nothing is
cropped. No people, no animals, no text, no letters, no numbers. Square
image.
"""
for _id in BOAT_ICONS:
    JOBS[f"boat-badge-{_id}"] = dict(
        out=f"assets/raw/boat-badge-{_id}.png",
        refs=[f"assets/raw/boat-icon-{_id}.png"],
        brief=BOAT_BADGE,
    )

# The big ocean's sixth bait (November 2026), instead of the South Pole's
# glow jig there: a big bait fish -- for the grouper, the deep-sea
# anglerfish and the manta. One picture, the two versions side by side;
# cut by scripts/split_atlas.py (bait-groteaasvis).
BIG_BAIT_FISH = """\
A big-game fishing bait for a game, in exactly the same realistic painting
style as the attached reference sheet: a BIG whole live bait fish -- a blue
runner, a deep-bodied, silvery jack with a shining blue-green back, a
golden-yellow tinge along its sides, a dark spot on its gill cover and a
big deeply forked tail -- hooked through the back just in front of its
dorsal fin on a heavy stainless circle hook, with a short piece of heavy
clear leader rising from the hook. Clearly bigger and deeper-bodied than a
mackerel.

Two versions of the same bait, side by side with plenty of plain green
between them: on the LEFT it hangs vertically "on the line", the leader
going straight up from the hook at the top and the fish hanging head down
below it; on the RIGHT it lies flat and horizontal, head to the RIGHT, the
leader end at the LEFT.

Solid flat pure green (#00FF00) chroma-key background. Nothing on the bait
is green. Each version is one solid, connected object. No shadows on the
background, no text, no labels, no grid lines. Crisp edges. Landscape,
about 3:2.
"""
JOBS["bait-groteaasvis"] = dict(out="assets/raw/bait-groteaasvis.png",
                                refs=["assets/raw/baits-ocean.png"], brief=BIG_BAIT_FISH)

# ---------------------------------------------------------------------------
# December 2026: Boaz fishes too. In the team James & Boaz either boy can
# hold the rod (a button in the game swaps them): so a set of Boaz WITH the
# rod, sitting on a tackle box of his own -- the same nine poses as the
# others -- and of James beside him, STANDING, as Boaz stood beside James.
# And the catch screens with Boaz as the proud one.
# ---------------------------------------------------------------------------

BOAZ_LOOK = ("a 4-year-old boy with light brown, tousled, slightly wavy hair, blue eyes, "
             "rosy cheeks and a huge laugh, wearing a blue sweatshirt with a small "
             "colourful print, grey-blue jeans and red rubber boots")
BOAZ_SEAT = "a small bright RED tackle box with a yellow lid and a fish sticker on its side"
BOAZ_GAME = ("The reference image of the standing boy shows him as he already is in the "
             "game: keep his face, hair and clothes exactly the same.")

for _pose, _text in BOY_POSES.items():
    _first = _pose == "ready"
    JOBS[f"char-boazrod-{_pose}"] = dict(
        out=f"assets/raw/char-boazrod-{_pose}.png",
        refs=[STYLE_REF] + BOAZ_PHOTOS + ["assets/raw/char-boaz-look.png"]
             + ([] if _first else ["assets/raw/char-boazrod-ready.png"]),
        brief=BOY.format(look=BOAZ_LOOK, seat=BOAZ_SEAT, pose=_text,
                         same=BOAZ_GAME if _first else BOAZ_GAME + " " + SAME),
    )

JAMES_PHOTOS = BOYS["james"]["photos"]
JAMES_BUDDY = CHAR_STYLE + """
WHO: """ + BOYS["james"]["look"] + """. The PHOTOS show the real boy: give
the character HIS face, HIS hair and HIS expression, so that his parents
recognise him at once. The reference image of the standing boy shows him as
he already is in the game: keep his face, hair and clothes exactly the same.
{same}
POSE: {pose}

FRAMING: he STANDS, seen from the side-front (three-quarter view), his body
turned to the right. Full body, complete from head to boots, filling most
of the image's height; nothing is cropped. He holds nothing: no rod. He is
alone: no dog, no other people.
""" + GREEN

for _pose, _text in BOAZ_POSES.items():
    _first = _pose == "watch"
    JOBS[f"char-jamesbuddy-{_pose}"] = dict(
        out=f"assets/raw/char-jamesbuddy-{_pose}.png",
        refs=[STYLE_REF] + JAMES_PHOTOS + ["assets/raw/char-james-stand.png"]
             + ([] if _first else ["assets/raw/char-jamesbuddy-watch.png"]),
        brief=JAMES_BUDDY.format(pose=_text, same="" if _first else
                                 "The LAST reference image is this same boy in this same set: "
                                 "keep him exactly the same -- face, hair, clothes, his size in "
                                 "the image -- and change only the pose."),
    )

CATCH_WHO_BOAZ = ("Boaz sits in front, proudly holding a fishing rod upright, and James sits "
                  "right beside him, an arm around his shoulders -- James clearly the taller")
for _map, (_ground, _layout) in CATCH_GROUND.items():
    JOBS[f"catch-guest-boaz-{_map}"] = dict(
        out=f"assets/raw/catch-guest-boaz-{_map}.png",
        refs=[_layout, "assets/raw/char-boazrod-ready.png", "assets/raw/char-james-ready.png"],
        brief=CATCH_SCREEN.format(ground=_ground, who=CATCH_WHO_BOAZ, cast=who_is_who("boaz", "james")),
    )

# ---------------------------------------------------------------------------
# December 2026: Ollie, Julian's little brother, joins Julian & Dirk -- and
# either brother can hold the rod (a button swaps them, as for James &
# Boaz); Dirk is always there too. Julian is painted again from new photos,
# a little more like himself. Photos (git-ignored): work/photos/julian-4.jpg
# (Julian), ollie-3.jpg (Ollie), ollie-julian-1/2.jpg (both: Ollie on the
# left, Julian on the right).
# ---------------------------------------------------------------------------

BOYS["julian"]["look"] = (
    "a 4-year-old boy with a slim face, very blond, straight, silky hair that falls "
    "softly over his forehead to just above his eyebrows and over the tops of his ears, "
    "big blue eyes -- wide OPEN and clearly visible, also when he laughs (he does not "
    "squint) -- rosy cheeks and a warm, open smile, wearing an olive-green "
    "hooded outdoor jacket with a round leaf badge on the sleeve, khaki cargo shorts, "
    "thick cream socks and brown lace-up hiking boots")
BOYS["julian"]["photos"] = ["work/photos/julian-4.jpg", "work/photos/ollie-julian-1.jpg",
                            "work/photos/ollie-julian-2.jpg", "work/photos/kind-foto-6.jpg"]
JULIAN_PHOTO_NOTE = ("(In the photos of two boys in striped pyjamas, JULIAN is the taller boy on the "
                     "RIGHT; the small boy on the left is his little brother: do NOT draw him.)")
# The jobs for Julian, made again with the new look and photos.
for _pose, _text in BOY_POSES.items():
    _first = _pose == "ready"
    JOBS[f"char-julian-{_pose}"] = dict(
        out=f"assets/raw/char-julian-{_pose}.png",
        refs=[STYLE_REF] + BOYS["julian"]["photos"] + ([] if _first else ["assets/raw/char-julian-ready.png"]),
        brief=BOY.format(look=BOYS["julian"]["look"], seat=BOYS["julian"]["seat"], pose=_text,
                         same=JULIAN_PHOTO_NOTE if _first else JULIAN_PHOTO_NOTE + " " + SAME),
    )
JOBS["char-julian-stand"] = dict(
    out="assets/raw/char-julian-stand.png",
    refs=[STYLE_REF] + BOYS["julian"]["photos"] + ["assets/raw/char-julian-ready.png"],
    brief=BOY_STAND.format(look=BOYS["julian"]["look"]).replace(
        "The LAST reference image", JULIAN_PHOTO_NOTE + " The LAST reference image"))

OLLIE_LOOK = (
    "a little boy of about two and a half -- a toddler, clearly smaller and younger than "
    "his 4-year-old brother -- with a round face, very blond, short, soft hair, ears that "
    "stick out a little, round rosy cheeks and a big open-mouthed laugh, wearing a BLUE "
    "hooded outdoor jacket with a round badge on the sleeve (the same kind of jacket as his "
    "big brother's olive-green one, but blue), navy-blue cargo shorts, thick cream socks and "
    "small brown lace-up boots")
OLLIE_PHOTOS = ["work/photos/ollie-3.jpg", "work/photos/ollie-julian-1.jpg", "work/photos/ollie-julian-2.jpg"]
OLLIE_PHOTO_NOTE = ("(In the photos of two boys in striped pyjamas, OLLIE is the small boy on the LEFT; "
                    "the taller boy on the right is his big brother: do NOT draw him.)")
OLLIE_SEAT = "a small bright YELLOW tackle box with a blue lid and a fish sticker on its side"
for _pose, _text in BOY_POSES.items():
    _first = _pose == "ready"
    JOBS[f"char-ollierod-{_pose}"] = dict(
        out=f"assets/raw/char-ollierod-{_pose}.png",
        refs=[STYLE_REF] + OLLIE_PHOTOS + ([] if _first else ["assets/raw/char-ollierod-ready.png"]),
        brief=BOY.format(look=OLLIE_LOOK, seat=OLLIE_SEAT, pose=_text,
                         same=OLLIE_PHOTO_NOTE if _first else OLLIE_PHOTO_NOTE + " " + SAME),
    )

STANDING_BUDDY = CHAR_STYLE + """
WHO: {look}. The PHOTOS show the real boy: give the character HIS face,
HIS hair and HIS expression, so that his parents recognise him at once.
{note}
The reference image of the same boy painted for the game shows how he
already looks there: keep his face, hair and clothes exactly the same.
{same}
POSE: {pose}

FRAMING: he STANDS, seen from the side-front (three-quarter view), his body
turned to the right. Full body, complete from head to boots, filling most
of the image's height; nothing is cropped. He holds nothing: no rod, no
seat. He is alone: no dog, no other people.
""" + GREEN
SAME_STANDING = ("The LAST reference image is this same boy in this same set: keep him exactly the "
                 "same -- face, hair, clothes, his size in the image -- and change only the pose.")
for _who, _look, _photos, _note, _game in (
        ("olliebuddy", OLLIE_LOOK, OLLIE_PHOTOS, OLLIE_PHOTO_NOTE, "assets/raw/char-ollierod-ready.png"),
        ("julianbuddy", BOYS["julian"]["look"], BOYS["julian"]["photos"], JULIAN_PHOTO_NOTE,
         "assets/raw/char-julian-stand.png")):
    for _pose, _text in BOAZ_POSES.items():
        _first = _pose == "watch"
        JOBS[f"char-{_who}-{_pose}"] = dict(
            out=f"assets/raw/char-{_who}-{_pose}.png",
            refs=[STYLE_REF] + _photos + [_game] + ([] if _first else [f"assets/raw/char-{_who}-watch.png"]),
            brief=STANDING_BUDDY.format(look=_look, note=_note, pose=_text,
                                        same="" if _first else SAME_STANDING),
        )

CAST["julian"] = ("JULIAN: 4 years old, slim face, very blond straight hair falling over his forehead, "
                  "olive-green hooded jacket, khaki shorts, cream socks, brown boots.")
CAST["ollie"] = ("OLLIE: Julian's little brother, a toddler of two and a half, clearly the smallest; "
                 "very blond short hair, blue hooded jacket, navy shorts, cream socks, brown boots.")
CATCH_JULIAN = ("Julian sits cross-legged with his little brother Ollie snuggled up beside him, and "
                "Dirk the dog lying right next to them")
CATCH_JULIAN_OLLIE = ("little Ollie sits in front, proudly holding a fishing rod upright, his big "
                      "brother Julian right beside him with an arm around his shoulders, and Dirk the "
                      "dog lying right next to them")
for _map, (_ground, _layout) in CATCH_GROUND.items():
    JOBS[f"catch-julian-{_map}"] = dict(
        out=f"assets/raw/catch-julian-{_map}.png",
        refs=[_layout, "assets/raw/char-julian-ready.png", "assets/raw/char-ollierod-ready.png",
              "assets/raw/char-dirk.png"],
        brief=CATCH_SCREEN.format(ground=_ground, who=CATCH_JULIAN, cast=who_is_who("julian", "ollie", "dirk")),
    )
    JOBS[f"catch-julian-ollie-{_map}"] = dict(
        out=f"assets/raw/catch-julian-ollie-{_map}.png",
        refs=[_layout, "assets/raw/char-ollierod-ready.png", "assets/raw/char-julian-ready.png",
              "assets/raw/char-dirk.png"],
        brief=CATCH_SCREEN.format(ground=_ground, who=CATCH_JULIAN_OLLIE, cast=who_is_who("ollie", "julian", "dirk")),
    )

# ---------------------------------------------------------------------------
# December 2026: the title screen again -- Ollie joins as the fourth boy,
# and every face is painted from the boys' photos (git-ignored, in
# work/photos/), so that they look much more like themselves.
# ---------------------------------------------------------------------------

# (Boaz is as tall as Julian -- about 105 cm -- not "small".)
CAST["boaz"] = ("BOAZ: 4 years old, as tall as Julian; light brown tousled hair, blue sweatshirt "
                "with a colourful print, jeans, red rubber boots.")

START_SCREEN_FOUR = """\
Repaint the title screen of the children's fishing game "Julian's
Visavontuur".

REFERENCE IMAGES, in this order:
1. The current title screen: keep its place (a sunny forest stream with a
   waterfall), its rich, warm, realistic storybook-painting style, and above
   all its wooden title sign with the words "Julian's Visavontuur" -- same
   lettering, same colours, same spot in the upper right. Do NOT copy the
   children's faces from it: they are painted anew from the photos below.
2. A photo of the real JAMES (7).
3. A photo of the real BOAZ (4).
4. A photo of the real JULIAN (4).
5. A photo of the real OLLIE (two and a half), Julian's little brother.
6. A photo of Ollie and Julian together: OLLIE is the small boy on the
   LEFT, JULIAN the taller boy on the RIGHT.
7.-10. How James, Boaz, Julian and Ollie are painted in the game: their
   CLOTHES come from these (and the painting style).
11. Dirk, the dog.

THE FACES ARE THE POINT: each boy must be recognisable at once, to his own
parents, from his photo -- his own face shape, eyes, eyebrows, nose,
mouth, ears and hair (its colour, its cut, how it falls). Paint the
children from the photos, not as generic cartoon children. Julian's eyes
are wide open (he does not squint), even when he laughs.

The words must read exactly:
Julian's Visavontuur

Four friends and the dog stand together on the path at the left, all
looking at the viewer and laughing: James at the back, the tallest, one
hand on Julian's shoulder; Julian in front of him, holding a fishing rod
upright; little Ollie right in front of Julian, the smallest of them all,
Julian's free arm around him; Boaz next to them, waving; Dirk sitting at
their feet. True to their real heights: James 120 cm, Julian and Boaz
105 cm, Ollie 92 cm -- Ollie clearly the smallest, James clearly the
tallest. The group fills the left half of the picture (at most a little
more), from the bottom edge up to about three quarters of its height.

""" + who_is_who("james", "boaz", "julian", "ollie", "dirk") + """
The lower right quarter of the picture stays calm and uncluttered --
just the stream -- because two buttons are placed there later.

No other people. No text other than the title sign. 4:3 landscape.
"""
JOBS["start"] = dict(
    out="assets/raw/start-friends.png",
    refs=["assets/raw/start-friends.png",
          "work/photos/kind-foto-4.jpg", "work/photos/kind-foto-2.jpg",
          "work/photos/julian-4.jpg", "work/photos/ollie-3.jpg", "work/photos/ollie-julian-1.jpg",
          "assets/raw/char-james-ready.png", "assets/raw/char-boaz-look.png",
          "assets/raw/char-julian-ready.png", "assets/raw/char-ollierod-ready.png",
          "assets/raw/char-dirk.png"],
    brief=START_SCREEN_FOUR)

# The round pictures on the teams' START buttons (December 2026): the boys'
# heads as painted on the new title screen. scripts/make_characters.py puts
# them in the rope ring (team_<id>.png).
TEAM_PORTRAIT = """\
The round portrait on a team's START button in the children's fishing game
"Julian's Visavontuur": {who}, heads close together, all laughing at the
viewer -- head and shoulders, against a plain, pale summer sky.

The FIRST reference image is the game's title screen: paint them exactly
as they are there -- the same faces, hair and clothes, the same rich, warm
storybook-painting style. The photos after it show the real boys: their
faces must stay recognisable at once. {note}

Square image. The heads fill the middle of it, close to the camera; the
shoulders run off the bottom edge. Nothing else: no frame, no text, no
other people.
"""
JOBS["ui-team-julian"] = dict(
    out="assets/raw/ui-team-julian.png",
    refs=["assets/raw/start-friends.png", "work/photos/julian-4.jpg", "work/photos/ollie-3.jpg",
          "work/photos/ollie-julian-1.jpg", "assets/raw/char-dirk.png"],
    brief=TEAM_PORTRAIT.format(
        who=("JULIAN (4, very blond straight fringe, olive-green jacket) and his little brother "
             "OLLIE (two and a half, the smaller one, blue jacket) side by side, and Dirk the "
             "French bulldog's head in front of them, between them"),
        note=("(In the photo of the two boys in striped pyjamas Ollie is on the left, Julian on "
              "the right. The last image is Dirk.)")))
JOBS["ui-team-guest"] = dict(
    out="assets/raw/ui-team-guest.png",
    refs=["assets/raw/start-friends.png", "work/photos/kind-foto-4.jpg", "work/photos/kind-foto-3.jpg",
          "work/photos/kind-foto-2.jpg", "work/photos/kind-foto-1.jpg"],
    brief=TEAM_PORTRAIT.format(
        who=("JAMES (7, dark brown wavy hair, grey-blue quilted jacket) and BOAZ (4, light brown "
             "tousled hair, blue sweatshirt) side by side, James a little taller"),
        note="(The first two photos are James, the last two Boaz.)"))

# ---------------------------------------------------------------------------
# The title screen, second try (December 2026). Painting the four boys anew
# from their photos made faces that looked like photographs, out of the
# game's style -- and the user found James and Boaz perfect as they were.
# So: the three-friends painting stays, Julian gets the face of his game
# figure, and Ollie is added in the same style. The first reference is that
# painting (`git show 2952b12:assets/raw/start-friends.png`), kept in the
# git-ignored work/ folder. James, Boaz, Dirk and the background are then
# copied back from it pixel for pixel, so only Julian and Ollie are new.
# ---------------------------------------------------------------------------
START_SCREEN_ADD_OLLIE = """\
Edit the title screen of the children's fishing game "Julian's
Visavontuur" (the FIRST reference image). It is finished and loved: keep
it as it is -- the same painting style, the same light, the same forest
stream and waterfall, the same wooden title sign "Julian's Visavontuur"
in the upper right, and above all the same JAMES (the tallest boy, at the
left, dark brown curly hair, grey-blue quilted jacket), the same BOAZ (at
the right of the group, waving, blue sweatshirt) and the same DIRK (the
brindle French bulldog sitting in front). Do not repaint their faces.

Only two things change:

1. JULIAN, the blond boy in the middle with the fishing rod and the
   binoculars, gets the face and hair of Julian as he is painted in the
   game (reference images 2 and 3): his face shape, eyes, nose, smile,
   his straight very blond fringe. Painted exactly in the style of the
   first image -- a warm storybook painting, NOT a photograph. He keeps
   his clothes, the rod and the binoculars, and still laughs at the viewer.

2. Add OLLIE, Julian's little brother (two and a half), as he is painted in
   the game (reference images 4 and 5): blond, a navy-blue hooded jacket
   with a round leaf patch, navy cargo shorts, cream socks, brown boots.
   He stands right in front of Julian, a little to the left of Dirk,
   laughing at the viewer; Julian's free hand rests on Ollie's shoulder.
   Ollie is clearly the smallest of the boys (Ollie 92 cm, Julian and
   Boaz 105 cm, James 120 cm): the top of his head reaches about Julian's
   chest. Same painting style as the others.

Everything else stays where it is. The lower right quarter stays just the
stream (buttons go there). No other people, no other text. Same size and
framing as the first image, 4:3 landscape.
"""
JOBS["start"] = dict(
    out="assets/raw/start-friends.png",
    refs=["work/title-v2/start-old.png",
          "assets/raw/char-julian-ready.png", "assets/raw/char-julianbuddy-look.png",
          "assets/raw/char-olliebuddy-look.png", "assets/raw/char-ollierod-ready.png"],
    brief=START_SCREEN_ADD_OLLIE)

# (Third try, 6 December 2026: Ollie is 90 cm to Julian's 105 -- he came out
# far too small -- and Julian did not look enough like himself. His photos
# now come along, for his features only: the style stays the painting's.
# The shipped picture is put together from the original and two runs of this
# brief, all three pixel-aligned: Julian's body and Ollie from one run (Ollie
# about 0.85 of Julian's height), Julian's head from another (most like
# him), everything else -- James, Boaz, Dirk, the place, the sign -- from the
# original, with feathered masks.)
START_SCREEN_JULIAN_OLLIE = """\
Edit the title screen of the children's fishing game "Julian's
Visavontuur" (the FIRST reference image). It is finished and loved: keep
it as it is -- the same painting style, the same light, the same forest
stream and waterfall, the same wooden title sign "Julian's Visavontuur"
in the upper right, and above all the same JAMES (the tallest boy, at the
left, dark brown curly hair, grey-blue quilted jacket), the same BOAZ (at
the right of the group, waving, blue sweatshirt) and the same DIRK (the
brindle French bulldog sitting in front). Do not repaint them.

Only two things change:

1. JULIAN, the blond boy in the middle with the fishing rod and the
   binoculars, must look like the real Julian (4). Reference image 2 is a
   photo of him; in image 3 he is the taller boy on the RIGHT; image 4 is
   how he is painted in the game. Take his FEATURES from them: a slim, oval
   face with a pointed chin (not round, not chubby), light blue-grey eyes
   of normal size (not big cartoon eyes) that stay open when he laughs,
   fair eyebrows, a small straight nose, thin lips and a wide happy grin,
   straight white-blond hair with a fringe over the forehead. But paint him
   EXACTLY in the style of the first image, just as James and Boaz are
   painted there -- a warm storybook painting, NOT a photograph. He keeps
   his clothes, the rod and the binoculars, and laughs at the viewer.

2. Add OLLIE, Julian's little brother (two and a half), as he is painted in
   the game (reference image 5; in image 3 he is the small boy on the
   LEFT): blond, a navy-blue hooded jacket with a round leaf patch, navy
   cargo shorts, cream socks, brown boots. He stands right in front of
   Julian, a little to the left of Dirk, laughing at the viewer; Julian's
   free hand rests on Ollie's shoulder. Ollie is 90 cm tall and Julian
   105 cm: Ollie is only a little smaller than Julian -- standing in front
   of him, the top of Ollie's head comes up to about Julian's mouth. Same
   painting style as the others.

Everything else stays where it is. The lower right quarter stays just the
stream (buttons go there). No other people, no other text. Same size and
framing as the first image, 4:3 landscape.
"""
JOBS["start"] = dict(
    out="assets/raw/start-friends.png",
    refs=["work/title-v2/start-old.png",
          "work/photos/julian-4.jpg", "work/photos/ollie-julian-1.jpg",
          "assets/raw/char-julian-ready.png", "assets/raw/char-olliebuddy-look.png"],
    brief=START_SCREEN_JULIAN_OLLIE)

# The round pictures on the teams' START buttons, again (6 December 2026):
# painted from the title screen itself, in its style -- the photo-based ones
# looked like photographs.
TEAM_PORTRAIT_PAINTED = """\
The round portrait on a team's START button in the children's fishing game
"Julian's Visavontuur": {who}, heads close together, all laughing at the
viewer -- head and shoulders, against a plain, pale summer sky.

The FIRST reference image is the game's title screen: paint them exactly
as they are there -- the same faces, hair and clothes, in the same warm
storybook-painting style (a painting, NOT a photograph). {note}

Square image. The heads fill the middle of it, close to the camera; the
shoulders run off the bottom edge. Nothing else: no frame, no text, no
other people.
"""
JOBS["ui-team-julian"] = dict(
    out="assets/raw/ui-team-julian.png",
    refs=["assets/raw/start-friends.png", "assets/raw/char-julian-ready.png",
          "assets/raw/char-olliebuddy-look.png", "assets/raw/char-dirk.png"],
    brief=TEAM_PORTRAIT_PAINTED.format(
        who=("JULIAN (4, the blond boy with the fishing rod, olive-green jacket) and his little "
             "brother OLLIE (two and a half, a little smaller, navy-blue hooded jacket) side by "
             "side, and Dirk the French bulldog's head in front of them, between them"),
        note="(The next images show Julian, Ollie and Dirk as they are painted in the game.)"))
JOBS["ui-team-guest"] = dict(
    out="assets/raw/ui-team-guest.png",
    refs=["assets/raw/start-friends.png", "assets/raw/char-james-ready.png",
          "assets/raw/char-boaz-look.png"],
    brief=TEAM_PORTRAIT_PAINTED.format(
        who=("JAMES (7, the tallest boy, dark brown curly hair, grey-blue quilted jacket) and "
             "BOAZ (4, light brown tousled hair, blue sweatshirt, the boy who waves) side by "
             "side, James a little taller"),
        note="(The next images show James and Boaz as they are painted in the game.)"))
