<template>
	<div class="min-h-screen bg-gray-50">
		<!-- Header -->
		<header class="bg-white border-b border-gray-200">
			<div class="max-w-2xl mx-auto px-4 py-4 flex items-center gap-3">
				<button class="text-gray-500 hover:text-gray-800 transition-colors" @click="$router.push(`/jobs/${route.params.id}`)">
					<FeatherIcon name="arrow-left" class="w-5 h-5" />
				</button>
				<span class="text-gray-400">/</span>
				<span class="text-gray-600 text-sm">Apply</span>
			</div>
		</header>

		<main class="max-w-2xl mx-auto px-4 py-10">
			<!-- Success state -->
			<div v-if="submitted" class="bg-white rounded-xl border border-gray-200 p-12 text-center">
				<div class="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-6">
					<FeatherIcon name="check" class="w-8 h-8 text-green-600" />
				</div>
				<h2 class="text-2xl font-bold text-gray-900 mb-2">Application Submitted!</h2>
				<p class="text-gray-500 mb-8">We've received your application and will be in touch soon.</p>
				<Button @click="$router.push('/')">Browse More Jobs</Button>
			</div>

			<template v-else>
				<div class="bg-white rounded-xl border border-gray-200 p-8 mb-6">
					<h1 class="text-xl font-bold text-gray-900 mb-1">Apply for this Position</h1>
					<p v-if="jobName" class="text-gray-500 text-sm">Job ID: {{ route.params.id }}</p>
				</div>

				<form class="bg-white rounded-xl border border-gray-200 p-8 space-y-6" @submit.prevent="submitApplication">
					<!-- Personal Info -->
					<div>
						<h2 class="font-semibold text-gray-800 mb-4">Personal Information</h2>
						<div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
							<div>
								<label class="block text-sm font-medium text-gray-700 mb-1">Full Name <span class="text-red-500">*</span></label>
								<input
									v-model="form.applicant_name"
									type="text"
									placeholder="John Doe"
									required
									class="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-300"
								/>
							</div>
							<div>
								<label class="block text-sm font-medium text-gray-700 mb-1">Email <span class="text-red-500">*</span></label>
								<input
									v-model="form.email_id"
									type="email"
									placeholder="john@example.com"
									required
									class="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-300"
								/>
							</div>
							<div>
								<label class="block text-sm font-medium text-gray-700 mb-1">Phone Number</label>
								<input
									v-model="form.phone_number"
									type="tel"
									placeholder="+1 555 000 0000"
									class="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-300"
								/>
							</div>
							<div>
								<label class="block text-sm font-medium text-gray-700 mb-1">Years of Experience</label>
								<input
									v-model.number="form.years_of_experience"
									type="number"
									min="0"
									step="0.5"
									placeholder="3"
									class="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-300"
								/>
							</div>
						</div>
						<div class="mt-4">
							<label class="block text-sm font-medium text-gray-700 mb-1">LinkedIn Profile</label>
							<input
								v-model="form.linkedin_profile"
								type="url"
								placeholder="https://linkedin.com/in/yourname"
								class="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-300"
							/>
						</div>
					</div>

					<!-- Resume -->
					<div>
						<h2 class="font-semibold text-gray-800 mb-4">Resume / CV</h2>
						<FileUploader
							:file-types="['application/pdf', '.doc', '.docx']"
							:upload-args="{ doctype: 'Job Applicant', fieldname: 'resume', is_private: 0 }"
							@success="onResumeUploaded"
						>
							<template #default="{ uploading, progress, openFileSelector }">
								<div
									class="border-2 border-dashed border-gray-200 rounded-lg p-8 text-center cursor-pointer hover:border-blue-300 transition-colors"
									@click="openFileSelector"
								>
									<FeatherIcon name="upload-cloud" class="w-8 h-8 text-gray-400 mx-auto mb-2" />
									<p v-if="!uploading && !form.resume" class="text-gray-500 text-sm">
										Click to upload PDF, DOC, or DOCX
									</p>
									<p v-else-if="uploading" class="text-blue-500 text-sm">Uploading... {{ progress }}%</p>
									<p v-else class="text-green-600 text-sm flex items-center justify-center gap-1">
										<FeatherIcon name="check-circle" class="w-4 h-4" />
										Resume uploaded successfully
									</p>
								</div>
							</template>
						</FileUploader>
					</div>

					<!-- Cover Letter -->
					<div>
						<h2 class="font-semibold text-gray-800 mb-4">Cover Letter</h2>
						<textarea
							v-model="form.cover_letter"
							rows="6"
							placeholder="Tell us why you're a great fit for this role..."
							class="w-full border border-gray-200 rounded-lg px-3 py-2 text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-300 resize-none"
						/>
					</div>

					<!-- Error -->
					<div v-if="error" class="bg-red-50 border border-red-200 rounded-lg px-4 py-3 text-red-700 text-sm">
						{{ error }}
					</div>

					<!-- Submit -->
					<div class="flex justify-end pt-2">
						<Button type="submit" variant="solid" :loading="submitting">
							Submit Application
						</Button>
					</div>
				</form>
			</template>
		</main>
	</div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'
import { call, Button, FileUploader, FeatherIcon } from 'frappe-ui'

const route = useRoute()
const jobName = computed(() => route.params.id)

const form = ref({
	applicant_name: '',
	email_id: '',
	phone_number: '',
	years_of_experience: null,
	linkedin_profile: '',
	cover_letter: '',
	resume: '',
})

const submitting = ref(false)
const submitted = ref(false)
const error = ref('')

function onResumeUploaded(file) {
	form.value.resume = file.file_url
}

async function submitApplication() {
	error.value = ''
	submitting.value = true

	try {
		await call('hirelens.hirelens.api.submit_application', {
			job_opening: jobName.value,
			applicant_name: form.value.applicant_name,
			email_id: form.value.email_id,
			phone_number: form.value.phone_number || null,
			years_of_experience: form.value.years_of_experience || null,
			linkedin_profile: form.value.linkedin_profile || null,
			cover_letter: form.value.cover_letter || null,
			resume: form.value.resume || null,
		})
		submitted.value = true
	} catch (e) {
		error.value = e.messages?.join(' ') || e.message || 'Something went wrong. Please try again.'
	} finally {
		submitting.value = false
	}
}
</script>
