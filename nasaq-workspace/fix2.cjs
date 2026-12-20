const fs=require('fs');
let s=fs.readFileSync("src/App.vue","utf8");
s=s.replace("</button><header","</button");
fs.writeFileSync("src/App.vue", s);
console.log("FIXED - تصلح!");
