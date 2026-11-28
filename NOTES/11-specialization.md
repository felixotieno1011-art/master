## Security Analyst Role Mapping

### The Job
A Security Analyst (SOC Analyst) sits on the Blue Team. They monitor alerts, investigate incidents, and respond to attacks. They are different from Penetration Testers (Red Team), who break in legally to find bugs.

### How My Projects Map to the Job

**Requirement: Monitor security alerts using SIEM.**
- My Evidence: Built the Cloud-Native SIEM (logs over WebSockets, real-time detection, React dashboard).
- Interview Pitch: "I understand how a SIEM works because I built one from scratch."

**Requirement: Investigate suspicious activity and document incidents.**
- My Evidence: Incident Response (12.24). Investigated a brute-force attack, contained it, wrote an Incident Report.
- Interview Pitch: "I follow the 6-stage IR lifecycle. I contain blast radius, preserve evidence, and write post-mortems."

**Requirement: Assist in threat hunting.**
- My Evidence: Threat Hunting (12.25). Found a hidden admin login by comparing against a baseline.
- Interview Pitch: "I know alerts only catch known-bad patterns. I hunt for TTPs that bypass the rules."

**Requirement: Collaborate with DevOps to secure cloud.**
- My Evidence: Secure Architecture (12.36). Threat-modeled an app, moved DB to private subnet, used least privilege.
- Interview Pitch: "I don't just tell DevOps to 'fix it.' I understand VPCs, IAM roles, and Docker security."

### Lesson
- Don't say "I am a student." Say "I built a SIEM."
- Map your projects directly to the job description.
- Show the interviewer you know *how* the tools work, not just *that* they exist.
## 11.3 Cybersecurity Analyst — Phase B DONE ✅

Mapped my security projects directly to a Junior Security Analyst job description.
Learned the difference between Blue Team (Analyst) and Red Team (Pentester).

### Core concepts
- **Security Analyst (Blue Team):** Monitors, detects, and responds to attacks. Uses SIEM.
- **Penetration Tester (Red Team):** Breaks in legally to find vulnerabilities.
- **SOC (Security Operations Center):** The room where analysts watch the dashboards.
- **Job Mapping:** Taking your projects and matching them to the exact requirements in a job description.
- **The "I built it" advantage:** Saying "I built a SIEM" is stronger than "I used a SIEM."

### The drill (what I actually did)
- Mapped Cloud-Native SIEM to "Monitor security alerts."
- Mapped 12.24 to "Investigate and document incidents."
- Mapped 12.25 to "Assist in threat hunting."
- Mapped 12.36 to "Collaborate with DevOps."

### Things I saw
- Analysts don't usually find bugs; they detect attackers.
- My projects cover the entire SOC workflow.
- I need to stop saying "I'm learning" and start saying "I built."

### My own words (locked in)
- I understand SIEM because I built one.
- Blue Team detects. Red Team attacks.
- Map projects to the job description.
- The best interview answer is "I built it."

### Connection to other topics
- 12.19–12.25 (Blue Team, SIEM, IR, Threat Hunting) — the skills.
- 9.7 (Resume) — where this mapping goes.
- 9.8 (Interview Prep) — how to say it.
- 11.2 (Cloud) — the next specialization.
## 11.2 Cloud Engineer — Phase B DONE ✅

Mapped my cloud training (miniaws, secure architecture) to a Junior Cloud Engineer job description.
Learned the difference between Cloud Engineering (foundation) and DevOps (flow).

### Core concepts
- **Cloud Engineer:** Builds and secures the infrastructure (VPCs, IAM, subnets, databases).
- **DevOps Engineer:** Builds the deployment pipeline (CI/CD, containers, automation).
- **VPC (Virtual Private Cloud):** Your own isolated network in the cloud.
- **Subnet:** A smaller network inside a VPC (public or private).
- **IAM (Identity and Access Management):** Who can do what in the cloud.
- **Least Privilege:** Give only the permissions needed to do the job.
- **Blast Radius:** How much damage one compromised server can cause.
- **IaC (Infrastructure as Code):** Managing infrastructure with code (Terraform, Ansible).

