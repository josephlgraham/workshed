import type { Metadata } from 'next'

const TAGLINE = 'Calculators and tools for the serious gardener.'

/**
 * Per-page metadata. Every page calls this with its own path, so its canonical
 * link and share preview point at itself. The layout must not set a canonical:
 * pages inherit it, and then all of them claim to be the homepage.
 *
 * `title` is used as is; pass the brand along if the page wants it.
 */
export function pageMeta({ title, description = TAGLINE, path }: {
  title: string
  description?: string
  path: string
}): Metadata {
  return {
    title: { absolute: title },
    description,
    alternates: {
      canonical: path,
      types: { 'application/rss+xml': '/feed.xml' },
    },
    openGraph: {
      type: 'website',
      siteName: 'Workshed',
      url: path,
      title,
      description,
      images: [{ url: '/og.png', width: 1200, height: 630, alt: 'Workshed' }],
    },
    twitter: { card: 'summary_large_image', title, description, images: ['/og.png'] },
  }
}
