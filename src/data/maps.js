// Fishing spots. Each map is a 4:3 painting with something to fish from in
// its lower-left corner -- a jetty (the moat), a floating pontoon (the
// French lake), a stone pier (the sea), a flat rock (the Greek coast),
// the edge of the ice (the South Pole) or the back deck of a boat (the big
// ocean);
// everything a scene needs
// to know about ONE spot lives here, so FishingScene itself contains no
// "lake" or "sea" specifics.
//
// Pure data + small helpers. Imports only constants.js, so any other
// module can import this without creating a cycle.

import { WORLD_TOP, WORLD_HEIGHT } from '../constants.js';

// ---------------------------------------------------------------------------
// Waterlines
// ---------------------------------------------------------------------------
//
// A waterline is a list of [x, y] samples in DESIGN coordinates: for each x
// across the painting, the y where water starts. Taps below the line are
// casts; taps above it (trees, shore, sky) are ignored.
//
// Press 'W' in the fishing scene to see the active map's curve drawn over
// the painting.

// The moat of Naarden-Vesting, traced from assets/raw/backdrop-naarden.png.
// From x = 335 on, the water starts at the foot of the fortress wall; left
// of that it follows the bastion's corner, the stony shore and -- from
// x = 105 down to the jetty -- the reeds and rocks of the near bank.
const NAARDEN_WATERLINE = [
  [   0, 585], [  50, 580], [  65, 505], [ 105, 500], [ 110, 356],
  [ 140, 348], [ 165, 302], [ 190, 287], [ 240, 280], [ 270, 272],
  [ 330, 267], [ 336, 253], [1280, 252],
];

// The mountain lake in France, traced from assets/raw/backdrop-france.png.
// From x = 250 on, the water starts at the stones of the far shore; left of
// that it follows the reeds, the rowing boat and the near bank down to the
// grass beside the pontoon.
const FRANCE_WATERLINE = [
  [   0, 520], [  58, 520], [  64, 354], [ 100, 340], [ 176, 333],
  [ 230, 300], [ 250, 268], [1280, 266],
];

// The Greek coast, traced from assets/raw/backdrop-greece.png. From x = 380
// on, the open sea runs up to the horizon (GREECE_HORIZON, below); left of
// that the water ends at the foot of the headland with the chapel.
const GREECE_SKY = 0.223;
const GREECE_HORIZON = GREECE_SKY + 0.005;
const GREECE_HORIZON_Y = WORLD_TOP + GREECE_HORIZON * WORLD_HEIGHT;
const GREECE_WATERLINE = [
  [   0, 150], [ 110, 142], [ 200, 137], [ 290, 120], [ 365, 110],
  [ 380, GREECE_HORIZON_Y], [1280, GREECE_HORIZON_Y],
];

// The South Pole, traced from assets/raw/backdrop-antarctica.png. From
// x = 400 on, the open sea runs up to the glaciers on the horizon; left of
// that the water ends at the ice shore where the penguins stand.
// The big ocean, from assets/raw/backdrop-ocean.png: open sea to the
// horizon everywhere.
const OCEAN_SKY = 0.203;
const OCEAN_HORIZON = OCEAN_SKY + 0.005;

const ICE_SKY = 0.212;
const ICE_HORIZON = ICE_SKY + 0.005;
const ICE_HORIZON_Y = WORLD_TOP + ICE_HORIZON * WORLD_HEIGHT;
const ICE_WATERLINE = [
  [   0, 143], [ 100, 137], [ 250, 125], [ 390, 115],
  [ 400, ICE_HORIZON_Y], [1280, ICE_HORIZON_Y],
];

/**
 * A horizon as a fraction of the painting's height (0 = top, 1 = bottom)
 * -> a flat two-point waterline in design coordinates.
 */
function flatHorizon(fraction) {
  const y = WORLD_TOP + fraction * WORLD_HEIGHT;
  return [[0, y], [1280, y]];
}