### The drill (what I actually did)
- Mapped `miniaws` (VPC and subnet creation) to "Design and deploy infrastructure."
- Mapped 12.36 (Secure Architecture) to "Ensure cloud security."
- Mapped GitHub Actions and Ansible to "Use Infrastructure as Code."
- Wrote interview pitches for each requirement.

### Things I saw
- Cloud is not about clicking buttons in AWS. It is about architecture.
- The "I built a mini cloud" pitch is incredibly strong.
- Security and Cloud overlap heavily.

### My own words (locked in)
- I understand cloud because I built one and mastered the architecture.
- Cloud builds the foundation. DevOps builds the flow.
- Least privilege is the most important IAM rule.
- Map your projects to the job requirements.

### Connection to other topics
- 2.10 (Cloud Networking) — VPCs and subnets.
- 7.10 (Cloud Platforms) — AWS/GCP/Azure.
- 12.34 (Cloud Security) — securing the cloud.
- 12.36 (Secure Architecture) — blast radius.
- 10.8 (Deploy Everything) — the practical deployment.
## Cloud Engineer Role Mapping

### The Difference (Cloud vs DevOps)
- **Cloud Engineer:** Focuses on the foundation (VPCs, subnets, IAM, security, architecture).
- **DevOps Engineer:** Focuses on the flow (CI/CD, deployment, automation, containers).

### How My Projects Map to the Job

**Requirement: Design and deploy infrastructure (VPCs, subnets).**
- **My Evidence:** Built `miniaws`. Provisioned a VPC (10.1.0.0/16) and a subnet (10.1.1.0/24) using a custom CLI.
- **Interview Pitch:** "I understand cloud networking because I built a VPC and subnet from scratch. I know how CIDR blocks and routing work."

**Requirement: Implement IAM policies.**
- **My Evidence:** Analyzed authentication in POS Lab and designed least-privilege architecture in 12.36.
- **Interview Pitch:** "I know IAM is the most important security layer in the cloud. I always follow least privilege."

**Requirement: Ensure cloud security.**
- **My Evidence:** Threat-modeled an app (12.36) and isolated the database in a private subnet.
- **Interview Pitch:** "I don't just deploy things. I think about blast radius and network isolation."

**Requirement: Use Infrastructure as Code (IaC).**
- **My Evidence:** GitHub Actions (CI/CD) and Ansible playbooks (Honeypot Factory).
- **Interview Pitch:** "I use code to manage infrastructure, not the console. Everything is version-controlled."

**Requirement: Monitor cloud costs.**
- **My Evidence:** Understood pay-as-you-go resource limits in MiniAWS.
- **Interview Pitch:** "Cloud costs money. I check pricing before spinning up instances."

### Lesson
- Don't say "I took a course." Say "I built a mini cloud."
- Cloud Engineers build the foundation. DevOps Engineers build the flow.
- Map your projects to the job description.

## Final Project — The Master README

### The Goal
Turn the `master` repo from a messy learning folder into a professional portfolio directory.

### The Problem
The original README was an internal map (TOC, rules, focus). A recruiter looking at it would think I was on Part 1. It didn't show the 5 major projects.

### The Solution
Rewrote the root `README.md` to act as a "Front Door":
1. Added a "Featured Projects" section with links to FelChat, Zero-Trust Gateway, SIEM, Honeypot, and Recon Platform.
2. Added a "Tech Stack" section (Backend, Security, Cloud, Frontend).
3. Added "Let's Connect" with LinkedIn and Email.
4. Kept the internal links (TOC, NOTES, PRACTICALS) at the bottom for the raw learning journey.

### Lesson
- A repo is not just a storage box. It is a presentation.
- The root README is the most important file. It is the picture of all things.
- Show the highlight reel first; let them dig into the code second.
## 11.7 Final Project — Phase B DONE ✅

Upgraded the root `master` README to act as a professional portfolio directory.
Turned a messy learning repo into a recruiter-friendly showcase.

### Core concepts
- **The Master README:** The "Front Door" to the repository.
- **Highlight Reel:** Showing the 5 best projects first, instead of the 182 folders.
- **The Map:** A clear index of TOC, NOTES, PRACTICALS, and JOURNAL.
- **Repository as a Portfolio:** A GitHub repo isn't just storage; it's a presentation.

