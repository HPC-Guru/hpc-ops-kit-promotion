# The HPC Reference Series is out

**Two field references for the people who buy, build, secure and staff HPC systems. Available now as PDFs at [hpc-ops-kit.vercel.app](https://hpc-ops-kit.vercel.app/), with paperback, hardcover and Kindle editions coming to Amazon.**

[![Getting to Know HPC and The HPC Solutions Playbook](assets/og.jpg)](https://hpc-ops-kit.vercel.app/)

| | Where to get it |
|---|---|
| **PDF, both books + HPC Lab** | [$24.99 at hpc-ops-kit.vercel.app](https://hpc-ops-kit.vercel.app/#order) |
| **PDF, one book** | [$14.99 each at hpc-ops-kit.vercel.app](https://hpc-ops-kit.vercel.app/#order) |
| **Free 7-page sample** | [Download the PDF](https://hpc-ops-kit.vercel.app/files/HPC_Reference_Series_Sample.pdf) (no sign-up) |
| **Amazon: paperback, hardcover, Kindle** | In Amazon's review now. Links will be posted here as soon as each edition goes live. |

---

## Who it's for

| If you are | You'll use |
|---|---|
| **Corporate manager or program lead** | Sizing, total cost, on-prem versus cloud, an enforceable RFP, a phase-gated build program, an acceptance test plan, and a RACI matrix with one accountable owner per activity |
| **Senior engineer** | Every engineering topic in build order, a step-by-step 1,000-node reference build, day-2 operations and tuning, and fault isolation trees for nine families of failure |
| **HPC Linux engineer** | A production baseline (Warewulf, Slurm, InfiniBand, tiered storage), stateless versioned images, Terraform and Ansible, and job scripts checked with Slurm and ShellCheck |
| **ML engineer** | An AI/ML training and inference SOP (PyTorch, NCCL, containers), GPU nodes from H200 to rack-scale systems, Kubernetes GPU scheduling, and a GPU Xid fault tree |
| **Cybersecurity** | NIST SP 800-223 and 800-234, DISA STIGs and where they collide with HPC, and security built into the image at build time |
| **DoD and government** | Classified and air-gapped design, STIG-hardened builds, and acquisition from RFP to acceptance testing. Written from public sources only: no classified or export-controlled material |

## The two books

<table>
<tr>
<td width="50%" valign="top">

<a href="https://hpc-ops-kit.vercel.app/#books"><img src="assets/cover-gk.webp" alt="Getting to Know HPC cover" width="260"></a>

### Vol 01 · Getting to Know HPC
*Hardware, Roles & Responsibilities* · 116 pages

One shared picture of the supercomputer for executives, engineers, security teams and recruiters.

- A guided tour of the hardware, from the rack to an 8-GPU server, the cable plant and the fabric
- Fourteen roles and a RACI matrix with one accountable owner per activity
- Acquisition for executives: sizing, total cost, an enforceable RFP, phase gates and an acceptance test plan
- Every engineering topic in build order, including a step-by-step 1,000-node reference build
- NIST SP 800-223 and 800-234, DISA STIGs, and classified and air-gapped design
- For hiring: job-description templates, a résumé keyword decoder, a phone screen, 20 scenario questions and a scorecard

</td>
<td width="50%" valign="top">

<a href="https://hpc-ops-kit.vercel.app/#books"><img src="assets/cover-pb.webp" alt="The HPC Solutions Playbook cover" width="260"></a>

### Vol 02 · The HPC Solutions Playbook
*Validated Reference Configurations & SOPs* · 101 pages

Build it, run it, fix it.

- A 12-step quick start and a production platform baseline: Warewulf, Slurm, InfiniBand, tiered storage, STIG at build time
- Five workload SOPs with sizing tiers, procedure, verify checkpoints, tuning and fault isolation: CFD, AI/ML, real-time GNSS, genomics, physics
- A fault isolation guide with decision trees for nine families of failure
- Cheat sheets, a benchmarking and reproducibility protocol, and a validation statement

</td>
</tr>
</table>

## What was actually tested

The books mark every key claim as verified, practitioner judgment or re-verify. What was run:

- **1,064 nodes** defined in the Playbook's cluster configuration, loaded by a live Slurm controller (26.05 series), with a test MPI job run
- **9 of 9** batch job scripts accepted by Slurm's own test submission
- **27** shell and job-script blocks checked with ShellCheck
- **138** bibliography entries, each cited where it is used

Hardware-dependent procedures still need to be validated on your own systems. The appendix says exactly what was tested and what was not.

## HPC Lab, included with the bundle

13 hands-on labs on a small but real cluster that runs on your laptop with Docker or in GitHub Codespaces: a Slurm controller with accounting, four compute nodes (two with simulated 8x H200 GPUs) and a Kubernetes node. Each lab sets up a real fault, and an automatic checker grades your fix from the live cluster. Bundle buyers get an invite to the private lab repository.

## Formats and prices

| Edition | Price | Where |
|---|---|---|
| PDF bundle (both books + HPC Lab) | $24.99 | [hpc-ops-kit.vercel.app](https://hpc-ops-kit.vercel.app/#order) |
| PDF, single book | $14.99 | [hpc-ops-kit.vercel.app](https://hpc-ops-kit.vercel.app/#order) |
| Paperback, each book | $34.99 | Amazon (in review, link coming) |
| Hardcover, each book | $49.99 | Amazon (in review, link coming) |
| Kindle, each book | $12.99 | Amazon (in review, link coming) |

PDFs are US Letter with bookmarks, a table of contents and an index. Secure checkout by Stripe, instant download, and corrected revisions of the 2026–27 Edition at no charge.

## About the author

Zackary D.T. McCombs is a Principal Systems Engineer with more than 15 years in federal, defense and research HPC, including multi-node NVIDIA H200 GPU clusters, compact field-deployable systems and STIG-hardened enclaves. [Profile on LinkedIn](https://www.linkedin.com/in/zackary-m-11127481).

---

## What's in this repo

This repo holds the launch materials for the series.

| Folder | Contents |
|---|---|
| [`announcements/`](announcements/) | Launch posts: GitHub release, GitHub Discussions, LinkedIn, X, Reddit r/HPC, email, and the Amazon follow-up |
| [`ads/`](ads/) | Short ad copy: headlines, one-liners and banner text in several lengths |
| [`assets/`](assets/) | Covers and the 1200x630 social card |
| [`LINKS.md`](LINKS.md) | Every link used in the materials, with the Amazon placeholders to fill |
| [`tools/fill_links.py`](tools/fill_links.py) | Fills the Amazon placeholders across all files once the listings are live |

---

© 2026 McCombs Enterprise LLC. Independent publication, not affiliated with or endorsed by any vendor, standards body or government agency. Product and company names are trademarks of their owners. Written from public sources only.
