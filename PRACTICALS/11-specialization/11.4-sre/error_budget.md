# SRE Policy — Blog with Auth

## Target
- **SLO:** 99.9% uptime (Three Nines).
- **Error Budget:** 43 minutes of downtime per month.

## The Rules
1. If we have used **less than 20 minutes** of downtime this month: The budget is healthy. We can deploy new features and take calculated risks.
2. If we have used **more than 40 minutes** of downtime this month: The budget is almost gone. Freeze all new feature deployments. Focus entirely on stability and bug fixing.
3. If we exceed **43 minutes**: We stop everything and do a post-mortem (Incident Response) to find out what went wrong.

## Why this matters
- 100% uptime is too expensive.
- The Error Budget forces the business to balance "moving fast" with "staying reliable."