### The drill (what I actually did)
- Replaced the internal-only README with a professional one.
- Added "Featured Projects" with links and descriptions.
- Added "Tech Stack" and "Let's Connect".
- Kept the internal links at the bottom for the learning journey.

### Things I saw
- The old README said "Part 1 — Foundations", which would confuse a recruiter.
- The new README says "I build secure systems" and links to 5 projects.
- A recruiter can now see the picture of all things in 10 seconds.

### My own words (locked in)
- The README is the picture of all things.
- Show the highlight reel first.
- A repo is a presentation, not just a storage box.

### Connection to other topics
- 9.5 (Portfolio) — the live site version.
- 9.6 (GitHub Profile) — the profile README.
- 10.8 (Deploy Everything) — the live apps.
- 11.1 (DevOps), 11.2 (Cloud), 11.3 (Security) — the tracks showcased.

## 11.5 Fullstack Engineer — Phase B DONE ✅

Mapped the Blog with Auth (10.2/10.3) to a Junior Fullstack Engineer job description.
Learned why fullstack engineers are valuable and where the security boundaries are.

### Core concepts
- **Fullstack Engineer:** Builds both the frontend (UI) and the backend (API/DB).
- **The Trade-off:** Cheaper than hiring two people, but risks being a "jack of all trades, master of none."
- **The Frontend:** Hostile territory. Can be modified by anyone using browser dev tools.
- **The Backend:** The gatekeeper. Must validate inputs and verify JWTs.
- **Fullstack Flow:** Browser → (fetch) → API → (verify) → Database → (response) → Browser.
- **Security Boundary:** The line between untrusted frontend and trusted backend.

### The drill (what I actually did)
- Mapped the Blog UI to "Build user interfaces."
- Mapped the Node.js API to "Develop RESTful APIs."
- Mapped bcrypt + JWT to "Implement authentication."
- Mapped Prisma Postgres queries to "Work with PostgreSQL."

### Things I saw
- The frontend is easy to attack. The backend must protect it.
- A fullstack dev must know the whole flow, not just one side.
- The blog project proves I can build the entire stack.

### My own words (locked in)
- The frontend is hostile; the backend is the gatekeeper.
- Never trust the client. Validate everything on the server.
- A fullstack dev saves money but risks spreading too thin.
- Map projects to the job requirements.

### Connection to other topics
- 10.2 (Blog with Auth) — the project.
- 10.3 (REST API CRUD) — the API.
- 5.6 (Auth) — JWT.
- 8.1 (Web Security) — why the frontend is untrusted.
- 12.15 (Web Hacking) — how attackers target the frontend.

## Fullstack Engineer Role Mapping

### The Role
A Fullstack Engineer connects the User Interface (Frontend) to the Database (Backend). They are cheaper than hiring two specialists, but the danger is spreading themselves too thin.

### How My Blog Project Maps to the Job

**Requirement: Build user interfaces (HTML/CSS/JS).**
- My Evidence: Built the Frontend for the Blog (Login Modal, Journal section, Admin editor using vanilla JS).
- Interview Pitch: "I write the JavaScript that fetches data from the API and renders it dynamically without page reloads."

**Requirement: Develop RESTful APIs.**
- My Evidence: Built the Backend (`/api/login`, `/api/posts`) with Node.js Serverless Functions. Handled GET, POST, PUT, DELETE.
- Interview Pitch: "I understand REST verbs and the correct status codes (200, 201, 401, 404)."

**Requirement: Implement authentication and secure data flow.**
- My Evidence: Hashed admin password with bcrypt. Generated a JWT on login. Protected POST/PUT/DELETE endpoints with `Authorization: Bearer <token>`.
- Interview Pitch: "The frontend never sees the password; it only receives the JWT. The backend verifies that token before writing to the database."

**Requirement: Work with PostgreSQL.**
- My Evidence: Used Prisma Postgres. Created a `posts` table and queried it using parameterized SQL (`$1`, `$2`).
- Interview Pitch: "I use parameterized queries to prevent SQL injection and know how to connect Node.js to Postgres."

