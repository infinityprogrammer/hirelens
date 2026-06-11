<template>
	<div
		class="bg-white rounded-xl border border-gray-200 p-6 hover:shadow-md hover:border-blue-300 transition-all cursor-pointer"
		@click="$emit('click')"
	>
		<div class="flex items-start justify-between gap-4">
			<div class="flex-1 min-w-0">
				<h3 class="font-semibold text-gray-900 text-lg truncate">{{ job.job_title }}</h3>
				<p class="text-gray-600 mt-1">{{ job.company }}</p>
			</div>
			<Badge v-if="job.job_type" :label="job.job_type" theme="blue" class="shrink-0" />
		</div>

		<div class="flex items-center gap-4 mt-4 text-sm text-gray-500">
			<span v-if="job.location" class="flex items-center gap-1">
				<FeatherIcon name="map-pin" class="w-4 h-4" />
				{{ job.location }}
			</span>
			<span v-if="job.department" class="flex items-center gap-1">
				<FeatherIcon name="briefcase" class="w-4 h-4" />
				{{ job.department }}
			</span>
			<span v-if="job.closes_on" class="flex items-center gap-1">
				<FeatherIcon name="clock" class="w-4 h-4" />
				Closes {{ formatDate(job.closes_on) }}
			</span>
		</div>
	</div>
</template>

<script setup>
import { Badge, FeatherIcon } from 'frappe-ui'

defineProps({
	job: {
		type: Object,
		required: true,
	},
})

defineEmits(['click'])

function formatDate(dateStr) {
	if (!dateStr) return ''
	return new Date(dateStr).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
}
</script>
