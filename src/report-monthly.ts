// FILE BARU - MONTHLY ONLY - TIDAK MENGUBAH DAILY - LOCKED DAILY AMAN
// @ts-ignore - node fs, di-run via tsx/node
import { readFileSync } from "fs";
const data = JSON.parse(readFileSync("src/laporan-monthly.json","utf-8"));
console.log("MONTHLY REPORT - 30 HARI TERAKHIR");
console.log(JSON.stringify(data, null, 2));
