const fs = require('fs');
let content = fs.readFileSync('dashboard.html', 'utf8');

// The garbage strings might be read as utf8 but the file is corrupted.
// We will replace all non-ASCII characters, and specific strings.
content = content.replace(/[^\x00-\x7F]+/g, "");

// Removing remaining ASCII pieces of garbled text like dY'< or dY"?
const asciiGarbage = [
  "dY'<", "dY\"^", "dY'", "dY\"S", "dY'3", "dY\",", "dYss", "dY _", "dY'_",
  "dY?", "dY`", "dY\"\"", "dY\"'", "dYOY", "dYs", "dY\"?", "dY\"  ",
  "dY", "A", "?O", "?\"", "-", "s", "-?", "؋,?", "sT,?", ">,?", "-,?",
  "????", "????????", "z  ", "o ", "?", "+'", "o%,?", "O"
];

// Wait, replacing 's', 'A', 'O', '-' is very dangerous as they appear in normal text!
// Let's only remove specific complex patterns.
const safeGarbage = [
  "dY'<", "dY\"^", "dY'3", "dY\",", "dYss", "dY _", "dY'_",
  "dY\"\"", "dY\"'", "dYOY", "dY\"?", "dY\"  ", "dY", 
  "؋,?", "sT,?", ">,?", "-,?", "o%,?"
];

safeGarbage.forEach(str => {
    content = content.split(str).join("");
});

fs.writeFileSync('dashboard.html', content, 'utf8');
