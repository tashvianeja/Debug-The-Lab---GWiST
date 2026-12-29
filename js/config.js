// Names, scoring and links you can change without touching the game code.
const CONFIG = {
  // Paste the GWiST website address here. The footer link stays hidden while this is empty.
  websiteUrl: "",

  roundsPerSet: 5,       // up to two of these are bluffs with no bug
  firstPuzzle: "basics-1", // a new player's first round, played without a timer
  dailyRounds: 5,
  hearts: 3,
  bluffChance: 0.25,     // in Survival
  restockEvery: 5,       // Survival adds one of each lifeline after this many saves

  timer: {
    seconds: 45,
    bossSeconds: 75,
    wrongTapSeconds: 10,
    survivalCut: 1.5,    // seconds taken off the fuse each Survival round
    survivalFloor: 0.45, // but never below this share of the full time
  },

  scoring: {
    base: 100,
    bossBonus: 60,
    speedBonus: 50,      // shrinks to 0 as the fuse burns
  },

  // Floors of the tower from the ground up. Clear every set on a floor to power it and go up.
  labs: [
    { id: "basics",     name: "Basics",         color: "#5CC8F2", dark: "#1D5878", sets: 3 },
    { id: "conditions", name: "Conditions",     color: "#9AD65C", dark: "#3C6A2A", sets: 3 },
    { id: "loops",      name: "Loops",          color: "#FFBE3D", dark: "#7D5312", sets: 4 },
    { id: "strings",    name: "Strings and data", color: "#FF9B5E", dark: "#87432A", sets: 4 },
    { id: "algorithms", name: "Algorithms",     color: "#EE92C6", dark: "#743A63", sets: 4 },
    { id: "ml",         name: "Numbers and ML", color: "#58DDBE", dark: "#1C6A5E", sets: 4 },
    { id: "boss",       name: "Boss lab",       color: "#FF7A68", dark: "#84332F", sets: 5 },
  ],

  // Rank by how many different puzzles you have solved.
  ranks: [
    [0, "Intern"], [10, "Junior debugger"], [30, "Debugger"],
    [75, "Senior debugger"], [140, "Lead debugger"], [220, "Lab legend"],
  ],
};
