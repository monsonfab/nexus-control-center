# Nexus Control Center

A free, simulated AI control center. It shows a live block cluster, a CPU/GPU graph, eight named agents and a terminal you can type into. Everything on screen is random and simulated. It does not monitor, connect to or control anything real, and it makes no network requests.

Good for screen backgrounds, streams, film props and demos.

![Screenshot](assets/screenshot.png)

## Use it

- In a browser: open `index.html`. It is one self-contained file.
- On a Mac: download the zip from Releases, unzip, and open the app. It opens in Chrome, Brave or Edge app mode, or your default browser.

The Mac app is unsigned. On current macOS, if it is blocked, open System Settings, Privacy & Security, scroll to the message about the app and choose Open Anyway.

## Terminal commands

Type `help` in the app for the full list. Examples: `status`, `agents`, `pause`, `resume`, `diagnostics`, `boost`, `throttle`, `scale`. Tab completes, the up arrow recalls history, Ctrl+L clears.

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

MIT. See `LICENSE`. Made by Monson Digital Fabrication, Springfield, Missouri.
