const fs = require("fs"), zlib = require("zlib"); require("../engine.js");
const W = "/home/claude/web/data/";
module.exports = async () => VNBT.loadData(async f => { const b = zlib.gunzipSync(fs.readFileSync(W + f.replace(".txt", ".bin.gz"))); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); }, async f => JSON.parse(fs.readFileSync(W + f)));