### Lesson
- The frontend is hostile territory. Never trust it.
- The backend is the gatekeeper. Validate everything there.
- A fullstack engineer is valuable because they understand the whole flow, not just one side.
## DevOps Engineer Role Mapping

### The Role
A DevOps Engineer builds the bridge between writing code and running it in production. They automate the testing, building, and deployment so that bad code never reaches the user.

### The 3 Invisible Steps (CI/CD)
1. **Continuous Integration (CI):** Downloads code, runs tests. If tests fail, the pipeline stops.
2. **Continuous Delivery (CD):** Builds the artifact (Docker image).
3. **Deployment:** Pushes the artifact to a live environment.

### How My Honeypot Factory Maps to the Job

**Requirement: Build and maintain CI/CD pipelines.**
- My Evidence: GitHub Actions workflow in the Honeypot Factory. Builds the Docker image, runs Ansible, deploys to the server.
- Interview Pitch: "I understand CI/CD because I built one. I know how to write GitHub Actions workflows, pass secrets securely, and fail a pipeline if a test fails."

**Requirement: Write Infrastructure as Code (IaC).**
- My Evidence: Ansible playbooks in the Honeypot Factory.
- Interview Pitch: "I use code to manage servers. I don't SSH into a machine and type commands manually. I write Ansible playbooks so infrastructure is version-controlled and repeatable."

**Requirement: Manage Docker containers.**
- My Evidence: Built a custom Cowrie Docker image and pushed it to GHCR.
- Interview Pitch: "I know how to build a Dockerfile, push it to a registry, and run it in any environment. I understand the difference between an image and a container."

**Requirement: Automate deployments.**
- My Evidence: The entire Honeypot Factory is automated. From `git push` to a running honeypot, with zero manual steps.
- Interview Pitch: "I automate everything. If I have to do a task twice, I write a script for it."

### Lesson
- Manual deployment is dangerous. CI/CD is the automated bouncer.
- DevOps is not just writing YAML. It is building a safe path to production.
- If tests fail, deployment stops. The user never sees the bug.
## 11.1 DevOps Engineer — Phase B DONE ✅

Mapped the Honeypot Factory to a Junior DevOps Engineer job description.
Learned the 3 invisible steps of CI/CD and why automation prevents production failures.

### Core concepts
- **DevOps Engineer:** Builds the pipeline that takes code from a developer's laptop to production.
- **CI (Continuous Integration):** Automatically downloading code and running tests.
- **CD (Continuous Delivery):** Automatically building the artifact (e.g., Docker image).
- **Deployment:** Pushing the artifact to production.
- **IaC (Infrastructure as Code):** Managing servers with code (Ansible, Terraform).
- **Docker:** Packaging code and dependencies into a portable container.
- **Automation:** If you do a task twice, write a script for it.

### The drill (what I actually did)
- Mapped the Honeypot Factory's GitHub Actions to "CI/CD pipelines."
- Mapped the Ansible playbooks to "Infrastructure as Code."
- Mapped the Cowrie Docker image to "Docker containers."
- Mapped the automated `git push` deployment to "Automate deployments."

### Things I saw
- Manual deployment is risky. One forgotten test can break production.
- CI/CD is the automated bouncer that stops bad code.
- DevOps is about building a safe, repeatable path to production.

### My own words (locked in)
- If it fails at production, it's a disaster. CI/CD stops that.
- DevOps automates the boring, dangerous parts.
- Infrastructure as Code means servers are not pets; they are cattle.
- If you do it twice, script it.

### Connection to other topics
- 7.6 (Docker) — the container.
- 7.8 (CI/CD) — the pipeline.
- 7.14 (IaC) — Ansible.
- 11.2 (Cloud) — the foundation.
- 11.5 (Fullstack) — the code that gets deployed.

## SRE Role — Error Budgets

### The Problem
Aiming for 100% uptime is a bad business decision. It is astronomically expensive, and it prevents the team from deploying new features because any change risks downtime.

### The SRE Solution
Set a target (SLO) like 99.9% uptime. This gives the team an **Error Budget** (43 minutes of downtime per month).

