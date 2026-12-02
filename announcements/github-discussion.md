# GitHub Discussions post

**Category:** Announcements
**Title:** New: two HPC field references (cluster SOPs, fault isolation trees, a 1,000-node build) plus a hands-on Slurm lab

---

Hi all. I've just released the HPC Reference Series, two books I wrote from 15+ years of running HPC in federal, defense and research shops.

**Getting to Know HPC** (116 pp) is for everyone at the table: the hardware in plain language, a RACI matrix with one accountable owner per activity, acquisition and acceptance testing for program managers, every engineering topic in build order, NIST SP 800-223/800-234 and STIGs for security, and a hiring kit for recruiters.

**The HPC Solutions Playbook** (101 pp) is the hands-on one: a 12-step quick start, a production baseline (Warewulf, Slurm, InfiniBand, tiered storage, STIG at build time), five workload SOPs (CFD, AI/ML, real-time GNSS, genomics, physics) and fault isolation trees for the failures that actually stop clusters.

What I tested: a 1,064-node Slurm config loaded on a live controller with a test MPI job, all 9 batch scripts through Slurm's test submission, and 27 script blocks through ShellCheck. What I couldn't test on real hardware is labeled as such in the book.

The bundle also includes **HPC Lab**, 13 labs on a small Slurm + Kubernetes cluster you run in Docker or Codespaces. Each lab breaks something and a checker grades your fix.

- Site, PDFs and free 7-page sample: https://hpc-ops-kit.vercel.app/
- Amazon paperback, hardcover and Kindle: in review now, I'll post links here when they're live

I'd value corrections from anyone who runs these stacks. They go into numbered errata, and buyers get the corrected revision free.
