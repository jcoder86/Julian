// Who is fishing. A team is a save profile plus the figures on the jetty:
// one boy with the rod (the "angler") and his companion (the "buddy").
//
// The pictures themselves, and how they fit together, are described by
// assets/clean/characters.json (written by scripts/make_characters.py);
// here is only what the GAME decides: who plays with whom, how tall they
// stand, and where the buddy is relative to the angler's seat.
//
// Pure data. Imports nothing, so any module can import it.

export const TEAMS = [
  {
    // Also the save profile (SaveSystem). 'julian' keeps the original,
    // un-prefixed storage keys.
    id: 'julian',
    label: 'Julian, Ollie & Dirk',
    collectionTitle: 'Vangst van Julian & Ollie',
    // `height`: design px from the top of the boy's head to the ground,
    // seated, in his "ready" pose.
    angler: { who: 'julian', height: 232 },
    // `dx`, `dy`: where the buddy's feet are, in design px from the
    // bottom-left corner of the angler's seat. Since December 2026 the
    // buddy is Ollie, Julian's little brother, standing beside him...
    buddy: { who: 'olliebuddy', height: 208, dx: -70, dy: 6 },
    // ...and Dirk is always there too, sitting on the angler's other side,
    // looking at the water (clear of the rod as it swings back). A map or
    // boat may put them elsewhere: `crew` in maps.js / boats.js.
    dog: { who: 'dirk', height: 126, dx: 200, dy: 10 },
    // How tall they REALLY are, in cm (standing; the dog sitting): at the
    // weighing station of the big ocean they stand beside the catch at
    // their true size, so a shark towers over them (TrophyScene). Ollie's
    // 92 cm is an estimate (a toddler of two and a half).
    trophy: [{ who: 'julian', cm: 105 }, { who: 'ollie', cm: 92 }, { who: 'dirk', cm: 40 }],
    // Either brother can hold the rod (December 2026), as in James & Boaz;
    // one catch book. Ollie with the rod ('ollierod', his yellow tackle
    // box) and Julian standing beside him ('julianbuddy').
    lineups: {
      julian: { face: 'julian' },
      ollie: {
        face: 'ollie',
        look: 'julian-ollie',
        // Each boy as big as in the other line-up: his face and boots
        // measured on both pictures (December 2026), a touch towards how
        // tall they really are -- only who sits and who stands changes.
        angler: { who: 'ollierod', height: 192 },
        buddy: { who: 'julianbuddy', height: 285, dx: -90, dy: 6 },
        // (Ollie is smaller: his rod's tip, and the rig hanging from it, are
        // nearer -- Dirk sits a little closer, clear of it.)
        dog: { who: 'dirk', height: 126, dx: 156, dy: 12 },
        trophy: [{ who: 'ollie', cm: 92 }, { who: 'julian', cm: 105 }, { who: 'dirk', cm: 40 }],
      },
    },
  },
  {
    // This profile was called "guest" when it was a try-it-out button, and
    // became James's own save. The id is in his save data: it stays.
    id: 'guest',
    label: 'James & Boaz',
    collectionTitle: 'Vangst van James & Boaz',
    angler: { who: 'james', height: 262 },
    buddy: { who: 'boaz', height: 196, dx: -68, dy: 6 },
    trophy: [{ who: 'james', cm: 120 }, { who: 'boaz', cm: 104 }],
    // Either boy can hold the rod (December 2026): a button in the game
    // swaps them (SaveSystem remembers who, `angler`). They share one catch
    // book -- it is one team, one save. `lineups`: who fishes, and what
    // changes then; the first is the team as written above. The figures of
    // Boaz with a rod ('boazrod') and of James standing beside him
    // ('jamesbuddy') are their own sets of pictures (characters.json);
    // `look` is the catch-screen painting, `face` his picture on the swap
    // button (shown while the other one fishes: tap, and he takes the rod).
    lineups: {
      james: { face: 'james' },
      boaz: {
        face: 'boaz',
        look: 'guest-boaz',
        // Each boy as big as when James fishes: his face and boots measured
        // on both pictures (December 2026), a touch towards how tall they
        // really are -- Boaz does not grow when he gets the rod, and James
        // stays the bigger one.
        angler: { who: 'boazrod', height: 195 },
        buddy: { who: 'jamesbuddy', height: 330, dx: -100, dy: 6 },
        // At the weighing station the one who caught it stands by the fish.
        trophy: [{ who: 'boaz', cm: 104 }, { who: 'james', cm: 120 }],
      },
    },
  },
  {
    // The grey "Gast" button: for whoever wants to try the game, or to
    // test something. NOTHING a visitor catches is kept -- SaveSystem holds
    // this profile in memory only and empties it at every start. (Not to
    // be confused with the profile 'guest' above, which is James's.)
    id: 'visitor',
    label: 'Gast',
    collectionTitle: 'Vangst van de gast',
    visitor: true,
    // A visitor has no figures or paintings of his own: he borrows these.
    lookOf: 'julian',
    angler: { who: 'julian', height: 232 },
    buddy: { who: 'dirk', height: 126, dx: -64, dy: 4 },
    trophy: [{ who: 'julian', cm: 105 }, { who: 'dirk', cm: 40 }],
  },
];

export const TEAMS_BY_ID = Object.fromEntries(TEAMS.map((t) => [t.id, t]));

/** The team for a save profile; an unknown profile plays as the first team. */
export function getTeam(profileId) {
  return TEAMS_BY_ID[profileId] || TEAMS[0];
}

/**
 * Whose catch-screen paintings a team is shown in: its line-up's (Boaz with
 * the rod), its own, or a borrowed one's.
 */
export function lookTeamId(team) {
  return team.look || team.lookOf || team.id;
}

/** Every catch-screen painting there is (each team's, each line-up's). */
export function allLooks() {
  const looks = new Set();
  for (const team of TEAMS) {
    looks.add(lookTeamId(team));
    for (const id of lineupIds(team)) looks.add(lookTeamId(lineupOf(team, id)));
  }
  return [...looks];
}

/** Who can hold the rod in this team ([] when only one ever does). */
export function lineupIds(team) {
  return team.lineups ? Object.keys(team.lineups) : [];
}

/**
 * The team as it fishes with `lineupId` at the rod: its figures, trophy
 * line and paintings. An unknown id (or a team of one line-up) is the team
 * as written. `lineup` says which it is.
 */
export function lineupOf(team, lineupId) {
  const ids = lineupIds(team);
  if (!ids.length) return team;
  const id = ids.includes(lineupId) ? lineupId : ids[0];
  return { ...team, ...team.lineups[id], lineup: id };
}

/** Is this the profile of which nothing is kept? */
export function isVisitorProfile(profileId) {
  return !!(TEAMS_BY_ID[profileId] && TEAMS_BY_ID[profileId].visitor);
}
