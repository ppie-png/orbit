<p align="center">
  <img src="docs/banner.jpg" alt="Orbit – World news, made personal.">
</p>

<p align="center">
  <b>The whole world's news on a globe you can spin.</b><br>
  A free desktop app for Windows 10 and 11.
</p>

<p align="center">
  <a href="https://github.com/ppie-png/orbit/releases/latest/download/Orbit.exe"><b>Download Orbit.exe</b></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/ppie-png/orbit/releases">All releases</a>
</p>

---

## Why Orbit?

News apps show you a feed. Orbit shows you the **world**.
Top stories sit right on the countries where they happen, so you see at a glance where things are moving.
Click a country and you read what its own newspapers are saying, not just what reaches your local headlines.

<img src="docs/globus.jpg" alt="Orbit globe with headlines on the countries">

## What you can do

| | |
|---|---|
| **Spin the globe** | Headlines pinned to their countries. Rotate, zoom, click. Prefer a flat map? One switch. |
| **Go local, anywhere** | Open any country and read its top stories from its own media, in the original language or translated. |
| **Follow what matters** | Track companies, people or places as topics. Orbit tells you the moment something new appears, even as a push to your phone. |
| **AI, only if you want it** | Short summaries, translations and a search that understands typos. Runs fully on your PC, or with Google Gemini. |
| **Read without leaving** | A built-in browser with a tracker blocker opens articles right inside Orbit. |
| **Always up to date** | New versions download in the background. One click restarts Orbit exactly where you left off. |

## How it works

Everything happens on your computer. There is no Orbit server and no account.

```mermaid
flowchart LR
    A["News sources<br/>(Google News, publishers)"] --> B["Orbit on your PC"]
    B --> C["Globe & country view"]
    B --> D["Alerts for your topics"]
    D -. optional .-> E["Push to your phone<br/>(Telegram)"]
    B -. optional .-> F["AI<br/>local or Gemini"]
```

## Get started

1. **[Download Orbit.exe](https://github.com/ppie-png/orbit/releases/latest/download/Orbit.exe)**
2. Double-click it. No installer, no sign-up.

> **Windows SmartScreen warning?**
> Orbit is not code-signed yet, so Windows may say *"Windows protected your PC"* the first time.
> Click **More info → Run anyway**.

## Privacy

- Your topics, settings and keys never leave your computer.
- No accounts, no ads, no tracking.
- The AI can run 100 % locally. If you choose Gemini, only the text you ask it to translate or summarize is sent to Google.

## Good to know

- **Language:** the app interface is in German for now. News comes from every country in its own language, and Orbit can translate it for you.
- **Requirements:** Windows 10 or 11 (64-bit) with Microsoft Edge WebView2, which current Windows versions already include.
