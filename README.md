# Denstone Sports

A phone web game that works offline once it has been opened.

On a phone, open the link once with signal, then add it to the home screen
(iPhone: Safari Share > Add to Home Screen; Android: Chrome menu > Add to Home screen).
After that it plays with no signal. When the phone is online again, it picks up the newest version.

## Updating

    python3 tools/build.py <path to game index.html> .

then commit and push. `tools/build.py` swaps the online fonts for the local copies in `fonts/`,
adds the home-screen icon tags and the offline service worker (`sw.js`, from `tools/sw.template.js`).
