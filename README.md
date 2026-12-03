# Nexus Control Center

Make your screen look like mission control.

One click and your monitor fills with live charts, AI agents and a terminal that answers back. No skills, no setup, nothing real happening. Type `boost load` and the whole screen reacts. Anyone walking by won't know the difference.

Everything on screen is random and simulated. It does not monitor, connect to or control anything real, and it makes no network requests.

Good for a second monitor at your desk, a background on video calls, an office or garage display, and film props or streams.

Live demo: [monsonfab.com/nexus](https://monsonfab.com/nexus/). Build log: [MDF-008](https://monsonfab.com/builds/nexus-control-center/).

![Screenshot](assets/screenshot.png)

## Use it

- In a browser: open `index.html`. It is one self-contained file.
- On a Mac: download the zip from Releases, unzip, and open the app. It opens in Chrome, Brave or Edge app mode, or your default browser.

The Mac app is unsigned. On current macOS, if it is blocked, open System Settings, Privacy & Security, scroll to the message about the app and choose Open Anyway.

## Terminal commands

Type `help` in the app for the full list. Tab completes, Up/Down recalls history, Ctrl+L clears.

| Command | What happens |
|---|---|
| `status`, `resources`, `alerts` | System summary, resource levels, active warnings |
| `agents`, or an agent name such as `router` | List of the eight agents, or details on one |
| `pause <agent>` / `resume <agent>` | Pause or resume an agent |
| `run diagnostics` | Four-step scan, then a healthy-node summary |
| `boost load` / `throttle` / `normalize` | Simulated load surge, cool-down, reset |
| `scale up` / `scale down` | Add or remove nodes in the cluster grid |
| `clear log` | Empty the event stream |
| `uptime`, `time`, `joke` | Small talk |

The terminal is a scripted keyword responder. It does not use an AI model or any network service.

## Use it in OBS

Add a Browser source, tick Local file and pick `index.html` (or use the web version URL), and set the size to your canvas. Right-click the source and choose Interact to type commands live.

## Build the Mac app

```
./build.sh 03
```

This packages `index.html`, the icon and the launcher into `dist/NexusControlCenter03.zip`.

## Files

- `index.html`: the whole app (HTML, CSS and JavaScript, no dependencies)
- `app/`: launcher script and Info.plist for the Mac wrapper
- `assets/`: icon and the script that generates it

## License

MIT. See `LICENSE`. Made by [Monson Digital Fabrication](https://monsonfab.com/builds/).
