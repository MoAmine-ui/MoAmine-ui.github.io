# Project status • December 2026

## Delivered and verified

- Task 1 / 10. Four-component ink marker, traceable flow and inspection criteria. The private report contains the diagram.
- Task 2 / 60. Python state machine, local HMI, JavaScript Pages demo and telemetry configuration. Nine unittest cases passed. Seed 7 completed 40 good units in 52 running seconds from 200 parts, 20 part rejects and two marker rejects. The HTTP writer test mocks a 204 response.
- Task 3 / 20. Public Pages home returned 200. Chrome automation exercised Reset, Start, fault lockout, clear, restart and Stop. Anchors, images and page width passed at 390, 768 and 1360 px on local Python, static file and public Pages. Remote branches were recloned. Four Pygame builds passed headless PNG loading, steering, collision, restart input, scoring and speed checks. Visual captures used a scripted game position. No manual playthrough claimed.
- Task 4 / 10. Private report covers operational limits and improvements. These point values are rubric weights, not awarded scores.
- The Compose file uses JSON-compatible YAML. Its structure passed fastjsonschema against https://raw.githubusercontent.com/compose-spec/compose-spec/main/schema/compose-spec.json. Configuration parsing and dashboard field coverage passed. The live run used native Windows binaries, separate from Compose.

## Open checks and personal actions

1. Docker Desktop was unavailable. The native Windows data path passed. Container startup itself was not tested.
2. Confirm the supplied game credit with the instructor. The ZIP credits Mohamed Amine Ben Ameur. A separate three-version archive was unavailable. The new branches are genuine versions from the supplied source.
3. Obtain the exact Golden Pen exercise. The schedule mentions it but a detailed brief was unavailable. The two-branch conflict is practice. Pancake homework is separate.
4. The official Project_Template.docx was recovered from the SRH course repository for the private report. The prior ChatGPT-hosted demo could not be verified. The line was built from the brief. Include earlier prompts and corrections if recovered.
5. Review and understand the AI-assisted work, check course submission rules and attach the private PDF to the email yourself. No email was sent. No personal submission files belong in this public repository.

## Evidence

See README for commands, evidence/tests.txt, evidence/game-tests.txt, evidence/history.txt and PNGs. The live browser test used Chrome after Edge failed to launch in the sandbox. GitHub initially denied writes. Installing the connector enabled publishing without replacing existing history.

## Portfolio revision

The portfolio now has a project homepage, four playable browser builds, a dedicated factory page, a Git comparison, weekly homework and documentation. The browser builds adapt the Python game to Canvas. The Python versions are included separately and preserve the original credit. Local Chrome automation tested all nine pages at three widths and exercised the four games, including forced collisions, restart, pause and controls. The new conveyor animation reads snapshot changes. The revised report covers the marker line. Live Grafana was verified on Windows. The original Golden Pen instructions remain unconfirmed.

## Live monitoring acceptance, 18 December 2026

InfluxDB 2.7.11 returned all eleven telemetry fields and Grafana 11.0.0 returned six populated panels. The first state-distribution query failed when it attempted to count timestamps. Mapping each sample to numeric one and summing per state resolved the error. The supervisor also now creates the Grafana data directory before startup. The recorded fault lasted eight samples with output frozen at eight. Final output was 40 good markers, 42 assemblies, 52 running and 63 planned seconds. See evidence/marker-run.csv, evidence/grafana-results.json and evidence/grafana.png. The website includes a tenth page for playback of this recording.
