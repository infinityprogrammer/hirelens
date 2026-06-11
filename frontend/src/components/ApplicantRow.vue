<template>
	<div class="flex items-center gap-4 py-4 border-b border-gray-100 last:border-0">
		<div class="w-10 h-10 rounded-full bg-blue-100 flex items-center justify-center shrink-0">
			<span class="text-blue-600 font-semibold text-sm">{{ initials }}</span>
		</div>

		<div class="flex-1 min-w-0">
			<p class="font-medium text-gray-900">{{ applicant.applicant_name }}</p>
			<p class="text-sm text-gray-500 truncate">{{ applicant.email_id }}</p>
		</div>

		<div class="hidden sm:flex items-center gap-3 text-sm text-gray-500">
			<span v-if="applicant.years_of_experience">{{ applicant.years_of_experience }} yrs exp</span>
			<span>{{ formatDate(applicant.application_date) }}</span>
		</div>

		<div class="flex items-center gap-2">
			<a
				v-if="applicant.resume"
				:href="applicant.resume"
				target="_blank"
				class="text-gray-400 hover:text-blue-600 transition-colors"
				title="View Resume"
				@click.stop
			>
				<FeatherIcon name="file-text" class="w-4 h-4" />
			</a>
			<a
				v-if="applicant.linkedin_profile"
				:href="applicant.linkedin_profile"
				target="_blank"
				class="text-gray-400 hover:text-blue-600 transition-colors"
				title="LinkedIn"
				@click.stop
			>
				<FeatherIcon name="linkedin" class="w-4 h-4" />
			</a>

			<select
				:value="applicant.status"
				:class="statusClass"
				class="text-xs font-medium rounded-full px-3 py-1 border-0 cursor-pointer focus:outline-none focus:ring-2 focus:ring-blue-300"
				@change="$emit('status-change', applicant.name, $event.target.value)"
			>
				<option v-for="s in statuses" :key="s" :value="s">{{ s }}</option>
			</select>
		</div>
	</div>
</template>

<script setup>
import { computed } from 'vue'
import { FeatherIcon } from 'frappe-ui'

const props = defineProps({
	applicant: {
		type: Object,
		required: true,
	},
})

defineEmits(['status-change'])

const statuses = ['Applied', 'Under Review', 'Shortlisted', 'Rejected', 'Hired']

const initials = computed(() => {
	return (props.applicant.applicant_name || '')
		.split(' ')
		.slice(0, 2)
		.map((w) => w[0])
		.join('')
		.toUpperCase()
})

const statusClass = computed(() => {
	const map = {
		Applied: 'bg-gray-100 text-gray-700',
		'Under Review': 'bg-yellow-100 text-yellow-700',
		Shortlisted: 'bg-blue-100 text-blue-700',
		Rejected: 'bg-red-100 text-red-700',
		Hired: 'bg-green-100 text-green-700',
	}
	return map[props.applicant.status] || 'bg-gray-100 text-gray-700'
})

function formatDate(dateStr) {
	if (!dateStr) return ''
	return new Date(dateStr).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
}
</script>