/** Build the "where does water start at this x" lookup for a waterline. */
function makeWaterTopAt(samples) {
  const last = samples.length - 1;
  return (x) => {
    if (x <= samples[0][0]) return samples[0][1];
    if (x >= samples[last][0]) return samples[last][1];
    // Binary search for the bracketing pair, then interpolate.
    let lo = 0, hi = last;
    while (hi - lo > 1) {
      const mid = (lo + hi) >> 1;
      if (samples[mid][0] <= x) lo = mid; else hi = mid;
    }
    const [x0, y0] = samples[lo];
    const [x1, y1] = samples[hi];
    return y0 + (y1 - y0) * ((x - x0) / (x1 - x0));
  };
}

// ---------------------------------------------------------------------------
// The maps
// ---------------------------------------------------------------------------
//
// Fields:
//   id              save-data key and scene parameter
//   backdropKey     Phaser texture key of the painting (still image)
//   backdropImage   its file (made by scripts/make_paintings.py)
//   backdropVideo   optional: a looping video of the same painting in
//                   which the water moves (made by scripts/make_water.py).
//                   The still is shown at once, the video takes over as
//                   soon as it has loaded.
//   skyMask         alpha image of the painting's sky, for the clouds
//   skyMaskFraction how much of the painting's height that image covers
//   clouds          the layers of clouds drifting across the sky, far one
//                   first (painted into this map's own sky and lifted off
//                   it again: scripts/make_clouds.py). Each is a long
//                   transparent picture that repeats:
//                     src     the picture
//                     height  design px of sky it spans, from the top of
//                             the painting downwards
//                     speed   drift in design px per second (far = slow)
//                     alpha   opacity (far = fainter, as through haze)
//                   (The "look what we caught" painting shows the children,
//                   so it belongs to a team AND a map: see catchBgKey().)
//   seat            design x/y of the bottom-left corner of the tackle box
//                   the angler sits on: where the crew is on this
//                   painting's jetty or pier (systems/Crew.js).
//   landing         design x/y of the spot on the water, right at the jetty
//                   or the foot of the pier, where a fish (or a lure) is
//                   drawn to before it is lifted out. A slack line also
//                   comes down onto the water between here and the float.
//   dry             the jetty or pier as it stands in the picture -- top,
//                   front and posts -- as a polygon of [x, y] points: below
//                   the waterline, but not water. A float cannot land on it.
//   floes           optional: more such polygons out on the water (an ice
//                   floe with polar bears on it)
//   fishing         optional: 'troll' -- whatever is on the line is let out
//                   behind a boat under way and trolled there (FishingScene:
//                   no float, no retrieve; a long wait, then a long fight)
//   trophy          optional: 'weigh' -- a catch is shown at the weighing
//                   station (TrophyScene) instead of the catch screen
//   boats           optional: fished from a boat of the player's choice
//                   (data/boats.js; the float button picks it): the chosen
//                   boat's painting and video are shown instead
//   featured        optional: on the map screen this card hangs apart,
//                   bigger and in gold -- the last, biggest level
//   waterline       see above
//   depthFarY       design y where a cast counts as "far away" (the float
//                   is drawn smallest there, full size at the jetty)
//   defaultBait     what is on the hook the first time you fish here
//   nlName          what the place is called: spoken when it is chosen
//                   (the phrase `map_<id>` of a voice atlas)
//   music           ambient loop key; falls back to the lake's if missing
//   wake            only where `fishing` is 'troll': a cast lands where the
//                   water was tapped, but at least as far out as `nearY`;
//                   the sea takes it back a little the way the wake runs,
//                   from `from` (just behind the stern) to `to` (where it
//                   meets the horizon)
//   leap            optional: where a trophy's last leap is (x, y of the
//                   water where it comes up, and the widest it may be);
//                   else beside the landing spot
//   fightMusic      optional: the exciting version of it, cross-faded in
//                   when a fish strikes and out again once it is landed
//                   or gone (the big ocean)
//   waterTint       the colour something takes on deep in this water (a
//                   lure being reeled in: systems/LureSwim.js)
//   voiceVolume     how loud the voice speaks here, as a share of its usual
//                   volume (1 if left out): on the pier it has the waves,
//                   the gulls and louder music to speak over
//   ambience        what is heard here besides the music (systems/
//                   Ambience.js): a `bed` that goes round and round, and
//                   sounds that are `passing` now and then. `every` and
//                   `first`: how many seconds until the next one and until
//                   the first one, as [shortest, longest]; `volume` as
//                   [softest, loudest] (the files all have the same
//                   loudness, see scripts/make_ambience.py); `vary`: how far
//                   its pitch may wander, as a share (0.07 = 7 % up or down)

