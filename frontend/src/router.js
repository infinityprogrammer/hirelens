import { createRouter, createWebHistory } from 'vue-router'

const routes = [
	{
		path: '/',
		name: 'JobList',
		component: () => import('@/pages/JobList.vue'),
	},
	{
		path: '/jobs/:id',
		name: 'JobDetail',
		component: () => import('@/pages/JobDetail.vue'),
	},
	{
		path: '/jobs/:id/apply',
		name: 'Apply',
		component: () => import('@/pages/Apply.vue'),
	},
	{
		path: '/dashboard',
		name: 'Dashboard',
		component: () => import('@/pages/Dashboard.vue'),
		meta: { requiresAuth: true },
	},
]

const router = createRouter({
	history: createWebHistory('/frontend'),
	routes,
})

router.beforeEach((to) => {
	if (to.meta.requiresAuth && window.frappe?.session?.user === 'Guest') {
		window.location.href = `/login?redirect-to=/frontend/dashboard`
		return false
	}
})

export default router
