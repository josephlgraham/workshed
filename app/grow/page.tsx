import { pageMeta } from '@/lib/seo'
import BucketHub from '@/components/BucketHub'

export const metadata = pageMeta({
  title: 'Grow: soil, compost, pests · Workshed',
  description: 'Soil, compost, pests, and the ongoing work once things are in the ground.',
  path: '/grow/',
})

export default function GrowPage() {
  return <BucketHub bucket="grow" />
}
