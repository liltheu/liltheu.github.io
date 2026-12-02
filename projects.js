// Conteúdo das abas de cada projeto.
// media: lista de { type: 'video' | 'img' | 'flow', src, poster, vertical }
window.PROJECTS = {
  lowpoly2: {
    title: 'Low Poly Project Game 2',
    meta: ['Unity', 'C#', 'Solo project'],
    media: [{ type: 'video', src: 'assets/video/low-poly-coop.mp4', poster: 'assets/img/poster-low-poly-coop.jpg' }],
    body: `
      <p>I just wanted to make a fun local co-op game with a cute look, something to play with friends or with your partner on the couch. Still in development.</p>`
  },
  custom: {
    title: 'Customization Player Project',
    meta: ['Unity', 'C#', 'Pixel art', 'Solo project'],
    media: [{ type: 'video', src: 'assets/video/player-customization.mp4', poster: 'assets/img/poster-player-customization.jpg' }],
    body: `
      <p>This started as a project with other developers. The idea was a Scott Pilgrim style game, but co-op. Each of us was supposed to take care of some mechanics, but nobody actually built anything, so I made these assets (yes, I drew the character sprites) and the character customization screen.</p>
      <p>That's what's left of it. I loved how the art came out though, so it's still an open project.</p>`
  },
  lowpoly: {
    title: 'Low Poly Project Game',
    meta: ['Unity', 'C#', 'Solo project'],
    media: [{ type: 'video', src: 'assets/video/low-poly-game.mp4', poster: 'assets/img/poster-low-poly-game.jpg' }],
    body: `
      <p>Here I was practicing building things fast. I picked a drawing from the internet as a reference and challenged myself to make a whole scene totally inspired by it. This was the result. I only added the menu to give it that game feel.</p>`
  },
  '25d': {
    title: '2.5D Project Game',
    meta: ['Unity', 'C#', 'Pixel art', 'Solo project'],
    media: [{ type: 'video', src: 'assets/video/2-5d-game.mp4', poster: 'assets/img/poster-2-5d-game.jpg' }],
    body: `
      <p>The idea came after I saw a 2.5D game on Instagram. I thought it was beautiful, I liked the perspective and how it mixed 3D realism with pixel art. The main character and his animations are my own designs.</p>
      <p>It's an older project and I haven't pushed it much further yet. So far there's player movement, animations and a small beach with palm trees.</p>`
  },
  speed: {
    title: 'Speed draw',
    meta: ['Illustration'],
    media: [{ type: 'video', src: 'assets/video/speed-draw.mp4', poster: 'assets/img/poster-speed-draw.jpg' }],
    body: `<p>A full illustration from the first line to the final colors, sped up.</p>`
  },

  // ---------------- LAB ----------------
  bait: {
    title: 'Bait',
    meta: ['Mobile game', 'HTML5 Canvas', 'JavaScript', 'Capacitor', 'Android'],
    play: true,
    media: [{ type: 'img', src: 'assets/img/bait-poster.jpg', vertical: true }],
    body: `
      <p>Bait is a casual fishing game made for phones. I wanted something relaxing to play in short sessions, with that warm hand painted look of cozy mobile games.</p>
      <h4>How it plays</h4>
      <ul>
        <li>You start on <b>Rio Sereno</b>, where Vô Tião, the oldest fisherman on the river, teaches you the basics.</li>
        <li>Cast the line, wait for the bite and win a short minigame to bring the fish in. Every fish has a size, a rarity and a value.</li>
        <li>Sell what you catch or keep it in your backpack to complete the collection. Missions, a rune puzzle and a shop give you new rods and more places on the map.</li>
        <li>There's a day and night cycle, ambient sound and music, and you can hide the whole HUD to just watch the river.</li>
      </ul>
      <h4>How it's built</h4>
      <p>The whole game runs on an HTML5 canvas in plain JavaScript, no engine. The same code becomes an Android app through Capacitor, and every push to the repo builds a new APK automatically with GitHub Actions. On the web it works offline as a PWA, so on an iPhone you can add it to the home screen and it opens like a real app.</p>`
  },
  p01: {
    title: 'Project 01',
    meta: ['Unity 6', 'C#', 'URP', 'Cinemachine', 'Input System', 'In development'],
    media: [
      { type: 'video', src: 'assets/video/projeto01-trailer.mp4', poster: 'assets/img/projeto01-poster.jpg', controls: true },
      { type: 'video', src: 'assets/video/projeto01-air.mp4', poster: 'assets/img/projeto01-air.jpg', optional: true }
    ],
    body: `
      <p>This is the game I'm working on right now. It's the evolution of my low poly co-op idea: a cute third person game on floating islands, made to be played together on the same screen.</p>
      <h4>What's in so far</h4>
      <ul>
        <li><b>Movement:</b> walk, run, jump and double jump, with coyote time and air control so it feels good on a gamepad.</li>
        <li><b>Combat:</b> a three hit combo, a special move and an attack in the air that slams down and opens a neon pixel grid on the ground.</li>
        <li><b>Item wheel:</b> hold a button, time slows down and you pick a weapon (katana, hammers, swords), a vehicle or some food to heal.</li>
        <li><b>Skate and BMX:</b> you can spawn them anytime and ride around. The character's hands and feet stick to the board and the handlebar.</li>
        <li><b>Local co-op:</b> each player has their own input and camera, so it splits the screen for up to four people.</li>
      </ul>
      <h4>Under the hood</h4>
      <p>Built with Unity 6 and URP. The orbit camera uses Cinemachine, controls go through the new Input System and every player reads their own device. Everything is still placeholder in some places, but the base already feels fun to play.</p>`
  },
  iaclips: {
    title: 'I.A Clips',
    meta: ['Python', 'FastAPI', 'faster-whisper', 'FFmpeg', 'Local LLM'],
    media: [
      { type: 'img', src: 'assets/img/apps/iaclips-1.png' },
      { type: 'video', src: 'assets/video/iaclips-corte.mp4', vertical: true, controls: true }
    ],
    body: `
      <p>I stream on Twitch and cutting clips by hand takes forever. So I built a program that does it for me. You give it a link and it gives you vertical clips with captions ready for TikTok, Reels and Shorts.</p>
      <h4>How it works</h4>
      <ol>
        <li>Paste a Twitch VOD, a YouTube video, a file from the PC, or point it to a live that's happening right now.</li>
        <li>It downloads the video and transcribes everything with Whisper, running on my own GPU.</li>
        <li>It measures how excited my voice gets over time. Laughing and yelling usually mean a good moment.</li>
        <li>A language model running locally reads the transcript and picks the best moments, with a title for each one.</li>
        <li>FFmpeg cuts and rebuilds each clip in 9:16, with the facecam on top, the game below, animated captions and my channel name.</li>
      </ol>
      <p>Live mode cuts the stream in parts while I'm still playing, so the clips are ready when I end the live. I can also adjust the start and end of each clip, change the layout and open them on my phone with a QR code to post right away.</p>
      <p class="note">Above you can see a real clip it made from one of my lives.</p>`
  },
  isaac: {
    title: 'ISAAC',
    meta: ['Python', 'LM Studio', 'Local AI', 'Web UI'],
    media: [
      { type: 'img', src: 'assets/img/apps/isaac-1.png' },
      { type: 'img', src: 'assets/img/apps/isaac-2.jpg' }
    ],
    body: `
      <p>My drives were always almost full and I never knew what was eating the space. ISAAC is the assistant I made to look through my PC and help me clean it up without the fear of deleting something important.</p>
      <h4>How it works</h4>
      <ul>
        <li>It lists every drive with how much space is left and checks the health of the physical disks.</li>
        <li>You pick a drive or a folder and it scans everything: biggest folders, cache and junk, duplicate files, giant files and stuff nobody opened in years.</li>
        <li>An AI running locally in LM Studio looks at the results and suggests what to clean and how to organize your folders. You can also just chat with it.</li>
        <li>Nothing is deleted for good. Everything goes to the Recycle Bin, and any organizing it does can be undone.</li>
      </ul>
      <p>It only uses Python's standard library and opens in the browser, so it runs on any Windows PC with no installation.</p>`
  },
  tela: {
    title: 'Segunda Tela',
    meta: ['Python', 'aiohttp', 'WebSocket', 'DXGI', 'Windows'],
    media: [
      { type: 'img', src: 'assets/img/apps/segundatela-phone.jpg', optional: true },
      { type: 'img', src: 'assets/img/apps/segundatela-1.jpg' }
    ],
    body: `
      <p>I had an old Galaxy Tab sitting in a drawer and wanted a second monitor. The apps that do this were paid, laggy or didn't support the tablet anymore. So I made my own, and the tablet doesn't even need an app. It just opens a page in the browser.</p>
      <h4>How it works</h4>
      <ul>
        <li>A virtual display driver makes Windows think there's a real second monitor connected.</li>
        <li>The program captures that screen straight from the GPU, splits it into small pieces and only sends the parts that changed, as JPEG over a WebSocket.</li>
        <li>The tablet draws those pieces in the browser, and your taps are sent back to the PC as mouse clicks.</li>
        <li>It works over Wi‑Fi or USB cable. With the cable plugged in, a button in the panel opens the page on the tablet by itself.</li>
      </ul>
      <p>The control panel shows FPS and latency for each connected device and lets you choose between sharpness and smoothness, live, without reconnecting.</p>`
  },
  ponte: {
    title: 'Ponte Spinning',
    meta: ['Python', 'Bluetooth LE', 'FTMS', 'Web UI'],
    media: [{ type: 'img', src: 'assets/img/apps/ponte-1.jpg' }],
    body: `
      <p>I have a simple spin bike with just a cadence sensor (XOSS). Apps like MyWhoosh want a smart trainer that sends power in watts, so my bike couldn't be used there. This program is the bridge between the two.</p>
      <h4>How it works</h4>
      <ul>
        <li>It connects to the XOSS sensor over Bluetooth and reads the cadence (rpm).</li>
        <li>From the cadence, the resistance level I set on the bike and my weight, it estimates power, speed and calories.</li>
        <li>Then the PC announces itself over Bluetooth as a smart trainer using the standard fitness machine profile, and MyWhoosh pairs with it like it's a real one.</li>
      </ul>
      <p>The dashboard shows everything live, and when I turn the resistance knob on the bike I just match the level on screen with the arrow keys.</p>`
  },
  hqcam: {
    title: 'HQ Cam',
    meta: ['Swift', 'VideoToolbox', 'Python', 'D3D11', 'OBS Virtual Camera'],
    media: [{ type: 'flow' }],
    body: `
      <p>My iPhone camera is way better than any webcam I have, so I wanted to use it on the PC at full quality, without compressing it to death over the network. So I built my own.</p>
      <h4>How it works</h4>
      <ul>
        <li><b>On the iPhone</b>, a native Swift app captures up to 4K at 60 fps and encodes it with the phone's own hardware (H.264 or HEVC, up to 120 Mbps).</li>
        <li>It announces itself on the network, so the PC finds it automatically. It also works over the USB cable.</li>
        <li><b>On the PC</b>, a small Windows app receives the video, decodes it on the GPU and publishes it as a webcam.</li>
        <li>From there it shows up in Zoom, Meet, Discord and OBS like any other camera.</li>
      </ul>`
  }
};
