#!/usr/bin/env node
/** Run adrisin~funded-hiring-leads synchronously and export JSON + CSV. */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ACTOR_ID = 'adrisin~funded-hiring-leads';
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, '../..');

function csvEscape(val) {
  if (val === null || val === undefined) return '';
  let str;
  if (Array.isArray(val)) str = val.some((x) => x !== null && typeof x === 'object') ? JSON.stringify(val) : val.join('; ');
  else if (typeof val === 'object') str = JSON.stringify(val);
  else str = String(val);
  return /["\r\n,]/.test(str) ? `"${str.replace(/"/g, '""')}"` : str;
}

const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error('Error: set APIFY_TOKEN in your environment.');
  process.exit(1);
}

const apiBase = (process.env.APIFY_API_BASE || 'https://api.apify.com').replace(/\/+$/, '');
const outDir = process.env.OUTPUT_DIR || rootDir;
fs.mkdirSync(outDir, { recursive: true });

const inputBody = fs.readFileSync(path.join(rootDir, 'data/sample-input.json'), 'utf8');
const url = `${apiBase}/v2/acts/${ACTOR_ID}/run-sync-get-dataset-items?maxTotalChargeUsd=0.50`;

const response = await fetch(url, {
  method: 'POST',
  headers: {
    Authorization: `Bearer ${token}`,
    'Content-Type': 'application/json',
    Accept: 'application/json',
  },
  body: inputBody,
});

if (!response.ok) {
  console.error(`HTTP ${response.status}: ${await response.text()}`);
  process.exit(1);
}

const items = await response.json();
if (!Array.isArray(items)) {
  console.error('Error: expected JSON array from Apify dataset items endpoint.');
  process.exit(1);
}

const jsonPath = path.join(outDir, 'results-js.json');
fs.writeFileSync(jsonPath, `${JSON.stringify(items, null, 2)}\n`, 'utf8');

const csvPath = path.join(outDir, 'results-js.csv');
if (items.length > 0) {
  const headers = Object.keys(items[0]);
  const lines = [
    headers.join(','),
    ...items.map((row) => headers.map((h) => csvEscape(row[h])).join(',')),
  ];
  fs.writeFileSync(csvPath, `${lines.join('\n')}\n`, 'utf8');
} else {
  fs.writeFileSync(csvPath, '', 'utf8');
}

console.log(`Saved ${items.length} items to ${jsonPath} and ${csvPath}`);
