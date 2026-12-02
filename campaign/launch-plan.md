# Launch plan: the HPC Reference Series

**Goal:** make the launch look and land like a publishing-house release: one clear message, every channel on the same day, a press push to the HPC trade outlets, and paid reach aimed at the six buyer groups.

**Message, everywhere:** *The HPC Reference Series is now available. Two field references for the people who buy, build, secure and staff supercomputers.* → https://hpc-ops-kit.vercel.app/

**Rule:** the site is the only store link for now. Nothing here goes out until Zack approves it.

---

## 1. Before launch day (one evening)

| Step | Asset | Where |
|---|---|---|
| Set this repo's social preview image | `assets/launch/social-preview-1280x640.png` | Repo Settings → General → Social preview |
| Pin this repo on your GitHub profile and add the profile line | `ads/ad-copy.md` → Profile and bio links | github.com profile |
| Swap your LinkedIn banner and add a Featured link to the site | `assets/launch/linkedin-banner-1584x396.png` | LinkedIn profile |
| Swap your X header | `assets/launch/x-header-1500x500.png` | X profile |
| Add the site to your email signature | `ads/ad-copy.md` | Outlook / Gmail |
| Add the README badge to your other HPC repos | `ads/github-readme-badge.md` | Your repos |

## 2. Launch day

All on the same morning (US Eastern), so anyone who sees one sees the rest.

| Time | Channel | Piece |
|---|---|---|
| 8:00 | GitHub release on this repo | `announcements/github-release.md` |
| 8:15 | LinkedIn post with the square graphic | `announcements/linkedin.md` |
| 8:30 | X thread, pinned | `announcements/x-thread.md` |
| 9:00 | Personal emails to colleagues and contacts | `announcements/email.md` → Personal note |
| 9:30 | Press release to the trade outlets below, with the media kit | `press/press-release.md`, `press/media-kit.md` |
| All day | Answer every comment and reply | — |

Tuesday through Thursday mornings get the most professional attention on LinkedIn and in inboxes, so if launch day falls elsewhere, consider holding the press release to the next of those.

## 3. Launch week

| Day | Channel | Piece |
|---|---|---|
| Day 2 | r/HPC (after reading its rules) | `announcements/reddit-r-hpc.md` |
| Day 2 | GitHub Discussions, if you turn them on for a repo | `announcements/github-discussion.md` |
| Day 3 | LinkedIn: a second post that teaches one thing from the books (a fault isolation tree, or the 10 decisions) with the sample link | Write from the sample |
| Day 4 | X: the single post, with the story graphic | `announcements/x-thread.md`, `assets/launch/story-1080x1920.png` |
| Day 5 | Follow up once with any outlet that hasn't answered | Short note, same media kit |

## 4. Earned media: the trade press

Send the press release and media kit, and offer a review copy (the complete series PDF). These outlets cover HPC news and products; check each one's contact or submissions page for where releases go.

- HPCwire
- insideHPC
- The Next Platform
- Federal and defense IT outlets that cover HPC and AI infrastructure, for the DoD and government angle

Podcasts and newsletters that interview HPC practitioners are worth one short pitch each: the angle is "why HPC programs stall at the handoffs between the people who buy, build, secure and staff them".

## 5. Paid amplification (your call on every dollar)

Nothing here is bought until you choose it. Each channel below lets you set a daily or total cap and stop at any time. I haven't put cost-per-click or sales estimates here because those depend on bids and targeting on the day; each platform shows its own estimate when you set up the campaign.

| Channel | Why it fits | Targeting | Creative |
|---|---|---|---|
| **LinkedIn Sponsored Content** | The only platform that targets by job title and seniority, which matches all six buyer groups | Job titles: HPC engineer, systems engineer, Linux engineer, ML engineer, MLOps, infrastructure manager, program manager, ISSO/ISSM, cybersecurity engineer. Industries: defense and space, government administration, research, higher education | Square graphic + the LinkedIn post copy |
| **Google Search** | Catches people already looking | Exact and phrase keywords such as "slurm configuration guide", "hpc cluster build", "hpc acceptance test plan", "gpu cluster troubleshooting", "stig hpc" | Two-line ads from `ads/ad-copy.md` |
| **Reddit promoted post** | Reaches r/HPC, r/sysadmin, r/MachineLearning and r/devops readers | Community targeting on those subs | The free-sample angle; Reddit responds to it better than "buy now" |
| **Newsletter or site sponsorship** | Puts the books in front of the HPC trade audience directly | HPCwire, insideHPC and similar; ask each for its media kit and rates | Launch card + a one-liner |

**Suggested shape, if you want one:** start LinkedIn and Google Search together for two weeks at a modest daily cap, read the results in the Stripe dashboard by UTM source, then move money to whichever one sells. Add a newsletter sponsorship once you know which message converts.

## 6. Tracking

Tag every paid link so Stripe and Vercel show where sales came from:

```
https://hpc-ops-kit.vercel.app/?utm_source=linkedin&utm_medium=paid&utm_campaign=launch-2026-27
https://hpc-ops-kit.vercel.app/?utm_source=google&utm_medium=cpc&utm_campaign=launch-2026-27
https://hpc-ops-kit.vercel.app/?utm_source=reddit&utm_medium=paid&utm_campaign=launch-2026-27
https://hpc-ops-kit.vercel.app/?utm_source=newsletter&utm_medium=sponsor&utm_campaign=launch-2026-27
```

Organic posts can use the plain link.

