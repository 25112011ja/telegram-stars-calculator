#!/usr/bin/env node
/**
 * CLI Telegram Stars Price & Store Fee Calculator (Node.js ESM).
 */

const STORE_USD_PER_STAR = 0.02;
const DIRECT_USD_PER_STAR = 0.015;
const RATES = { USD: 1.0, EUR: 0.93, UAH: 41.8, RUB: 98.0 };

const stars = Math.max(1, parseInt(process.argv[2] || '500', 10) || 500);
const storeUsd = stars * STORE_USD_PER_STAR;
const directUsd = stars * DIRECT_USD_PER_STAR;
const saveUsd = storeUsd - directUsd;

console.log(`Telegram Stars Calculator (${stars} ⭐)`);
console.log(`  App Store / Google Play : $${storeUsd.toFixed(2)} | €${(storeUsd * RATES.EUR).toFixed(2)} | ${Math.round(storeUsd * RATES.UAH)} ₴ | ${Math.round(storeUsd * RATES.RUB)} ₽`);
console.log(`  Direct Gateway (@user)  : $${directUsd.toFixed(2)} | €${(directUsd * RATES.EUR).toFixed(2)} | ${Math.round(directUsd * RATES.UAH)} ₴ | ${Math.round(directUsd * RATES.RUB)} ₽`);
console.log(`  Estimated Savings       : $${saveUsd.toFixed(2)} (~${((saveUsd / storeUsd) * 100).toFixed(1)}%)`);
console.log('  Live Web Calculator     : https://stars-redirect-bot.mamkincase-worker.workers.dev/stars-calculator?s=s8_gh_calc');
