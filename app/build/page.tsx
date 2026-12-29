import { pageMeta } from '@/lib/seo'
import BucketHub from '@/components/BucketHub'

export const metadata = pageMeta({
  title: 'Build: beds, water systems, structures · Workshed',
  description: 'Beds, water systems, and structures. The math and the parts list before you cut anything.',
  path: '/build/',
})

export default function BuildPage() {
  return <BucketHub bucket="build" />
}
