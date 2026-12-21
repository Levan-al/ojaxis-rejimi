const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..");
const www = path.join(root, "www");
const files = ["index.html", "sw.js", "manifest.webmanifest", "robots.txt"];

fs.rmSync(www, { recursive: true, force: true });
fs.mkdirSync(www, { recursive: true });

for (const file of files) {
  fs.copyFileSync(path.join(root, file), path.join(www, file));
}

fs.cpSync(path.join(root, "icons"), path.join(www, "icons"), { recursive: true });
console.log("Copied web assets to www/");