// (The Greek coast's horizon is with its waterline, above.)
// The horizon of assets/raw/backdrop-sea.png lies 24.5% down the painting;
// casting starts a hair below it, so a float never sits ON the line.
const SEA_SKY = 0.245;
const SEA_HORIZON = SEA_SKY + 0.005;

const MAP_DEFS = [
  {
    id: 'lake',
    // The id stays 'lake' for good: it is in every player's save data.
    nlName: 'Naarden-Vesting',
    backdropKey: 'backdrop',
    backdropImage: 'clean/backdrop-naarden.jpg',
    backdropVideo: 'clean/backdrop-naarden.mp4',
    skyMask: 'clean/sky-mask-naarden.png',
    skyMaskFraction: 320 / 720,
    // Each picture spans the top 28% of the painting (the same share as
    // in scripts/make_clouds.py) and is wider than the screen, so no cloud
    // is on screen twice.
    clouds: [
      { src: 'clean/clouds-lake-back.png',  height: 0.28 * WORLD_HEIGHT, speed: 1.4, alpha: 0.95 },
      { src: 'clean/clouds-lake-front.png', height: 0.28 * WORLD_HEIGHT, speed: 3.6, alpha: 1 },
    ],
    seat: { x: 268, y: 618 },
    landing: { x: 612, y: 634 },
    dry: [
      [0, 568], [319, 523], [580, 588], [580, 632], [534, 640], [534, 718], [480, 718],
      [480, 655], [322, 698], [322, 795], [262, 795], [262, 714], [62, 768], [62, 840], [0, 840],
    ],
    waterline: NAARDEN_WATERLINE,
    depthFarY: 252,
    waterTint: 0x3f7a72,          // the moat: green
    defaultBait: 'wormen',
    music: 'ambient',
    ambience: {
      bed: { name: 'lake-birds', volume: 0.5 },
      passing: [
        // A fish jumps somewhere on the moat.
        { name: 'lake-plons', every: [25, 70], first: [12, 40], volume: [0.3, 0.6], vary: 0.06 },
        // The bells of the Grote Kerk, across the water.
        { name: 'lake-bells', every: [150, 330], first: [45, 120], volume: [0.3, 0.45] },
      ],
    },
  },
  {
    // The game's very first painting, a mountain lake, moved to France: a
    // floating pontoon on wine barrels, a village and a chateau across the
    // water. Its fish are those of clear, cold water.
    id: 'france',
    nlName: 'Frankrijk',
    backdropKey: 'backdrop-france',
    backdropImage: 'clean/backdrop-france.jpg',
    backdropVideo: 'clean/backdrop-france.mp4',
    skyMask: 'clean/sky-mask-france.png',
    skyMaskFraction: 320 / 720,
    clouds: [
      { src: 'clean/clouds-france-back.png',  height: 0.28 * WORLD_HEIGHT, speed: 1.3, alpha: 0.95 },
      { src: 'clean/clouds-france-front.png', height: 0.28 * WORLD_HEIGHT, speed: 3.4, alpha: 1 },
    ],
    // In the middle of the pontoon's planks, between its two mooring poles
    // and well back from its front edge.
    seat: { x: 196, y: 598 },
    landing: { x: 640, y: 648 },
    // Deck, barrels and both poles.
    dry: [
      [0, 494], [92, 520], [95, 402], [141, 402], [143, 530], [532, 592], [535, 447],
      [589, 447], [591, 676], [550, 709], [422, 735], [335, 776], [128, 840], [0, 840],
    ],
    waterline: FRANCE_WATERLINE,
    depthFarY: 266,
    waterTint: 0x4f97a6,          // clear mountain water: turquoise
    defaultBait: 'wormen',
    music: 'ambient',
    ambience: {
      bed: { name: 'lake-birds', volume: 0.5 },
      passing: [
        // A trout rises.
        { name: 'lake-plons', every: [20, 60], first: [10, 35], volume: [0.3, 0.6], vary: 0.06 },
        // The bells of the village church across the lake.
        { name: 'lake-bells', every: [150, 330], first: [60, 150], volume: [0.3, 0.45] },
      ],
    },
  },
  {
    id: 'sea',
    nlName: 'Noordzee',
    backdropKey: 'backdrop-sea',
    backdropImage: 'clean/backdrop-sea.jpg',
    backdropVideo: 'clean/backdrop-sea.mp4',
    skyMask: 'clean/sky-mask-sea.png',
    skyMaskFraction: 320 / 720,
    // Each picture spans the whole sky, down to the horizon.
    clouds: [
      { src: 'clean/clouds-sea-back.png',  height: SEA_SKY * WORLD_HEIGHT, speed: 1.5, alpha: 0.95 },
      { src: 'clean/clouds-sea-front.png', height: SEA_SKY * WORLD_HEIGHT, speed: 4,   alpha: 1 },
    ],
    // Well back from the edge, on the paving of the pier's top.
    seat: { x: 214, y: 526 },
    landing: { x: 668, y: 690 },
    dry: [
      [0, 480], [172, 444], [300, 450], [468, 430], [522, 432], [566, 478], [600, 505],
      [620, 735], [540, 770], [400, 792], [315, 840], [0, 840],
    ],
    waterline: flatHorizon(SEA_HORIZON),
    depthFarY: WORLD_TOP + SEA_HORIZON * WORLD_HEIGHT,
    waterTint: 0x2c5a86,          // the North Sea: deep blue
    defaultBait: 'zeepier',
    music: 'relaxing',
    voiceVolume: 1.15,
    ambience: {
      bed: { name: 'sea-waves', volume: 0.6 },
      passing: [
        { name: 'sea-gulls', every: [22, 60], first: [8, 25], volume: [0.18, 0.38], vary: 0.07 },
        // A ship far out.
        { name: 'sea-horn', every: [140, 320], first: [50, 130], volume: [0.4, 0.55] },
      ],
    },
  },
  {
    // A rocky coast in Greece: pale limestone to fish from, clear turquoise
    // water over sand and weed, a headland with pines and a white chapel,
    // islands in the haze.
    id: 'greece',
    nlName: 'Griekenland',
    backdropKey: 'backdrop-greece',
    backdropImage: 'clean/backdrop-greece.jpg',
    backdropVideo: 'clean/backdrop-greece.mp4',
    skyMask: 'clean/sky-mask-greece.png',
    skyMaskFraction: 320 / 720,
    // A clear summer sky: only a few thin clouds, down to the horizon.
    clouds: [
      { src: 'clean/clouds-greece-back.png',  height: GREECE_SKY * WORLD_HEIGHT, speed: 1.2, alpha: 0.85 },
      { src: 'clean/clouds-greece-front.png', height: GREECE_SKY * WORLD_HEIGHT, speed: 3,   alpha: 0.95 },
    ],
    // On the flat top of the rock, well back from where it drops into the sea.
    seat: { x: 270, y: 575 },
    landing: { x: 770, y: 640 },
    // The rock: its flat top, and its broken front down to the water.
    dry: [
      [0, 395], [95, 440], [175, 445], [420, 452], [620, 500], [650, 560], [725, 605],
      [735, 635], [680, 700], [700, 765], [625, 840], [0, 840],
    ],
    waterline: GREECE_WATERLINE,
    depthFarY: GREECE_HORIZON_Y,
    waterTint: 0x2a9fa8,          // clear Greek water: bright turquoise
    defaultBait: 'garnaal',
    music: 'relaxing',
    voiceVolume: 1.1,
    ambience: {
      bed: { name: 'greece-waves', volume: 0.55 },
      passing: [
        // Cicadas in the pines on the headland, in the heat.
        { name: 'greece-cicadas', every: [30, 80], first: [6, 20], volume: [0.25, 0.45], vary: 0.05 },
        { name: 'sea-gulls', every: [50, 120], first: [25, 60], volume: [0.14, 0.28], vary: 0.07 },
        // The bell of the chapel across the bay.
        { name: 'lake-bells', every: [180, 360], first: [70, 160], volume: [0.25, 0.38] },
      ],
    },
  },
  {
    // The South Pole: the edge of the ice, with an igloo and a fire in an
    // iron bowl to keep warm by, dark icy water with icebergs, penguins on
    // the shore and polar bears on a floe. (Polar bears really live at the
    // North Pole; here they keep the penguins company.)
    id: 'antarctica',
    nlName: 'Zuidpool',
    backdropKey: 'backdrop-antarctica',
    backdropImage: 'clean/backdrop-antarctica.jpg',
    backdropVideo: 'clean/backdrop-antarctica.mp4',
    skyMask: 'clean/sky-mask-antarctica.png',
    skyMaskFraction: 320 / 720,
    clouds: [
      { src: 'clean/clouds-antarctica-back.png',  height: ICE_SKY * WORLD_HEIGHT, speed: 1.2, alpha: 0.9 },
      { src: 'clean/clouds-antarctica-front.png', height: ICE_SKY * WORLD_HEIGHT, speed: 3.2, alpha: 1 },
    ],
    // On the flat snow, between the igloo and the edge of the ice; the fire
    // burns at their left.
    seat: { x: 270, y: 580 },
    // (The boy standing beside the angler a step further from the fire, and
    // Dirk a little more in front: there is little room between them here.)
    crew: { buddy: { dx: -48, dy: 8 }, dog: { dx: -20, dy: 58 } },
    landing: { x: 770, y: 640 },
    // The igloo and the ice: its flat top and the cliff with its icicles.
    dry: [
      [0, 240], [40, 242], [95, 275], [130, 330], [140, 425], [300, 430], [460, 440],
      [560, 470], [700, 495], [715, 530], [712, 640], [650, 680], [560, 720], [530, 780],
      [520, 840], [0, 840],
    ],
    // The floe with the polar bears.
    floes: [
      [[1022, 145], [1120, 108], [1250, 140], [1252, 172], [1030, 172]],
    ],
    waterline: ICE_WATERLINE,
    depthFarY: ICE_HORIZON_Y,
    waterTint: 0x23708f,          // polar water: deep, cold blue-teal
    defaultBait: 'krill',
    music: 'ambient',
    voiceVolume: 1.1,
    ambience: {
      // Small waves against the ice, and the fire crackling beside the crew.
      bed: { name: 'ice-water', volume: 0.65 },
      passing: [
        // Far away an iceberg breaks off: a boom, and a long rumble.
        { name: 'ice-calving', every: [120, 260], first: [40, 100], volume: [0.4, 0.55], vary: 0.05 },
      ],
    },
  },
  {
    // The big ocean -- the last, biggest level. In the cockpit of a
    // big-game fishing boat under way, looking back over its stern: the
    // flat back wall runs straight across, the children sit on the teak
    // deck in front of it, and the wake starts right behind it and streams
    // away to the horizon; an island with a volcano far off. Nothing on
    // deck. (November 2026: the first painting had the fighting chair under
    // the dog and rods where the rod swings back; the second a slanted
    // stern in a corner that looked like the bow.) Fished by trolling; a
    // catch is weighed in the harbour.
    id: 'ocean',
    nlName: 'Grote oceaan',
    featured: true,
    fishing: 'troll',
    trophy: 'weigh',
    // Fished from a boat of your choice (data/boats.js): its painting and
    // video take the place of the ones below, which are the first boat's.
    boats: true,
    // The volcano on the island far away erupts now and then: a modest
    // plume, glowing lumps, lava down some of its gullies -- and then,
    // slowly, back to green (src/systems/Volcano.js). Design px: its
    // crater, and each gully from the crater down (they stop well above
    // the village on the shore). Seconds: before the first, between two.
    volcano: {
      crater: { x: 345, y: 11 },
      flows: [
        [[343, 12], [338, 19], [331, 27], [322, 35], [311, 43], [300, 50]],
        [[347, 13], [349, 21], [352, 30], [355, 39], [357, 48]],
        [[352, 13], [361, 20], [372, 27], [385, 35], [397, 43], [407, 49]],
      ],
      firstS: [40, 80],
      everyS: [170, 290],
    },
    backdropKey: 'backdrop-ocean',
    backdropImage: 'clean/backdrop-ocean.jpg',
    backdropVideo: 'clean/backdrop-ocean.mp4',
    skyMask: 'clean/sky-mask-ocean.png',
    skyMaskFraction: 320 / 720,
    clouds: [
      { src: 'clean/clouds-ocean-back.png',  height: OCEAN_SKY * WORLD_HEIGHT, speed: 1.6, alpha: 0.95 },
      { src: 'clean/clouds-ocean-front.png', height: OCEAN_SKY * WORLD_HEIGHT, speed: 4.2, alpha: 1 },
    ],
    // On the teak deck, close to the stern: the rod reaches over it.
    seat: { x: 290, y: 650 },
    // Brought up to the stern, in the white of the wake.
    landing: { x: 700, y: 418 },
    // A cast lands at least this far out (design y); the wake runs from
    // the stern to the horizon.
    wake: { nearY: 380, from: { x: 705, y: 425 }, to: { x: 715, y: 80 } },
    // The last leap: in the wake behind the boat, clear of the children,
    // at most this wide (its tail must stay above the stern).
    leap: { x: 880, y: 290, width: 460 },
    // The boat: the deck, the stern and the two sides.
    dry: [
      [0, 408], [50, 428], [1235, 428], [1280, 408], [1280, 840], [0, 840],
    ],
    waterline: flatHorizon(OCEAN_HORIZON),
    depthFarY: WORLD_TOP + OCEAN_HORIZON * WORLD_HEIGHT,
    waterTint: 0x1d4f9a,          // the open ocean: deep cobalt blue
    defaultBait: 'rokjeslure',
    music: 'ocean',
    fightMusic: 'ocean-fight',
    voiceVolume: 1.2,
    ambience: {
      // The engines, and the sea rushing past the hull and churning in the wake.
      bed: { name: 'ocean-boat', volume: 0.55 },
      passing: [
        // The seabirds diving over a shoal.
        { name: 'sea-gulls', every: [30, 80], first: [12, 30], volume: [0.16, 0.32], vary: 0.07 },
      ],
    },
  },
];

