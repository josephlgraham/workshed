// Tell Bing (and the search tools that read its index) that the site changed.
// Runs after each deploy. It sends every address in the live sitemap; there are
// about twenty and deploys are rare. The key in public/indexnow-key.txt is
// public on purpose: IndexNow checks that this site serves it.
import { readFile } from 'node:fs/promises'

const SITE = 'https://workshed.garden'
const key = (await readFile(new URL('../public/indexnow-key.txt', import.meta.url), 'utf8')).trim()
const sitemap = await (await fetch(`${SITE}/sitemap.xml`)).text()
const urlList = [...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map((m) => m[1])
if (!urlList.length) throw new Error('no addresses in the live sitemap')

const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify({ host: 'workshed.garden', key, keyLocation: `${SITE}/indexnow-key.txt`, urlList }),
})
console.log(`IndexNow answered ${res.status} for ${urlList.length} addresses`)
if (!res.ok) process.exit(1)
