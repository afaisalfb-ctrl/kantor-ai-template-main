// FILE BARU - WEEKLY ONLY - TIDAK MENGUBAH DAILY - LOCKED DAILY AMAN
// @ts-ignore - node fs, di-run via tsx/node
import { readFileSync } from "fs";
const data = JSON.parse(readFileSync("src/laporan-weekly.json","utf-8"));
console.log("WEEKLY REPORT - 7 HARI TERAKHIR");
console.log(JSON.stringify(data, null, 2));