/** Is (x, y) inside the polygon? (Even-odd rule.) */
function insidePolygon(points, x, y) {
  let inside = false;
  for (let i = 0, j = points.length - 1; i < points.length; j = i++) {
    const [xi, yi] = points[i];
    const [xj, yj] = points[j];
    if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}

export const MAPS = MAP_DEFS.map((def) => {
  const waterTopAt = makeWaterTopAt(def.waterline);
  const dryParts = [def.dry || [], ...(def.floes || [])].filter((p) => p.length >= 3);
  return Object.freeze({
    ...def,
    /** Design y where water starts at design x. */
    waterTopAt,
    /** Every outline on the water that is not water: the jetty, and any floes. */
    dryParts,
    /** Can something float at design (x, y)? Below the waterline, not on the jetty. */
    isWater: (x, y) => y >= waterTopAt(x) && !dryParts.some((p) => insidePolygon(p, x, y)),
    /** Highest point of the waterline (smallest y). */
    waterMinY: Math.min(...def.waterline.map((p) => p[1])),
  });
});

export const MAPS_BY_ID = Object.fromEntries(MAPS.map((m) => [m.id, m]));

export const DEFAULT_MAP_ID = 'lake';

/**
 * The "look what we caught" painting of a team on a map: texture key and
 * file (made by scripts/make_paintings.py from assets/raw/catch-*.png).
 */
export function catchBgKey(teamId, mapId) {
  return `catch-${teamId}-${mapId}`;
}
export function catchBgImage(teamId, mapId) {
  return `clean/catch-${teamId}-${mapId}.jpg`;
}

/** The map for an id, or the default map when the id is unknown. */
export function getMap(mapId) {
  return MAPS_BY_ID[mapId] || MAPS_BY_ID[DEFAULT_MAP_ID];
}
