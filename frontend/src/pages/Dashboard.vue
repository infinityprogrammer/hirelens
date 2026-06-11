<template>
	<div class="min-h-screen bg-gray-50">
		<!-- Header -->
		<header class="bg-white border-b border-gray-200">
			<div class="max-w-5xl mx-auto px-4 py-5 flex items-center justify-between">
				<div class="flex items-center gap-3">
					<button class="text-gray-500 hover:text-gray-800 transition-colors" @click="$router.push('/')">
						<FeatherIcon name="arrow-left" class="w-5 h-5" />
					</button>
					<div>
						<h1 class="text-xl font-bold text-gray-900">Employer Dashboard</h1>
						<p class="text-xs text-gray-500 mt-0.5">Manage jobs and review applicants</p>
					</div>
				</div>
				<a
					href="/app/job-opening/new-job-opening-1"
					target="_blank"
					class="inline-flex items-center gap-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium px-4 py-2 rounded-lg transition-colors"
				>
					<FeatherIcon name="plus" class="w-4 h-4" />
					New Job Opening
				</a>
			</div>
		</header>

		<main class="max-w-5xl mx-auto px-4 py-8">
			<div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
				<!-- Job list sidebar -->
				<div class="lg:col-span-1">
					<div class="bg-white rounded-xl border border-gray-200 overflow-hidden">
						<div class="px-4 py-3 border-b border-gray-100">
							<h2 class="font-semibold text-gray-800 text-sm">Job Openings</h2>
						</div>

						<div v-if="summaryResource.loading" class="flex justify-center py-10">
							<LoadingIndicator class="w-6 h-6 text-blue-500" />
						</div>

						<div v-else-if="!jobs.length" class="px-4 py-8 text-center">
							<p class="text-gray-400 text-sm">No job openings yet.</p>
							<a href="/app/job-opening/new-job-opening-1" target="_blank" class="text-blue-500 hover:underline text-sm mt-1 inline-block">
								Create one in Desk →
							</a>
						</div>

						<div v-else class="divide-y divide-gray-100">
							<button
								v-for="job in jobs"
								:key="job.name"
								class="w-full text-left px-4 py-3 hover:bg-gray-50 transition-colors"
								:class="{ 'bg-blue-50 border-l-2 border-blue-500': selectedJobName === job.name }"
								@click="selectJob(job)"
							>
								<div class="flex items-start justify-between gap-2">
									<div class="min-w-0">
										<p class="font-medium text-gray-900 text-sm truncate">{{ job.job_title }}</p>
										<p class="text-xs text-gray-500 mt-0.5">{{ job.company }}</p>
									</div>
									<span class="shrink-0 bg-blue-100 text-blue-700 text-xs font-semibold px-2 py-0.5 rounded-full">
										{{ job.applicant_count }}
									</span>
								</div>
								<div class="flex items-center gap-2 mt-1">
									<span
										class="text-xs px-2 py-0.5 rounded-full"
										:class="job.status === 'Open' ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-500'"
									>
										{{ job.status }}
									</span>
								</div>
							</button>
						</div>
					</div>
				</div>

				<!-- Applicants panel -->
				<div class="lg:col-span-2">
					<div class="bg-white rounded-xl border border-gray-200 overflow-hidden">
						<div class="px-6 py-4 border-b border-gray-100 flex items-center justify-between">
							<h2 class="font-semibold text-gray-800">
								{{ selectedJob ? selectedJob.job_title : 'Select a job to view applicants' }}
							</h2>
							<span v-if="selectedJob" class="text-sm text-gray-500">
								{{ applicants.length }} applicant{{ applicants.length !== 1 ? 's' : '' }}
							</span>
						</div>

						<div v-if="!selectedJob" class="flex flex-col items-center justify-center py-20 text-gray-400">
							<FeatherIcon name="users" class="w-10 h-10 mb-3" />
							<p class="text-sm">Click a job opening on the left to see applicants</p>
						</div>

						<div v-else-if="applicantsResource.loading" class="flex justify-center py-16">
							<LoadingIndicator class="w-6 h-6 text-blue-500" />
						</div>

						<div v-else-if="!applicants.length" class="flex flex-col items-center justify-center py-20 text-gray-400">
							<FeatherIcon name="inbox" class="w-10 h-10 mb-3" />
							<p class="text-sm">No applications yet for this position</p>
						</div>

						<div v-else class="px-6">
							<!-- Filter bar -->
							<div class="flex gap-2 py-3 flex-wrap">
								<button
									v-for="s in ['All', ...statuses]"
									:key="s"
									class="text-xs px-3 py-1 rounded-full border transition-colors"
									:class="statusFilter === s ? 'bg-blue-600 text-white border-blue-600' : 'border-gray-200 text-gray-600 hover:border-blue-300'"
									@click="statusFilter = s"
								>
									{{ s }}
								</button>
							</div>

							<ApplicantRow
								v-for="applicant in filteredApplicants"
								:key="applicant.name"
								:applicant="applicant"
								@status-change="updateStatus"
							/>
						</div>
					</div>
				</div>
			</div>
		</main>
	</div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { createResource, LoadingIndicator, FeatherIcon } from 'frappe-ui'
import { call } from 'frappe-ui'
import ApplicantRow from '@/components/ApplicantRow.vue'

const statuses = ['Applied', 'Under Review', 'Shortlisted', 'Rejected', 'Hired']
const selectedJobName = ref(null)
const selectedJob = ref(null)
const statusFilter = ref('All')

const summaryResource = createResource({
	url: 'hirelens.hirelens.api.get_dashboard_summary',
	auto: true,
})

const jobs = computed(() => summaryResource.data || [])

const applicantsResource = createResource({
	url: 'hirelens.hirelens.api.get_applications',
})

const applicants = computed(() => applicantsResource.data || [])

const filteredApplicants = computed(() => {
	if (statusFilter.value === 'All') return applicants.value
	return applicants.value.filter((a) => a.status === statusFilter.value)
})

function selectJob(job) {
	selectedJob.value = job
	selectedJobName.value = job.name
	statusFilter.value = 'All'
	applicantsResource.fetch({ job_opening: job.name })
}

async function updateStatus(applicantName, status) {
	try {
		await call('hirelens.hirelens.api.update_application_status', {
			name: applicantName,
			status,
		})
		const applicant = applicants.value.find((a) => a.name === applicantName)
		if (applicant) applicant.status = status

		const job = jobs.value.find((j) => j.name === selectedJobName.value)
		if (job) summaryResource.fetch()
	} catch (e) {
		console.error('Failed to update status', e)
	}
}
</script>
