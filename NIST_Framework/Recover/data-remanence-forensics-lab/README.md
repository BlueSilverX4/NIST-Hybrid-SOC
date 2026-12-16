Forensic Data Remanence & Block-Level Sanitization Lab

A defensive storage-forensics laboratory investigating data remanence after file deletion, examining unallocated disk space, and evaluating block-level media sanitization techniques.

---

Project Overview

This project explores a fundamental storage-security problem: deleting a file does not necessarily remove its underlying data from storage media.

The lab evaluates the limitations of user-space deletion by creating test files, deleting them, and examining the underlying storage for recoverable file signatures and residual plaintext. After identifying residual data in unallocated disk space, a block-level overwrite procedure was performed against a dedicated test device.

The project demonstrates a practical workflow for:

1. Creating controlled test data on a dedicated storage device.
2. Examining storage media for residual file content after deletion.
3. Investigating why file-level deletion may leave recoverable data.
4. Performing a controlled block-level overwrite.
5. Auditing the test device for the specific signatures used during the experiment.

The goal is to understand the difference between file deletion, data remanence, and media sanitization—not to claim that one overwrite method guarantees secure erasure on every storage technology.

Final Lab Audit

The following table summarizes the observed results reported by this lab. These results apply to the tested device, test data, and validation method; they should not be interpreted as universal guarantees of secure erasure.

Phase| Operation| Observed forensic result| Lab assessment
Baseline| Test-file creation| Test signatures visible in plaintext| Data present
Phase I| User-space deletion using "shred" / deletion workflow| Test signatures remained recoverable in examined unallocated space| Residual data detected
Phase II| Block-level overwrite of the test partition| No matching test signatures detected by the post-wipe audit| No matching signatures observed

Validation boundary: A negative signature search means the audit did not find the searched-for patterns. It does not independently prove that every physical storage location was sanitized or that no recovery technique could retrieve residual information.

Core Skills Demonstrated

- Storage Forensics: Examining raw storage data and searching unallocated space for residual file content and recognizable signatures.
- Linux Storage Administration: Investigating device-busy conditions, mount states, and changing device-node assignments.
- Data Sanitization Concepts: Comparing file-level deletion with block-level overwrite techniques and documenting their limitations.
- Bash Automation: Developing administrative utilities for controlled sanitization workflows and post-operation auditing.
- Forensic Validation: Comparing pre-operation and post-operation results using defined test signatures.

Repository Structure

data-remanence-forensics-lab/
├── docs/
│   └── lab-report.md
├── scripts/
│   ├── secure_wipe.sh
│   └── backup_audit.sh
├── assets/
│   └── terminal-captures/
└── README.md

Documentation

- "docs/lab-report.md" — Detailed technical report covering the experiment, methodology, observed results, troubleshooting, and root-cause analysis.

Automation Scripts

- "scripts/secure_wipe.sh" — Administrative utility for the lab's controlled device-sanitization workflow. Documents device selection, mount-state handling, and block-level overwrite operations.
- "scripts/backup_audit.sh" — Post-operation auditing utility that searches for configured test strings and signatures to assess whether the examined data remains detectable.

Evidence

- "assets/terminal-captures/" — Terminal captures documenting the test procedure, overwrite progress, device state, and post-operation audit results.

Quick Start

Clone the repository and enter the project directory:

git clone https://github.com/YOUR_USERNAME/data-remanence-forensics-lab.git
cd data-remanence-forensics-lab

Review the scripts before granting execution permissions:

less scripts/secure_wipe.sh
less scripts/backup_audit.sh

If you intend to inspect or run the utilities, make them executable:

chmod +x scripts/*.sh

Important: Do not execute the sanitization utility until you have reviewed its implementation and independently identified the intended test device.

Safety & Operational Controls

Block-device overwrite operations are destructive. An incorrect device selection can permanently destroy an operating system, personal files, or other data.

- Use a dedicated, disposable test device or virtual disk.
- Confirm the target device by its model, capacity, serial number, and current device mapping before every destructive operation.
- Do not assume a device will retain the same "/dev/sdX" name after reconnecting or rebooting.
- Unmount the intended test filesystem before performing operations that require exclusive access.
- Never use a production disk or a device containing data you need to retain.
- Preserve relevant forensic evidence before performing remediation.
- Treat SSDs, USB flash drives, and other wear-leveled media differently from conventional magnetic hard drives. A software overwrite may not reach remapped or over-provisioned physical blocks.
- Do not interpret a successful script exit or an empty string-search result as proof of complete sanitization.

For formal media-disposal requirements, consult NIST SP 800-88, Guidelines for Media Sanitization, and select a sanitization method appropriate to the media type and information sensitivity.

NIST Cybersecurity Framework 2.0 Alignment

This project primarily supports the Protect (PR) function.

Function| Relationship to this project
Protect (PR)| Examines data-at-rest protection and sanitization practices for storage media.
Identify (ID)| Supports understanding the storage asset and identifying the test device and its contents.
Recover (RC)| Provides supporting knowledge for secure media handling during broader recovery and replacement processes; it is not the project's primary function.

Learning Outcomes

This lab demonstrates why file deletion and media sanitization are not interchangeable. It also reinforces the importance of identifying the storage technology, selecting an appropriate sanitization method, preserving forensic evidence, and validating results within the limits of the chosen audit technique.

Key takeaway: A file disappearing from a directory does not mean its data has disappeared from the underlying storage medium.
