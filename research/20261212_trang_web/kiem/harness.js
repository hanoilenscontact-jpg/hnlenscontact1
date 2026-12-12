// Chay worker.js trong Node de kiem (gia lap postMessage)
const fs = require("fs"), vm = require("vm"); const nap = require("./nap.js");
module.exports = async () => {
  globalThis.importScripts = () => {}; const out = []; globalThis.postMessage = m => out.push(m);
  vm.runInThisContext(fs.readFileSync("/home/claude/web/worker.js", "utf8"));
  globalThis.__D = await nap(); vm.runInThisContext("D = globalThis.__D;");
  const call = async msg => { out.length = 0; await globalThis.onmessage({ data: msg }); const r = out.find(x => x.id === msg.id && (x.t === "ok" || x.t === "loi")); if (!r) throw new Error("khong co ket qua"); if (r.t === "loi") throw new Error(r.msg); return r.data; };
  return { call, D: globalThis.__D };
};
