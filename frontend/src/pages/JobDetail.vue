<template>
	<div class="min-h-screen bg-gray-50">
		<!-- Header -->
		<header class="bg-white border-b border-gray-200">
			<div class="max-w-3xl mx-auto px-4 py-4 flex items-center gap-3">
				<button class="text-gray-500 hover:text-gray-800 transition-colors" @click="$router.push('/')">
					<FeatherIcon name="arrow-left" class="w-5 h-5" />
				</button>
				<span class="text-gray-400">/</span>
				<span class="text-gray-600 text-sm truncate">{{ job?.job_title || 'Job Detail' }}</span>
			</div>
		</header>

		<main class="max-w-3xl mx-auto px-4 py-10">
			<!-- Loading -->
			<div v-if="jobResource.loading" class="flex justify-center py-20">
				<LoadingIndicator class="w-8 h-8 text-blue-500" />
			</div>

			<!-- Error / not found -->
			<div v-else-if="jobResource.error" class="text-center py-20">
				<FeatherIcon name="alert-circle" class="w-12 h-12 text-red-300 mx-auto mb-4" />
				<p class="text-gray-500">This job opening is no longer available.</p>
				<Button class="mt-6" @click="$router.push('/')">Back to Jobs</Button>
			</div>

			<template v-else-if="job">
				<!-- Job header card -->
				<div class="bg-white rounded-xl border border-gray-200 p-8 mb-6">
					<div class="flex items-start justify-between gap-4 flex-wrap">
						<div>
							<h1 class="text-2xl font-bold text-gray-900">{{ job.job_title }}</h1>
							<p class="text-lg text-gray-600 mt-1">{{ job.company }}</p>
						</div>
						<Badge v-if="job.job_type" :label="job.job_type" theme="blue" />
					</div>

					<div class="flex flex-wrap items-center gap-5 mt-5 text-sm text-gray-500">
						<span v-if="job.location" class="flex items-center gap-1.5">
							<FeatherIcon name="map-pin" class="w-4 h-4" />
							{{ job.location }}
						</span>
						<span v-if="job.department" class="flex items-center gap-1.5">
							<FeatherIcon name="briefcase" class="w-4 h-4" />
							{{ job.department }}
						</span>
						<span v-if="job.closes_on" class="flex items-center gap-1.5">
							<FeatherIcon name="clock" class="w-4 h-4" />
							Closes {{ formatDate(job.closes_on) }}
						</span>
					</div>

					<div class="mt-6 pt-6 border-t border-gray-100">
						<Button variant="solid" @click="$router.push(`/jobs/${route.params.id}/apply`)">
							Apply Now
						</Button>
					</div>
				</div>

				<!-- Description -->
				<div v-if="job.description" class="bg-white rounded-xl border border-gray-200 p-8 mb-6">
					<h2 class="font-semibold text-gray-900 mb-4">Job Description</h2>
					<div class="prose prose-gray max-w-none text-gray-700 leading-relaxed" v-html="job.description" />
				</div>

				<!-- Requirements -->
				<div v-if="job.requirements" class="bg-white rounded-xl border border-gray-200 p-8 mb-6">
					<h2 class="font-semibold text-gray-900 mb-4">Requirements</h2>
					<div class="prose prose-gray max-w-none text-gray-700 leading-relaxed" v-html="job.requirements" />
				</div>

				<!-- Bottom CTA -->
				<div class="bg-blue-50 rounded-xl border border-blue-100 p-8 text-center">
					<p class="text-gray-700 mb-4">Interested in this position?</p>
					<Button variant="solid" @click="$router.push(`/jobs/${route.params.id}/apply`)">
						Apply Now
					</Button>
				</div>
			</template>
		</main>
	</div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { createResource, Button, Badge, LoadingIndicator, FeatherIcon } from 'frappe-ui'

const route = useRoute()

const jobResource = createResource({
	url: 'hirelens.hirelens.api.get_job_opening',
	params: { name: route.params.id },
	auto: true,
})

const job = computed(() => jobResource.data)

function formatDate(dateStr) {
	if (!dateStr) return ''
	return new Date(dateStr).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' })
}
</script>
