// Names, scoring and links you can change without touching the game code.
const CONFIG = {
  // Paste the GWiST website address here. The footer link stays hidden while this is empty.
  websiteUrl: "",

  puzzlesPerLab: 6,

  scoring: {
    base: 100,
    bossBonus: 60,
    speedBonus: 50,      // shrinks to 0 as the time bar empties
    toolCost: 30,        // Hint and Scan
    seconds: 30,
    bossSeconds: 45,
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
    [75, "Senior debugger"], [140, "Lead debugger"], [210, "Lab legend"],
  ],
};
