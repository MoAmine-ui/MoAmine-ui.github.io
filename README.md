# MoAmine-ui.github.io

[Open Mohamed Amin Ben Ameur’s engineering portfolio](https://moamine-ui.github.io/) · [Local HMI capture](evidence/hmi.png) · [Verification status](PROJECT_STATUS.md)

## Run the Python line on Windows

Install Python 3.13 with the Python launcher. Download the main ZIP and extract it, or use Git for Windows to clone the repository. Open PowerShell in the folder containing server.py. Commands below use python. If your installation uses the launcher, substitute py.

    python --version

    python -m unittest -v

    python server.py

Open http://127.0.0.1:8765/ in Chrome. The label must say Python. Use Ctrl+C in PowerShell to stop the server. No pip packages are needed for the simulation. The public website runs a separate JavaScript approximation with a different random generator. Its counters stay in that tab and never feed the database.

1. Choose target 12 and expand Batch settings. Reset & apply starts a fresh batch in standby. All connected local tabs share one machine.

2. Start, wait a few seconds and press Stop. Production halts but planned time continues. Start resumes. Simulate fault blocks production, Start and Reset. Clear fault returns to Standby. Start again explicitly.

3. Export batch trace before resetting. Each batch UUID scopes its serial numbers. Match a marker’s parts with the components array. Rejection reasons are retained there, including after the 60-event screen log rolls over.

4. Force Reservoir to 100% and reset. Other buffers fill to five. No assembly is possible. After 100 unsuccessful productive cycles the watchdog trips. Clear, restore Reservoir to 9%, reset and restart. Assembly at 100% instead exercises final rejection.

## Verified Windows lab

Use Python 3.13 and Windows curl.exe. Extract the complete project and open PowerShell there. Stop any previous server on ports 8765, 8086 and 3000. Use a fresh project folder and keep the generated .env with its matching .runtime folder.

    python run_windows.py

On first launch the script downloads official InfluxDB 2.7.11 and Grafana 11.0.0 ZIPs, checks pinned hashes and extracts them locally. Allow about 2 GB of free space. No administrator installation is required. The services listen on loopback. Use these pinned versions for the local class demo only. Never publish .env or .runtime.

1. Open http://127.0.0.1:8765/ and press Start. Wait for Writing / HTTP 204.

2. Open http://127.0.0.1:3000/d/marker-line and sign in as admin with GRAFANA_PASSWORD from .env. Set the range to the last five minutes.

3. Simulate a fault. After eight seconds clear it, wait three seconds and press Start again. Check the plateau in the finished count and drop in temperature.

4. In another terminal run python verify_live.py. Ctrl+C in the launcher stops the lab. Keep the data directory for later runs.

[Recorded batch](https://moamine-ui.github.io/monitor.html) · [Real dashboard](evidence/grafana.png) · [67 samples](evidence/marker-run.csv) · [Panel results](evidence/grafana-results.json)

The Windows test returned all eleven fields and six nonempty panels. The recorded run produced 40 good markers in 63 planned seconds. The static replay uses recorded CSV values and contains no live credentials.

## Optional Docker Compose deployment

Docker Desktop with Linux containers and Compose v2 is required for this section. Start Docker Desktop and wait for its engine. Stop the Python server before the first setup so it reloads the generated settings.

    docker version

    docker compose version

    python setup_env.py

    docker compose config --quiet

    docker compose up -d --wait

    docker compose ps

    python server.py

Run setup_env.py once. It creates private random values from .env.example and refuses to replace an existing .env. Keep .env out of Git and screenshots. The initial database and Grafana credentials persist in named volumes. Editing .env later does not rotate them. This is a local classroom configuration with a shared bootstrap token. Use separate restricted read and write tokens, TLS and authenticated gateways in a real deployment.

Start the HMI and wait for Writing / HTTP 204. Open http://127.0.0.1:3000/d/marker-line and sign in as admin with GRAFANA_PASSWORD from .env. Select the last 15 minutes. In a second PowerShell window in this folder run

    python verify_live.py

This queries the last two minutes directly for all eleven fields, fetches the provisioned dashboard and sends each panel query through Grafana. Expect six nonempty query results. Inspect the chart labels and values visually too. Trigger a fault for five seconds, clear and restart. Confirm a downtime interval, a flat packed count during the fault and a falling temperature. Save a genuine dashboard screenshot before claiming verification.

If a health check fails, use docker compose logs --tail 60 influxdb grafana locally. Check ports 8086 and 3000, volume credentials and Docker file sharing. Use docker compose down to stop while retaining volumes. Do not remove volumes unless you intend to erase history. The course image versions are pinned for local compatibility. No live Docker result has been recorded here.

## How to read the model

line.py owns the line. A tick represents one second. Four ComponentMaker instances draw independent Bernoulli outcomes from a seeded generator in fixed order. A full buffer suppresses its maker. Each FIFO feeds one complete kit. A final defect represents a process failure after kitting, including simulated loss of a part. Packaging rechecks the kit. Temperature approaches 64 °C while running or 22 °C otherwise by 8% of the difference per tick.

Planned seconds run from first Start through target completion, including stops and faults. Availability = running / planned. Performance = assembled / running at one ideal assembly per second. Quality = packed / assembled. A zero denominator displays zero. OEE is their product. Performance includes component starvation. Dashboard state distribution counts samples at a nominal 1 Hz, so missing samples bias time estimates. Counters reset per batch. The Python clock runs independently of browser polling. A bounded worker queue can drop samples during outages. Batch trace is memory-only until exported.

## Previous game and Git

The original README credits Mohamed Amine Ben Ameur. Resolve the name discrepancy before representing the game as individual work. original/ contains both untouched scripts, the README and both PNG files. game.py resolves paths relative to its own location, exits directly on window close, caps menu refresh and carries the best score across nonrecursive restarts. No asset conversion was necessary.

    python -m pip install pygame==2.6.1

    python game.py

Space starts, A/D or arrow keys steer. R restarts after three lives. The main ZIP also contains version1.py, version2.py and version3.py, exported from the Git branches. Use a full clone to inspect branch ancestry.

    git clone https://github.com/MoAmine-ui/MoAmine-ui.github.io.git

    cd MoAmine-ui.github.io

    git fetch origin

    python check_game.py

    git log --graph --all --oneline

    git diff origin/game-baseline origin/v1-double-speed -- game.py

    git switch v2-background-colour

    python game.py

    git switch main

Other branches are v1-double-speed and v3-year-2026. Each starts at game-baseline. See evidence/history.txt for both real merges. The recipe exercise used master and vegan, followed by deleting pancakes.txt and running git restore pancakes.txt. This last operation leaves no commit. Golden Pen is a practice resolution pending the exact brief. The competing edits changed one line. The final line contains both the gold finish and the ink flow test.

## Verification and references

For the optional browser checks install Node.js and Chrome, then run npm install --no-save playwright and node check_site.cjs http://127.0.0.1:8765/ and node check_site.cjs https://moamine-ui.github.io/ with a disposable local batch. This test resets the batch. See evidence/ for captures and test logs. Run python -m compileall -q . for syntax checks.

Course sources are the [production line](https://advancedprogrammingsrh.github.io/production-line.html), [Git lesson](https://advancedprogrammingsrh.github.io/version-control.html) and [module schedule](https://advancedprogrammingsrh.github.io/module.html). [Hamza Aamir’s example](https://hamza25aamir-sudo.github.io/hamza25aamir.github.io/index.html) informed navigation. Codex generated the new implementation, testing and documentation from the student brief. Earlier ChatGPT work was described but its source archive and hosted implementation were unavailable.

## Portfolio pages

[Play the browser game](https://moamine-ui.github.io/game.html) or open the [line](https://moamine-ui.github.io/line.html). The browser game uses Canvas and JavaScript with the supplied sprites. For native Pygame run python game.py or python version1.py, version2.py or version3.py. All four scripts share the original/ folder.

Run python build_site.py after changing the page templates or panel.html. The script regenerates the ten site pages. Keep the existing evidence folder. The local server opens directly on the HMI at / and serves the portfolio at /index.html.
