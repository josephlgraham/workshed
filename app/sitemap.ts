import type { MetadataRoute } from 'next'

export const dynamic = 'force-static'

const SITE_URL = 'https://workshed.garden'

const STATIC_ROUTES = [
  '',
  '/about',
  '/build',
  '/contact',
  '/disclosure',
  '/field',
  '/garden',
  '/grow',
  '/plan',
  '/privacy',
  '/tools',
  '/tools/compost-ratio',
  '/tools/frost-dates',
  '/tools/hugelkultur',
  '/tools/mulch',
  '/tools/rainwater',
  '/tools/seed-starting',
  '/tools/soil-volume',
  '/tools/square-foot',
  '/tools/worm-bin',
]

// Keep in sync with NOTES in app/field/[slug]/page.tsx
const FIELD_NOTE_SLUGS = ['workshed-has-a-facebook-page-now', 'a-ram-pump-for-the-stream']

// Addresses end in a slash because that is where the pages are served. Without
// it every entry is a redirect. The colophon is noindex, so it stays out.
export default function sitemap(): MetadataRoute.Sitemap {
  return [
    ...STATIC_ROUTES.map((path) => ({ url: `${SITE_URL}${path}/` })),
    ...FIELD_NOTE_SLUGS.map((slug) => ({ url: `${SITE_URL}/field/${slug}/` })),
    { url: `${SITE_URL}/games/sort-it.html` },
  ]
}
