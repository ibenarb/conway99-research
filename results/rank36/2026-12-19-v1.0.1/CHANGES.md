# Release notes · 19 December 2026

**Use version 1.0.1. The original software ZIP in version 1.0 was withdrawn.** During a public download test Microsoft Defender reported `Trojan:Script/Wacatac.H!ml` for two copies of the same historical JavaScript file, `01_Hauptpruefer.js`. Do not download, restore or run the old archive from any source, including the Git history. The alert does not establish whether the file was malicious or incorrectly classified. This project has not resolved that question.

The withdrawn ZIP had SHA-256 `e9bed00ff84f1ef7c2aa7c9fa9f75c99bbf105f4d058f78cbae65f017ce1e58e`. Neither the file identified in the alert nor its dependent historical drivers are part of version 1.0.1.

## What changed in 1.0.1

* The new package excludes both copies of the flagged file. It omits fifteen historical files from the outer computational payload. The local-degree input archive excludes its two old JavaScript entries. Its other data and programs were retained with new manifests.
* The remaining shell calculation uses the existing independent Python derivation. It reconstructs the fourteen input rows from truncated series and the fourth-moment calculation. The 22 weights are plain integers in `coefficients.json`. These agree with the printed table and the earlier coefficient list. References in the proof to old file names document provenance.
* The arithmetic step in the Fano driver now invokes `certificate.py` from the complete package. This compares the entire coefficient row at 77 grids with the historical log and checks the lower bound and gap. It checks all 78 grid counts, including the signs and factors of the eight slack coefficients. A comparison with an old log cannot establish the validity of the inequalities used as input.
* In the new payload manifest, 528 files have individual source records. Two additional rows cover the provenance table and the local-degree manifest. Of those 528 files, 15 differ from the original inputs. See `chatty_review/PROVENANCE.tsv` and §7 of the guide.
* The mathematical claim, proofs, numerical bounds, single-star program, 52,047 replay records and both endpoint programs are unchanged. The proof text updates the software reference. The guide and run records distinguish the current Python arithmetic from historical checks.

## Scope of verification

The public release checks include a fresh extraction, manifest verification, the stored interfaces, the Python shell reconstruction, the full replay data comparison, the exact certificate, the 35- and 43-vertex witness checks, the 105 selected jobs and the reconstruction of the printed tables. These tests are separate from re-executing all long searches. No part of this release is represented as externally refereed.

Please report findings in [the public review discussion](https://github.com/ibenarb/conway99-research/issues/4). If you encounter a security alert, leave the file blocked and report the version, file name and diagnostic without attaching the suspect file or disclosing local paths.