### The Rules (Error Budget Policy)
1. **Budget Healthy:** < 20 minutes downtime. Deploy new features fast.
2. **Budget Low:** > 40 minutes downtime. Freeze deployments. Focus on stability.
3. **Budget Exceeded:** > 43 minutes. Stop everything. Post-mortem (Incident Response).

### The Math
- 99.9% uptime = 43.8 minutes of downtime per month.
- 99.99% uptime = 4.3 minutes of downtime per month (very expensive).

### Lesson
- 100% uptime is not the goal. Reliability is.
- The Error Budget balances speed (new features) with stability (fixing bugs).
- If the budget is gone, deployments stop.
## 11.4 Site Reliability Engineer (SRE) — Phase B DONE ✅

Learned why 100% uptime is a trap and how SREs use Error Budgets to balance speed and stability.

### Core concepts
- **SRE (Site Reliability Engineer):** The bridge between development and operations. They keep systems running reliably.
- **SLI (Service Level Indicator):** The actual measurement (e.g., "99.92% uptime this month").
- **SLO (Service Level Objective):** The internal target (e.g., "We aim for 99.9% uptime").
- **SLA (Service Level Agreement):** The legal contract with the customer (e.g., "If we drop below 99.9%, you get a refund").
- **Error Budget:** The acceptable amount of downtime before the team has to stop deploying new features.
- **Error Budget Policy:** The rules for what happens when the budget is healthy vs. exhausted.
- **The 3 Nines (99.9%):** ~43 minutes of downtime per month.
- **The 4 Nines (99.99%):** ~4 minutes of downtime per month (expensive).

### The drill (what I actually did)
- Calculated that 99.9% uptime = 43 minutes of downtime per month.
- Wrote an Error Budget Policy for the Blog with Auth project.
- Decided that if 42 minutes are used, deployments freeze until stability improves.

### Things I saw
- 100% uptime is a trap. It stops the business from growing.
- The Error Budget forces the business to choose between "new features" and "fixing bugs."
- If the budget is empty, you stop deploying.

### My own words (locked in)
- 100% is too expensive.
- Error budgets balance speed and stability.
- If the budget is gone, postpone deployment.
- SREs measure reliability with SLIs, SLOs, and SLAs.

### Connection to other topics
- 7.12 (Monitoring) — how to measure uptime.
- 12.24 (Incident Response) — what to do when the budget is blown.
- 11.1 (DevOps) — the pipeline.
- 11.2 (Cloud) — the infrastructure.

## Network Engineer Role Mapping

### The Difference
- **Network Engineer:** Physical devices (routers, switches, cables, BGP routing). On-prem or data center.
- **Cloud Engineer:** Virtual networks (VPCs, route tables, security groups). Built with software.

### How My Projects Map to the Job

**Requirement: Manage IP addressing, subnets, and routing.**
- My Evidence: Built a VPC and Subnet in MiniAWS (10.1.0.0/16 and 10.1.1.0/24). Understand CIDR notation and route tables.
- Interview Pitch: "I understand subnets because I built them. I know how to provision a VPC from the CLI."

**Requirement: Configure firewalls.**
- My Evidence: 12.23 (Firewall Rules). Know how to block ports, allow specific IPs, and write stateless/stateful rules.
- Interview Pitch: "I know how to write firewall rules to prevent unauthorized access."

**Requirement: Monitor network performance.**
- My Evidence: Built the Cloud-Native SIEM and Network Health Monitor. Can read logs and detect anomalies.
- Interview Pitch: "I built a SIEM that ingests logs and detects brute-force attacks."

**Requirement: Automate network tasks (Python/Ansible).**
- My Evidence: Python for network data (2.15) and Ansible in the Honeypot Factory (7.15).
- Interview Pitch: "I automate network tasks. I write scripts to build multiple VPCs, not click buttons in the console."

### Lesson
- Network engineers manage physical devices. Cloud engineers manage virtual networks.
- CLI automation is faster and safer than clicking in the console.
- Infrastructure as Code means repeatable, scalable networks.

## 11.6 Network Engineer — Phase B DONE ✅

