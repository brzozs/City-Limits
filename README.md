# City Limits

**Design intersections. Keep traffic moving.**

City Limits is a top-down traffic simulation game developed as a Spring 2026 RPI RCOS team project. Build a connected road network, manage rush-hour demand, and improve your flow score as the city grows.

[Play in your browser](https://brzozs.github.io/City-Limits/) · [Source code](https://github.com/brzozs/City-Limits) · [MIT License](LICENSE)

![City selection](assets/menu.png)

![City Limits gameplay](assets/gameplay.png)

## Play

Choose New York City, Los Angeles, or Chicago. Each city has a different bundled traffic profile. Start with Level 1 (a 3×1 grid), then progress to Level 2 (3×2) and Level 3 (3×3). Place intersections so green entries connect to red exits, then start traffic. Each level begins at 7 AM in a simulated day; the target flow scores are 45%, 55%, and 65%.

| Action | Desktop | Touchscreen |
| --- | --- | --- |
| Place intersection | Drag from palette to grid | Open palette, select a tool, tap a cell |
| Rotate | R | Rotate toolbar |
| Delete | Right-click | Select and tap Delete |
| Undo deletion | U | Undo toolbar |
| Pause | P / Esc or Pause button | Pause button |

Unlock All on the city menu allows you to explore any level without progression.

## Run locally

Python 3.12 recommended. No account, credentials, or database required.

```bash
git clone https://github.com/brzozs/City-Limits.git
cd City-Limits
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` instead.

### Browser build

```bash
python -m pip install -r requirements-dev.txt
bash tools/build-web.sh
python -m http.server 8080 --directory src/build/web
```

Open <http://localhost:8080>. The browser build uses Pygbag to package the original Python/Pygame game as WebAssembly. The first browser load needs internet access for Pygbag runtime assets.

### Docker

With Docker and Docker Compose installed:

```bash
docker compose up --build
```

Open <http://localhost:8080>. This builds and tests the Python game in a container, then serves the browser package using Nginx. Stop with Ctrl+C or `docker compose down`. A versioned container is published to GitHub Container Registry when a version tag passes CI.

## How the simulation works

- `src/main.py`: game loop, menus, input, level progression, scoring and rendering.
- `src/grid_network.py`: intersection connections and vehicle routing.
- `src/intersection.py`: intersection geometry and supported road arms.
- `src/car.py`: vehicle movement and travel statistics.
- `src/traffic_data.py`: hourly traffic profiles, interpolation and spawn intervals.
- `site/`: earlier JavaScript mobile prototype; the deployed game uses the original Python implementation.

Flow score combines average speed relative to the speed limit, ideal travel time relative to actual travel time, and the proportion of time spent moving:

```
flow = min(v_avg/v_limit, 1) × min(t_ideal/t_actual, 1)
       × (1 − t_idle/t_actual) × (successful routes/attempted routes)
```

If no car completes a route, the score is zero. When no routes have been attempted, the routing multiplier is omitted. The game uses scaled time, simplified geometry and modeled traffic rather than a validated engineering traffic model.

### Traffic data and limitations

The original project references public transportation datasets from [NYC DOT](https://data.cityofnewyork.us/Transportation/Automated-Traffic-Volume-Counts/7ym2-wayt/data), [LADOT](https://ladot.lacity.gov/residents/traffic-counts), and [Chicago DOT traffic counts](https://data.cityofchicago.org/Transportation/Average-Daily-Traffic-Counts/mi9s-c3e9) and [historical congestion estimates](https://data.cityofchicago.org/Transportation/Chicago-Traffic-Tracker-Historical-Congestion-Esti/4g9f-3jbs). Exact raw records and aggregation methods for the bundled values are not recorded in the repository. Treat the fixed 24-hour profiles as illustrative game inputs, not live observed or independently validated traffic counts. Spawn intervals are interpolated between hours and scaled for difficulty.

## Testing

```bash
python -m pip install -r requirements-dev.txt
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python -m pytest -q
node --test tests/site/*.test.mjs
```

The Python tests cover network connections, intersection rotation, flow scoring, touch input, traffic profiles, and the browser HTML patch. The Node tests check parity of the earlier mobile prototype. GitHub Actions runs the tests, builds the browser package, and smoke-tests the Docker image; the Pages workflow verifies the Python suite before deploying main.

## Credits

Built by the City Limits RCOS team at Rensselaer Polytechnic Institute. See the [repository contributors](https://github.com/brzozs/City-Limits/graphs/contributors) for individual contributions. Licensed under the [MIT License](LICENSE).

### Unified development checks

With the dev requirements installed in a virtual environment, run `bash scripts/check.sh` for the same Python, JavaScript and browser build checks used on every PR. Run `bash scripts/check-container.sh` only in an authorized disposable Docker environment to verify the local container; it does not publish anything. A versioned image is only published from an explicitly authorized version tag, and the existing Pages release workflow is unchanged.
