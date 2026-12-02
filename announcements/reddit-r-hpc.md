# Reddit: r/HPC

**Before posting:** read r/HPC's sidebar rules on self-promotion and flair. Post as yourself, say plainly that you're the author, and stay in the comments to answer questions. If the rules ask for it, lead with the free sample rather than the store.

**Flair:** whatever the sub uses for resources or announcements
**Title:** I wrote two HPC references (cluster SOPs, fault isolation trees, acquisition and hiring guides). Free 7-page sample inside, feedback welcome

---

Disclosure up front: I'm the author, and these are paid books. I'm posting because I'd like this sub's corrections more than anyone's.

Background: 15+ years running HPC in federal, defense and research environments, most recently multi-node H200 GPU clusters and field-deployable systems.

**What they are**

- **Getting to Know HPC** (116 pp): hardware, roles and responsibilities. A guided tour from rack to 8-GPU server, a RACI matrix, acquisition and acceptance testing for PMs, every engineering topic in build order (including a 1,000-node reference build), NIST SP 800-223/800-234 and where STIGs collide with HPC, and a hiring kit.
- **The HPC Solutions Playbook** (101 pp): a 12-step quick start, a production baseline (Warewulf, Slurm, InfiniBand, tiered storage, STIG at build time), five workload SOPs (CFD, AI/ML, real-time GNSS, genomics, physics) and decision trees for nine failure families (pending jobs, nodes that won't boot, GPU Xid errors and so on).

**What was tested and what wasn't**

- The Playbook's 1,064-node slurm.conf was loaded by a live Slurm controller (26.05 series) and ran a test MPI job
- All 9 batch scripts passed Slurm's test submission; 27 script blocks passed ShellCheck
- Anything hardware-dependent that I couldn't run is labeled "re-verify" rather than presented as tested

**Links**

- Free 7-page sample (exec summary + a fault isolation tree), no sign-up: https://hpc-ops-kit.vercel.app/files/HPC_Reference_Series_Sample.pdf
- Site: https://hpc-ops-kit.vercel.app/ ($14.99 per PDF, $24.99 for both plus a 13-lab Slurm/Kubernetes practice cluster)
- Paperback, hardcover and Kindle are in Amazon's review; I'll add links in the comments when they're live

If you spot something wrong, tell me here. Fixes go into numbered errata and buyers get the corrected revision free.