Mapped my networking labs (VPCs, firewalls, SIEM) to a Junior Network Engineer job description.
Learned the difference between physical network engineering and cloud networking.

### Core concepts
- **Network Engineer:** Manages physical devices (routers, switches, firewalls) and protocols (BGP, OSPF).
- **Cloud Engineer:** Manages virtual networks (VPCs, subnets, security groups) via APIs and code.
- **CIDR Notation:** How IP ranges are defined (e.g., /16 vs /24).
- **Subnetting:** Dividing a network into smaller segments.
- **Firewall Rules:** Allowing or blocking traffic based on IP/port.
- **Network Automation:** Using Python and Ansible to configure networks instead of doing it manually.

### The drill (what I actually did)
- Mapped MiniAWS VPC creation to "Manage IP addressing and routing."
- Mapped 12.23 (Firewall Rules) to "Configure firewalls."
- Mapped the Cloud-Native SIEM to "Monitor network performance."
- Mapped Python/Ansible to "Automate network tasks."

### Things I saw
- Network engineers work with hardware. Cloud engineers work with software.
- CLI automation is faster and prevents human error.
- Building 10 VPCs by hand is slow; scripting it takes seconds.

### My own words (locked in)
- Network engineers deal with devices; cloud engineers deal with online computers.
- CLI is fast and can build multiple VPCs instantly.
- Automation prevents mistakes.
- Firewalls are just rules; you have to know which traffic to allow and block.

### Connection to other topics
- Part 2 (Networking) — the OSI model and protocols.
- 2.15 (Network Automation) — Python and Ansible.
- 11.2 (Cloud Engineer) — the virtual side.
- 12.23 (Firewall Rules) — the security side.
- 12.21 (IDS/IPS) — network monitoring.

## Network Automation Drill — Bulk Router Updates

### The Problem
Manually updating the password on 500 routers would take days, cause typos, and risk locking engineers out of critical infrastructure.

### The Solution
A Python script that loops through a list of routers and applies the configuration automatically.

### The Script (`automate_network.py`)
- Defines a list of routers (hostname + IP).
- Defines a `for` loop that calls `update_password(router)` for each one.
- Simulates the SSH connection with `time.sleep(1)`.
- Calculates total execution time.

### The Output
- All 4 routers updated in 4.0 seconds.
- If we had 500 routers, it would be 500 seconds (~8 minutes).

### Lesson
- Manual network changes are slow and dangerous.
- Automation ensures every device is updated exactly the same way.
- A `for` loop is the most powerful tool in network automation.
- In production, you would use Netmiko or Ansible instead of `time.sleep()`.

## 11.8 Network Automation Specialist — Phase B DONE ✅

Built a Python script to automate bulk router configuration changes.
Proved why automation is safer and faster than manual network engineering.

### Core concepts
- **Network Automation:** Using code to configure, manage, and monitor network devices.
- **The `for` loop:** The core tool that applies the same change to multiple devices.
- **Netmiko:** A Python library for SSHing into routers (Cisco, Juniper).
- **NAPALM:** A multi-vendor library for network automation.
- **Ansible:** A configuration management tool that can automate networks without writing Python.
- **Idempotency:** Running the script twice should produce the same result (it shouldn't break anything).

### The drill (what I actually did)
- Wrote `automate_network.py` with a list of 4 routers.
- Used a `for` loop to call `update_password()` on each one.
- Simulated the SSH connection with `time.sleep(1)`.
- Saw all 4 routers updated in 4.0 seconds.

### Things I saw
- A script can update 500 routers without getting tired.
- A manual process would take days and risk human error.
- A `for` loop ensures no router is skipped.

### My own words (locked in)
- Manual takes days and you might make a mistake. Automation takes minutes and is exact.
- A `for` loop selects all required devices.
- Netmiko and Ansible are the real-world tools.
- Automation is the future of networking.

### Connection to other topics
- 2.15 (Network Automation) — the theory.
- 7.15 (Ansible) — the tool.
- 11.6 (Network Engineer) — the role.
- 11.1 (DevOps) — the automation mindset.
- 11.2 (Cloud) — the virtual network automation (MiniAWS).
