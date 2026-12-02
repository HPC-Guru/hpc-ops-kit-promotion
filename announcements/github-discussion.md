# GitHub Discussions post

**Where:** the Announcements category of a repo with Discussions turned on (it is off on this repo)
**Title:** Now available: the HPC Reference Series, two field references for building, running, securing and staffing HPC

---

Today I'm releasing the HPC Reference Series, two books from 15+ years of running HPC in federal, defense and research environments.

**Getting to Know HPC** (116 pp) puts everyone at the table on one picture: the hardware in plain language, a RACI matrix with one accountable owner per activity, acquisition and acceptance testing for managers, every engineering topic in build order (ending in a 1,000-node reference build), NIST SP 800-223/800-234 and STIGs for security teams, and a hiring kit.

**The HPC Solutions Playbook** (101 pp) is the hands-on one: a 12-step quick start, a production baseline (Warewulf, Slurm, InfiniBand, tiered storage, STIG at build time), five workload SOPs (CFD, AI/ML, real-time GNSS, genomics, physics) and fault isolation trees for the failures that stop real clusters.

What I tested: a 1,064-node Slurm config loaded on a live controller with a test MPI job, all 9 batch scripts through Slurm's test submission, and 27 script blocks through ShellCheck. Anything I couldn't run on real hardware is labeled.

The complete series includes **HPC Lab**: 13 labs on a small Slurm + Kubernetes cluster in Docker or Codespaces, each graded by a checker that reads the live cluster.

👉 **https://hpc-ops-kit.vercel.app/** · free 7-page sample, no sign-up

Corrections are welcome here. They go into numbered errata, and buyers get the corrected revision free.
