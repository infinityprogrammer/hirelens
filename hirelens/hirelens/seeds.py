import frappe


def seed_jobs():
	jobs = [
		{
			"job_title": "Senior Frontend Engineer",
			"company": "TechNova Inc.",
			"location": "Remote",
			"job_type": "Full-time",
			"department": "Engineering",
			"status": "Open",
			"closes_on": "2026-08-01",
			"description": "<p>We are looking for a Senior Frontend Engineer to join our product team and build the next generation of our SaaS platform used by thousands of companies worldwide.</p><p>You will collaborate closely with product, design, and backend engineers to deliver high-quality, performant user interfaces.</p>",
			"requirements": "<ul><li>5+ years of React or Vue.js experience</li><li>Strong TypeScript skills</li><li>Experience building and maintaining design systems</li><li>Collaborative mindset and excellent communication</li></ul>",
		},
		{
			"job_title": "Product Manager",
			"company": "GrowthPilot",
			"location": "New York, NY",
			"job_type": "Full-time",
			"department": "Product",
			"status": "Open",
			"closes_on": "2026-07-15",
			"description": "<p>GrowthPilot is hiring a Product Manager to drive our core analytics product. You will work closely with engineering, design, and sales to define and ship features that matter.</p>",
			"requirements": "<ul><li>3+ years as a PM in B2B SaaS</li><li>Data-driven decision making</li><li>Excellent communication skills</li><li>Experience working with agile teams</li></ul>",
		},
		{
			"job_title": "Backend Engineer (Python)",
			"company": "DataStream",
			"location": "San Francisco, CA",
			"job_type": "Full-time",
			"department": "Engineering",
			"status": "Open",
			"closes_on": "2026-08-20",
			"description": "<p>DataStream processes billions of events daily. We need a skilled Backend Engineer to help us scale our Python-based data pipelines and APIs.</p>",
			"requirements": "<ul><li>4+ years of Python backend experience</li><li>Familiarity with Kafka or similar streaming platforms</li><li>PostgreSQL or similar RDBMS experience</li></ul>",
		},
		{
			"job_title": "UX Designer",
			"company": "Craftly",
			"location": "London, UK",
			"job_type": "Full-time",
			"department": "Design",
			"status": "Open",
			"closes_on": "2026-07-31",
			"description": "<p>Craftly is a creative tools platform. We are looking for a UX Designer to lead design for our mobile app and shape the visual direction of the product.</p>",
			"requirements": "<ul><li>Portfolio demonstrating mobile and web product design</li><li>Proficiency in Figma</li><li>Understanding of accessibility standards</li></ul>",
		},
		{
			"job_title": "DevOps Engineer",
			"company": "TechNova Inc.",
			"location": "Remote",
			"job_type": "Contract",
			"department": "Infrastructure",
			"status": "Open",
			"closes_on": "2026-09-01",
			"description": "<p>We are looking for a DevOps Engineer to improve our CI/CD pipelines, cloud infrastructure on AWS, and observability tooling.</p>",
			"requirements": "<ul><li>Strong Kubernetes and Helm experience</li><li>AWS or GCP background</li><li>Experience with Terraform or Pulumi</li></ul>",
		},
		{
			"job_title": "Marketing Intern",
			"company": "GrowthPilot",
			"location": "New York, NY",
			"job_type": "Internship",
			"department": "Marketing",
			"status": "Open",
			"closes_on": "2026-07-10",
			"description": "<p>Join GrowthPilot as a Marketing Intern and get hands-on experience in content creation, social media strategy, and demand generation campaigns.</p>",
			"requirements": "<ul><li>Currently enrolled in a Marketing or Communications degree</li><li>Strong writing skills</li></ul>",
		},
	]

	count = 0
	for j in jobs:
		if frappe.db.exists("Job Opening", {"job_title": j["job_title"], "company": j["company"]}):
			continue
		doc = frappe.get_doc({"doctype": "Job Opening", **j})
		doc.insert(ignore_permissions=True)
		count += 1

	frappe.db.commit()
	return f"Inserted {count} Job Openings"
