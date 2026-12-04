# DFIT - Sample Forensic Evidence

## Overview

This directory contains simulated digital evidence
for testing the Digital Forensics Investigation
Toolkit (DFIT).

All sample evidence is intended for academic,
educational and demonstration purposes.

## Available Evidence Files

| File | Purpose |
|---|---|
| security_logs.txt | Security log and timeline analysis |
| sample_document.txt | Original evidence for hashing |
| modified_document.txt | Modified evidence for integrity testing |
| sample_image.jpg | EXIF metadata and GPS analysis |
| sample_report.pdf | File signature and metadata analysis |

## How to Test DFIT

### Test 1: Evidence Acquisition

Select security_logs.txt and perform evidence
acquisition using DFIT.

Expected result: Evidence copy created with
matching original and acquired hash values.

### Test 2: Hash Analysis

Select sample_document.txt.

Expected result: MD5, SHA-1 and SHA-256
hash values are generated.

### Test 3: Integrity Verification

Original file: sample_document.txt

Comparison file: modified_document.txt

Expected result: Hash mismatch indicating
that the file contents are different.

### Test 4: File Signature Analysis

Select sample_report.pdf.

Expected result: PDF file format detected.

### Test 5: File Metadata

Select sample_report.pdf.

Expected result: File size, extension and
available filesystem timestamps.

### Test 6: Image Metadata

Select sample_image.jpg.

Expected metadata:

- Manufacturer: DFIT Simulation
- Camera Model: Sample Camera
- Artist: DFIT Academic Project
- Date: 2026:12:04 10:30:00

### Test 7: GPS Analysis

Select sample_image.jpg.

Expected coordinates:

- Latitude: 23.2500 N
- Longitude: 77.4167 E

These coordinates are artificially assigned
for demonstration purposes.

### Test 8: Log Analysis

Select security_logs.txt.

Examine successful activities, failed login
attempts, warnings and errors.

### Test 9: Timeline Analysis

Use the sample security log and acquired
evidence files to reconstruct events.

## Sample Generation Scripts

- create_sample_image.py
- create_sample_pdf.py

These scripts allow users to regenerate the
sample JPEG and PDF evidence files.

## Disclaimer

All documents, transactions, image metadata
and investigation scenarios are simulated.

No real criminal investigation records or
confidential evidence should be uploaded.

---

DFIT - Digital Forensics Investigation Toolkit