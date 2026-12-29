import { pageMeta } from '@/lib/seo'
import BucketHub from '@/components/BucketHub'

export const metadata = pageMeta({
  title: 'Plan: garden timing and layout · Workshed',
  description: 'Timing, layout, and what goes where. The planning tools and reading that save you a season of do-overs.',
  path: '/plan/',
})

export default function PlanPage() {
  return <BucketHub bucket="plan" />
}
