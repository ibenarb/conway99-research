# Full single-star replay · public version 1.0.1

**19 December 2026.** The new replay covers every interval in the supplied 016 catalogue. The calculation tests a necessary condition on neighbourhoods. It does not settle whether the construction of the catalogue or every pruning rule is mathematically sound.

## Reconciliation

| Quantity | Observed |
| --- | ---: |
| H–Z table families checked against their digests | 86 |
| Keys reconstructed from prefix lists and table sizes | 52,047 |
| Positive intervals | 299 |
| Negative intervals | 51,748 |
| Missing or duplicate keys | 0 |
| Occurrences with all individual star tests passed | 480 |
| Recorded stars at 41 vertices | 26,288 |
| Extensions at the selected pairs | 1,059,791 |
| Rank at most 36 | 0 |
| Rank 37 | 21,095 |
| Rank 38 | 1,038,696 |

The five form ledgers, the 480 endpoint records, the guarded driver and the C++ search source agree byte for byte between the internal review package sent to Claude for 0.2 and the reconciled package 0.3. We checked the files again against the replay. Both endpoint programs passed on 480 records. All counts refer to occurrences under the indicated enumeration. The scientific question for review is whether every possible core must enter that enumeration.

## Machine-readable results

Run `python3 -B check_replay.py` from the extracted package. It generates the expected addresses from the 86 table sizes and the five prefix lists, including empty intervals. It checks the form ledgers and every result, comparing the counters for tables, orbits, graphs, admissible graphs, single-star survivors and exclusions at order 24. It compares all output masks with multiplicity at each address. It checks the recorded stage codes, log hashes and rank totals. This is a data check. The separate `schluss` command regenerates the stars and endpoint decisions.

* `replay016/results.jsonl` contains the exact bytes of each individual result, in ascending order of its original filename, with one LF separator appended per record. The original filenames are the five decimal components of `task` joined by underscores, followed by `.json`. Its SHA-256 is `5fd81360050a2cdf81167b2e285fdb82fc0a0ad49ffc3fc89735d6e0b18d5bdb`.
* The 299 positive files concatenated in that order **without** the LF separators have SHA-256 `2411c803de126ecac8d0953e4e1aeaa522a09f1192d55c74259d150a779d1de5`.
* `replay016/settings.json` binds source, driver, flags, compiler and configuration. `summary.json` gives the totals. The fields `anhaenge`, `bis36`, `rang37` and `rang38` refer to extensions, rank at most 36, rank 37 and rank 38. The summary references the input review ZIP 0.3. That digest does not identify this public ZIP.
* `Katalog` denotes the check before resumption, `Voll` the full run including the checked old results, `Abgleich` the complete file check without the partial option and `Endtest` the two endpoint checks. Each log has a corresponding JSON record with exit code 0. The output of `audit_bridge.py` alone attests only to data agreement.
* `first.txt` lists the 12,016 records from the interrupted run. `first.log` ends before a completion message. `pe.json` records the two executable digests and their byte comparison. The Windows executables, private system paths and storage records are omitted.

## Execution history

The run started on 18 December under Windows 10 with GCC 13.1.0, ten workers and assertions enabled. A system restart interrupted the run. Of the 12,016 saved results, 250 were positive and 11,766 negative. They passed a preliminary comparison. We verified all 12,016 byte for byte against the separate checkpoint after completing the other 40,031 intervals.

The Python 3.12.16 build changed between sessions, as did the Node.js binary at version 24.24.0. No new tables were generated after the restart. The 86 binary table hashes and the associated lists were checked again. The original starter required identical tools, so a separate resumption wrapper recorded both builds and checked the recompiled executable before use. Driver, C++ source, flags and compiler were unchanged. The two search executables agreed except for the PE timestamp and checksum fields, at zero-based offsets 136–139 and 216–219. This comparison concerns the new replay binaries. It says nothing about the older historical executable discussed in proof §8.

On 19 December the search ended at 10:41:35 CET, the full file check at 10:45:13 and the two endpoint tests at 10:46:07. A subsequent storage step initially failed because the destination was unavailable. The completed archive and its Git bundle were subsequently copied, restored and compared byte for byte. The original local **replay archive**, including private packaging material, has SHA-256 `2ccef9f57dedef925e8e2436c3a2d55b20f4434563753fb9075d5f2801ab0d13`. The public package has its own manifest. No historical cloud archive is required for verification.

## Fresh search

Read §2 of the verification guide for the environment. From a clean extraction run `python3 -B verify.py alle_sterne --jobs 4`. This regenerates the tables and invokes the full guarded driver. It may take many hours. The driver reuses existing records if the output directory exists. A fresh extraction contains no results in `chatty_review/Neulauf/alle_sterne`. The distributed replay data are kept separately in `replay016`.

For a second comparison of the newly generated files, pass the directory containing their `settings.json` to `python3 -B audit_bridge.py --results DIR`. Omit `--partial`. This verifies the entire key set independently of the order in which the jobs ran. Then run `python3 -B verify.py schluss --jobs 4`. Checking a repeated implementation can expose many errors while leaving a shared error undetected.
