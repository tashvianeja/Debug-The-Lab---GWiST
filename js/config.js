// Names, scoring and links you can change without touching the game code.
const CONFIG = {
  // Paste the GWiST website address here. The footer link stays hidden while this is empty.
  websiteUrl: "",

  puzzlesPerLab: 6,      // one or two of these are bluffs with no bug
  dailyRounds: 5,
  hearts: 3,
  bluffChance: 0.25,     // in Survival
  restockEvery: 5,       // Survival adds one of each lifeline after this many saves
  lifelinesPerLab: 2,    // uses of each lifeline in a lab run. Daily and Survival start with 1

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

  labs: [
    { id: "basics",     name: "Basics",     color: "#70C6FF" },
    { id: "conditions", name: "Conditions",    color: "#4ADE94" },
    { id: "loops",      name: "Loops",   color: "#FFD24A" },
    { id: "strings",    name: "Strings and data",  color: "#FF9E64" },
    { id: "algorithms", name: "Algorithms", color: "#B79CFF" },
    { id: "ml",         name: "Numbers and ML",  color: "#5EE6D0" },
    { id: "boss",       name: "Boss lab", color: "#FF687A" },
  ],

  // Rank by how many different puzzles you have solved.
  ranks: [
    [0, "Intern"], [10, "Junior debugger"], [30, "Debugger"],
    [75, "Senior debugger"], [140, "Lead debugger"], [245, "Lab legend"],
  ],
};
