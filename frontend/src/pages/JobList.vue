<template>
	<div class="min-h-screen bg-gray-50">
		<!-- Header -->
		<header class="bg-white border-b border-gray-200">
			<div class="max-w-5xl mx-auto px-4 py-5 flex items-center justify-between">
				<div>
					<h1 class="text-2xl font-bold text-gray-900">HireLens</h1>
					<p class="text-sm text-gray-500 mt-0.5">Find your next opportunity</p>
				</div>
				<Button variant="subtle" @click="$router.push('/dashboard')">
					<template #prefix><FeatherIcon name="layout" class="w-4 h-4" /></template>
					For Employers
				</Button>
			</div>
		</header>

		<main class="max-w-5xl mx-auto px-4 py-10">
			<!-- Search -->
			<div class="mb-8">
				<div class="relative">
					<FeatherIcon name="search" class="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
					<input
						v-model="search"
						type="text"
						placeholder="Search jobs by title, company, or location..."
						class="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-300 bg-white text-gray-900 placeholder-gray-400"
					/>
				</div>
			</div>

			<!-- Loading -->
			<div v-if="jobsResource.loading" class="flex justify-center py-20">
				<LoadingIndicator class="w-8 h-8 text-blue-500" />
			</div>

			<!-- Error -->
			<div v-else-if="jobsResource.error" class="text-center py-20 text-red-500">
				Failed to load jobs. Please try again.
			</div>

			<!-- Empty state -->
			<div v-else-if="filteredJobs.length === 0" class="text-center py-20">
				<FeatherIcon name="briefcase" class="w-12 h-12 text-gray-300 mx-auto mb-4" />
				<p class="text-gray-500 text-lg">{{ search ? 'No jobs found.' : 'No jobs found.' }}</p>
			</div>

			<!-- Job grid -->
			<div v-else>
				<p class="text-sm text-gray-500 mb-4">{{ filteredJobs.length }} open position{{ filteredJobs.length !== 1 ? 's' : '' }}</p>
				<div class="grid gap-4 sm:grid-cols-1 lg:grid-cols-2">
					<JobCard v-for="job in filteredJobs" :key="job.name" :job="job" @click="$router.push(`/jobs/${job.name}`)" />
				</div>
			</div>
		</main>
	</div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { createResource, Button, LoadingIndicator, FeatherIcon } from 'frappe-ui'
import JobCard from '@/components/JobCard.vue'

const search = ref('')

const jobsResource = createResource({
	url: 'hirelens.hirelens.api.get_job_openings',
	auto: true,
})

const filteredJobs = computed(() => {
	const jobs = jobsResource.data || []
	if (!search.value) return jobs
	const q = search.value.toLowerCase()
	return jobs.filter(
		(j) =>
			j.job_title?.toLowerCase().includes(q) ||
			j.company?.toLowerCase().includes(q) ||
			j.location?.toLowerCase().includes(q) ||
			j.department?.toLowerCase().includes(q),
	)
})
</script>
