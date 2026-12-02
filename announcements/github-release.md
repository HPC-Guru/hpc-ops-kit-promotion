# GitHub release

**Tag:** `launch-2026-27`
**Title:** The HPC Reference Series, 2026–27 Edition (Rev 2.6) is out
**Attach:** `assets/og.jpg`

---

Two field references for the people who buy, build, secure and staff HPC systems are now available as PDFs at **https://hpc-ops-kit.vercel.app/**. Paperback, hardcover and Kindle editions are in Amazon's review and will be linked here when they go live.

### Who it's for

- **Corporate managers and program leads:** sizing, total cost, an enforceable RFP, phase gates and an acceptance test plan
- **Senior and HPC Linux engineers:** a production baseline (Warewulf, Slurm, InfiniBand, tiered storage), a 1,000-node reference build and fault isolation trees
- **ML engineers:** an AI/ML training and inference SOP (PyTorch, NCCL, containers), GPU nodes from H200 to rack-scale, Kubernetes GPU scheduling
- **Cybersecurity:** NIST SP 800-223 and 800-234, and DISA STIGs and where they collide with HPC
- **DoD and government:** classified and air-gapped design and STIG-hardened builds, written from public sources only

### What shipped

**Getting to Know HPC: Hardware, Roles & Responsibilities** (116 pages)
One shared picture of the supercomputer, organized by audience: foundations for everyone, acquisition for executives and program managers, every engineering topic in build order (including a 1,000-node reference build), NIST SP 800-223/800-234 and DISA STIGs for security teams, and a hiring kit for recruiters.

**The HPC Solutions Playbook: Validated Reference Configurations & SOPs** (101 pages)
A 12-step quick start, a production platform baseline, five workload SOPs (CFD, AI/ML, real-time GNSS, genomics, physics) and a fault isolation guide with decision trees for nine families of failure.

**HPC Lab** (included with the bundle)
13 hands-on labs on a small real cluster (Slurm with accounting, four compute nodes, a Kubernetes node) that runs on your laptop with Docker or in GitHub Codespaces. An automatic checker grades each fix from the live cluster.

### Tested, and labeled where it couldn't be

- A 1,064-node Slurm configuration from the Playbook was loaded by a live Slurm controller (26.05 series) and ran a test MPI job
- 9 of 9 batch job scripts passed Slurm's own test submission
- 27 shell and job-script blocks were checked with ShellCheck
- 138 cited sources; every key claim is tagged verified, practitioner judgment or re-verify

### Get it

| | |
|---|---|
| Both PDFs + HPC Lab | $24.99 · https://hpc-ops-kit.vercel.app/#order |
| One PDF | $14.99 · https://hpc-ops-kit.vercel.app/#order |
| Free 7-page sample | https://hpc-ops-kit.vercel.app/files/HPC_Reference_Series_Sample.pdf |
| Amazon (paperback $34.99, hardcover $49.99, Kindle $12.99) | In review, links coming |

Corrections ship as numbered errata, and buyers get corrected revisions of the 2026–27 Edition at no charge.
