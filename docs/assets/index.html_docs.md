# Documentation: assets/index.html
**File Path:** `assets/index.html`
**File Size:** 2226 bytes (84 lines)
**Generated:** 2025-11-15T12:54:52.992956

---

## Table of Contents
1. [Original Source](#original-source)
2. [High-Level Overview](#high-level-overview)
3. [Detailed Walkthrough](#detailed-walkthrough)
4. [Usage Examples](#usage-examples)
5. [Performance & Security](#performance--security)
6. [Related Files](#related-files)
7. [Testing](#testing)

---

## Original Source

```
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="stylesheet" href="asciinema-player.css">
  <style>
    :root {
      --term-color-background: black;
    }

    html, body {
      height: 100%;
      margin: 0;
      overflow: hidden;
    }

    html {
      padding: 0;
    }

    body {
      box-sizing: border-box;
      padding: 40px;
      background-color: color-mix(in oklab, var(--term-color-background) 90%, black);
      transition: background-color 0.2s;
    }

    div.ap-wrapper:fullscreen {
      background-color: inherit;
    }

    .ap-player {
      margin: auto 0px;
      opacity: 0;
      box-shadow: color-mix(in oklab, var(--term-color-background) 50%, black) 0px 0px 60px 5px;
    }
  </style>
</head>
<body>
  <script src="asciinema-player.min.js"></script>

  <script>
    const loc = window.location;
    const params = new URLSearchParams(loc.hash.replace('#', '?'));

    let bufferTime = params.get('bufferTime');

    if (bufferTime !== null) {
      bufferTime = parseFloat(bufferTime);
    };

    const src = {
      driver: 'websocket',
      url: loc.protocol.replace("http", "ws") + '//' + loc.host + '/ws',
      bufferTime
    };

    const fit = params.get('fit');
    const terminalLineHeight = params.get('terminalLineHeight');

    const opts = {
      logger: console,
      fit: fit === null ? 'both' : fit,
      theme: params.get('theme'),
      autoPlay: params.get('autoPlay') !== 'false',
      terminalFontFamily: params.get('terminalFontFamily'),
      terminalLineHeight: terminalLineHeight === null ? undefined : parseFloat(terminalLineHeight)
    };

    console.debug('initializing the player', { src, opts });

    window.player = AsciinemaPlayer.create(src, document.body, opts);

    window.player.addEventListener('reset', () => {
      const el = window.player.el.getElementsByClassName('ap-player')[0];
      const style = window.getComputedStyle(el);
      const color = style.getPropertyValue("--term-color-background");
      document.documentElement.style.setProperty('--term-color-background', color);
      el.style.opacity = 1;
    });
  </script>
</body>
</html>

```

## High-Level Overview

This file is part of the repository.

## Detailed Walkthrough

## Usage Examples

This file can be imported and used within the project. See the source code above for specific implementation details.

## Performance & Security

No specific security concerns identified in automated analysis.

## Related Files

Related files will be identified during the repository analysis.

## Testing

See the project's test suite for testing this component.

