# He types himself in

A 32-second motion piece for [ohehaebibi.dev](https://ohehaebibi.dev). 1920×1080, 60 fps, 120 BPM.
Watch `oheha-film.mp4`, or open `film.html` for a live, silent preview.

The site's red caret opens the film, runs through it and closes it.

| Time | Scene | On screen | Sound |
|---|---|---|---|
| 0–3s | Cold open | Caret types `const dev = "Oheha";`, then splits the dark open | Keys, low drone |
| 3–9s | The desk | Oheha at the laptop. Characters fly into distriQ's `dequeue` Lua script | Bass riff enters |
| 9–13s | Inside the visor | That script running: jobs, workers, a lost heartbeat, the job redelivered | Drums; a bell per pickup |
| 13–18s | Works | SwenAutos, Agbejo, Breezefee, The Oloja Foundation, Exergy Intelligence | Full groove |
| 18–24s | The build | `Hero.tsx` is typed and each line builds its part of the hero | One note per part |
| 24–27s | The hero | The real homepage hero, full frame | Groove returns |
| 27–32s | Close | Click on "Start a project", then `ohehaebibi.dev` | Keys alone, low B, chord |

## Changing it

- `film.html`: every scene, as a pure function of time (`render(t)`)
- `sound.py`: the synthesised soundtrack, which reads the typing times from the film
- `./build.sh`: renders everything (needs Playwright, numpy and ffmpeg)
- `node render.js 8 21.4`: stills at those seconds, for quick checks

On-screen code is excerpted and lightly condensed from the `distriQ` and portfolio repositories.
