# Benchmark 2 run record

The frozen program was run once on each of the 39 test texts, in file-name order, one at a time.

Start (UTC): 2026-12-26T19:37:46.428853+00:00
End (UTC): 2026-12-26T19:47:24.868455+00:00
Total run time: 554 seconds.

The command, from the top folder of this repository, for each file:

    python -I -X utf8 src/any2_run.py data/benchmark2/texts/<file>

Each run's printed output is in `results/bench2_logs/<file>.log`. The program's own result files are `results/any2_benchmark2_<name>.json`. The handed-in answers are in `results/bench2_verdicts.json`. Hashes (SHA-256, a file fingerprint) of the program files and the texts are in `results/bench2_run_manifest.json`.

## Program file fingerprints

The same before and after the run: yes. The 39 text files were also unchanged: yes.

- any2_calibrate.py: 1940cbda0ee123df1085944c15c53c0a5816511f9803b7cd76e7e5cff770289a
- any2_checks.py: 3ff9fcb66a40432cc72f8b54d4bf92f06d494e81b2c839b5685bcd1a4b05409e
- any2_controls.py: a09117765451ad2100d9b1ce96c9e8635b75ea9f6433391509f658c7ee489566
- any2_lang.py: 76f31ccd08c9ff3e1b6b50751af42123ee112631f4d65ce0a9472c3101b77f24
- any2_run.py: a85a0d8dfba4c11b60dbf4ed2cc62aa9778cd553491031af961b17bb6785f9f7
- any2_score_old.py: 4e2fef77be3e3dd277e6cc5677a7d6741ee9acccd2c5b3df2cfc0735338d080d
- any2_shelf.py: 3daed17c027e602be541f0c623fa6a0eb3bcedf2aa6be743bae671d9c0a16da6

## Results

The verdict column is the program's own words. The scoring page uses slightly different spelling (hyphens instead of spaces); the answers file keeps both.

| File | Verdict | Confidence | Seconds |
|---|---|---|---|
| u01.txt | cannot-tell | low | 8.4 |
| u02.txt | cannot-tell | low | 5.9 |
| u07.txt | numbers | medium | 0.3 |
| u08.txt | cannot-tell | low | 16.7 |
| u09.txt | cannot-tell | low | 6.1 |
| u13.txt | language-under-cipher-not-solved-but-identified | medium | 4.6 |
| u14.txt | cannot-tell | low | 28.4 |
| u15.txt | cannot-tell | low | 40.7 |
| u21.txt | cannot-tell | low | 16.5 |
| u27.txt | cannot-tell | low | 40.5 |
| u28.txt | cannot-tell | low | 6.8 |
| u31.txt | random | high | 0.7 |
| u35.txt | meaningless-procedure | medium | 5.4 |
| u37.txt | meaningless-procedure | low | 24.2 |
| u41.txt | cannot-tell | low | 4.6 |
| u43.txt | language-under-cipher-not-solved-but-identified | low | 38.2 |
| u44.txt | cannot-tell | low | 23.5 |
| u47.txt | meaningless-procedure | medium | 5.7 |
| u49.txt | mixed | high | 7.2 |
| u51.txt | cannot-tell | low | 38.5 |
| u52.txt | language-under-cipher-not-solved-but-identified | medium | 2.0 |
| u54.txt | solved-readable | medium | 28.1 |
| u57.txt | meaningless-procedure | medium | 6.4 |
| u61.txt | meaningless-procedure | medium | 20.0 |
| u63.txt | cannot-tell | low | 5.0 |
| u64.txt | language-under-cipher-not-solved-but-identified | medium | 6.4 |
| u68.txt | cannot-tell | low | 12.7 |
| u69.txt | meaningless-procedure | low | 5.5 |
| u70.txt | language-under-cipher-not-solved-but-identified | low | 18.8 |
| u73.txt | cannot-tell | low | 9.5 |
| u77.txt | cannot-tell | low | 28.5 |
| u78.txt | cannot-tell | low | 5.8 |
| u83.txt | cannot-tell | low | 30.3 |
| u85.txt | language-under-cipher-not-solved-but-identified | medium | 6.7 |
| u89.txt | cannot-tell | low | 18.2 |
| u91.txt | cannot-tell | low | 5.2 |
| u93.txt | meaningless-procedure | medium | 6.3 |
| u94.txt | list | medium | 8.0 |
| u96.txt | language-under-cipher-not-solved-but-identified | medium | 7.8 |

## Crashes and timeouts

None. All 39 runs finished with a verdict.

## Rules kept

- I did not open, list or search `data/benchmark2_key/`, `data/benchmark_key/` or `src/bench2_make.py`.
- I changed no file under `src/`, no pass mark and no word list. No re-runs, no changed seeds.
- I did not judge the texts or look at their content, beyond the lines the program printed.
- One Python process at a time. Nothing downloaded. No git. My run script was kept outside the project.
- One small slip, not a rule break: I read the program's printed output and result files to find which field holds the reading.
