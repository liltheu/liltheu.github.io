# Dados de todos os projetos do portfólio.
# Para adicionar um projeto: copie um bloco, ajuste os campos e rode  python _build/build.py
#
# category: "games" ou "programs"
# ai: None (projeto sem IA) ou {"kind": "runs" | "built", "how": "texto curto"}
#     runs  = o programa roda modelos de IA
#     built = usei IA para desenvolver
# cover: {"video": ..., "poster": ...} ou {"img": ...} ou {"flow": True}
# media: lista com {"video"/"img": caminho, "poster", "vertical", "controls"} ou {"flow": True}

PROJECTS = [
    # ------------------------------------------------------------------ GAMES
    {
        "slug": "bait",
        "category": "games",
        "title": "Bait",
        "short": "A cozy fishing game for phones. You can play it right here.",
        "tags": ["HTML5 Canvas", "JavaScript", "Capacitor", "Android"],
        "status": "Playable",
        "ai": {"kind": "built", "how": "I designed the game, the art direction and the progression, and paired with AI coding assistants to write and debug the game code much faster than I could alone."},
        "play": "https://liltheu.github.io/bait_web/",
        "cover": {"img": "/assets/img/bait-poster.jpg", "vertical": True},
        "media": [{"img": "/assets/img/bait-poster.jpg", "vertical": True}],
        "body": """
<p>Bait is a casual fishing game made for phones. I wanted something relaxing to play in short sessions, with that warm hand painted look of cozy mobile games.</p>
<h3>How it plays</h3>
<ul>
  <li>You start on <b>Rio Sereno</b>, where Vô Tião, the oldest fisherman on the river, teaches you the basics.</li>
  <li>Cast the line, wait for the bite and win a short minigame to bring the fish in. Every fish has a size, a rarity and a value.</li>
  <li>Sell what you catch or keep it in your backpack to complete the collection. Missions, a rune puzzle and a shop give you new rods and more places on the map.</li>
  <li>There's a day and night cycle, ambient sound and music, and you can hide the whole HUD to just watch the river.</li>
</ul>
<h3>How it's built</h3>
<p>The whole game runs on an HTML5 canvas in plain JavaScript, no engine. The same code becomes an Android app through Capacitor, and every push to the repo builds a new APK automatically with GitHub Actions. On the web it works offline as a PWA, so on an iPhone you can add it to the home screen and it opens like a real app.</p>
""",
    },
    {
        "slug": "project-01",
        "category": "games",
        "title": "Project 01",
        "short": "My current game: third person co-op on floating islands, with combos, air slams, skate and BMX.",
        "tags": ["Unity 6", "C#", "URP", "Cinemachine", "Input System"],
        "status": "In development",
        "ai": {"kind": "built", "how": "Gameplay systems, editor tools and automated playtests were written pairing with AI assistants. The trailer here was recorded by a script that plays the game by itself."},
        "cover": {"video": "/assets/video/projeto01-loop.mp4", "poster": "/assets/img/projeto01-poster.jpg"},
        "media": [
            {"video": "/assets/video/projeto01-trailer.mp4", "poster": "/assets/img/projeto01-poster.jpg", "controls": True},
            {"video": "/assets/video/projeto01-air.mp4", "poster": "/assets/img/projeto01-air.jpg"},
        ],
        "body": """
<p>This is the game I'm working on right now. It's the evolution of my low poly co-op idea: a cute third person game on floating islands, made to be played together on the same screen.</p>
<h3>What's in so far</h3>
<ul>
  <li><b>Movement:</b> walk, run, jump and double jump, with coyote time and air control so it feels good on a gamepad.</li>
  <li><b>Combat:</b> a three hit combo, a special move and an attack in the air that slams down and opens a neon pixel grid on the ground.</li>
  <li><b>Item wheel:</b> hold a button, time slows down and you pick a weapon (katana, hammers, swords), a vehicle or some food to heal.</li>
  <li><b>Skate and BMX:</b> you can spawn them anytime and ride around. The character's hands and feet stick to the board and the handlebar.</li>
  <li><b>Local co-op:</b> each player has their own input and camera, so it splits the screen for up to four people.</li>
</ul>
<h3>Under the hood</h3>
<p>Built with Unity 6 and URP. The orbit camera uses Cinemachine, controls go through the new Input System and every player reads their own device. Some parts are still placeholder, but the base already feels fun to play.</p>
<p>The project also has automated playtests: scripts that enter play mode, press the buttons for you (jump, attack, ride the skate) and log what happened. The videos on this page were recorded that way, frame by frame.</p>
""",
    },
    {
        "slug": "low-poly-2",
        "category": "games",
        "title": "Low Poly Project Game 2",
        "short": "Low poly island adventure with a stylized ocean and exploration.",
        "tags": ["Unity", "C#"],
        "ai": None,
        "cover": {"video": "/assets/video/low-poly-coop.mp4", "poster": "/assets/img/poster-low-poly-coop.jpg"},
        "media": [{"video": "/assets/video/low-poly-coop.mp4", "poster": "/assets/img/poster-low-poly-coop.jpg"}],
        "body": """
<p>I just wanted to make a fun local co-op game with a cute look, something to play with friends or with your partner on the couch. This one grew into Project 01.</p>
""",
    },
    {
        "slug": "player-customization",
        "category": "games",
        "title": "Customization Player Project",
        "short": "Character customization with swappable outfits and colors. All sprites drawn by me.",
        "tags": ["Unity", "C#", "Pixel art"],
        "ai": None,
        "cover": {"video": "/assets/video/player-customization.mp4", "poster": "/assets/img/poster-player-customization.jpg"},
        "media": [{"video": "/assets/video/player-customization.mp4", "poster": "/assets/img/poster-player-customization.jpg"}],
        "body": """
<p>This started as a project with other developers. The idea was a Scott Pilgrim style game, but co-op. Each of us was supposed to take care of some mechanics, but nobody actually built anything, so I made these assets (yes, I drew the character sprites) and the character customization screen.</p>
<p>That's what's left of it. I loved how the art came out though, so it's still an open project.</p>
""",
    },
    {
        "slug": "low-poly",
        "category": "games",
        "title": "Low Poly Project Game",
        "short": "A night scene with a campfire, built as a speed challenge from a single reference.",
        "tags": ["Unity", "C#"],
        "ai": None,
        "cover": {"video": "/assets/video/low-poly-game.mp4", "poster": "/assets/img/poster-low-poly-game.jpg"},
        "media": [{"video": "/assets/video/low-poly-game.mp4", "poster": "/assets/img/poster-low-poly-game.jpg"}],
        "body": """
<p>Here I was practicing building things fast. I picked a drawing from the internet as a reference and challenged myself to make a whole scene totally inspired by it. This was the result. I only added the menu to give it that game feel.</p>
""",
    },
    {
        "slug": "2-5d",
        "category": "games",
        "title": "2.5D Project Game",
        "short": "A pixel art character walking around a 3D beach.",
        "tags": ["Unity", "C#", "Pixel art"],
        "ai": None,
        "cover": {"video": "/assets/video/2-5d-game.mp4", "poster": "/assets/img/poster-2-5d-game.jpg"},
        "media": [{"video": "/assets/video/2-5d-game.mp4", "poster": "/assets/img/poster-2-5d-game.jpg"}],
        "body": """
<p>The idea came after I saw a 2.5D game on Instagram. I thought it was beautiful, I liked the perspective and how it mixed 3D realism with pixel art. The main character and his animations are my own designs.</p>
<p>It's an older project and I haven't pushed it much further yet. So far there's player movement, animations and a small beach with palm trees.</p>
""",
    },

    # --------------------------------------------------------------- PROGRAMS
    {
        "slug": "ia-clips",
        "category": "programs",
        "title": "I.A Clips",
        "short": "Turns my Twitch lives into vertical clips with captions, ready to post.",
        "tags": ["Python", "FastAPI", "faster-whisper", "FFmpeg", "Qwen3 14B"],
        "ai": {"kind": "runs", "how": "Whisper (large-v3-turbo) transcribes the video on my GPU, and a language model running locally (Qwen3 14B) reads the transcript and picks the best moments. No cloud API, everything runs on my PC."},
        "cover": {"img": "/assets/img/apps/iaclips-1.png"},
        "media": [
            {"img": "/assets/img/apps/iaclips-1.png"},
            {"video": "/assets/video/iaclips-corte.mp4", "vertical": True, "controls": True},
        ],
        "body": """
<p>I stream on Twitch and cutting clips by hand takes forever. So I built a program that does it for me. You give it a link and it gives you vertical clips with captions ready for TikTok, Reels and Shorts.</p>
<h3>How it works</h3>
<ol>
  <li>Paste a Twitch VOD, a YouTube video, a file from the PC, or point it to a live that's happening right now.</li>
  <li>It downloads the video and transcribes everything with Whisper, running on my own GPU.</li>
  <li>It measures how excited my voice gets over time. Laughing and yelling usually mean a good moment.</li>
  <li>A language model running locally reads the transcript together with those voice peaks and picks the best moments, with a title for each one.</li>
  <li>FFmpeg cuts and rebuilds each clip in 9:16, with the facecam on top, the game below, animated captions and my channel name.</li>
</ol>
<p>Live mode cuts the stream in parts while I'm still playing, so the clips are ready when I end the live. I can adjust the start and end of each clip, change the layout and open them on my phone with a QR code to post right away. If the model is offline, it falls back to the voice peaks alone.</p>
<p class="note">The vertical video above is a real clip it made from one of my lives.</p>
""",
    },
    {
        "slug": "isaac",
        "category": "programs",
        "title": "ISAAC",
        "short": "Looks through my drives, finds junk, duplicates and huge files and helps me clean up.",
        "tags": ["Python", "LM Studio", "Local LLM", "Web UI"],
        "ai": {"kind": "runs", "how": "A local LLM served by LM Studio reads the scan results, suggests what to clean and how to organize folders, and answers questions about your disk in a chat."},
        "cover": {"img": "/assets/img/apps/isaac-2.jpg"},
        "media": [{"img": "/assets/img/apps/isaac-1.png"}, {"img": "/assets/img/apps/isaac-2.jpg"}],
        "body": """
<p>My drives were always almost full and I never knew what was eating the space. ISAAC is the assistant I made to look through my PC and help me clean it up without the fear of deleting something important.</p>
<h3>How it works</h3>
<ul>
  <li>It lists every drive with how much space is left and checks the health of the physical disks.</li>
  <li>You pick a drive or a folder and it scans everything: biggest folders, cache and junk, duplicate files, giant files and stuff nobody opened in years.</li>
  <li>An AI running locally in LM Studio looks at the results and suggests what to clean and how to organize your folders. You can also just chat with it.</li>
  <li>Nothing is deleted for good. Everything goes to the Recycle Bin, and any organizing it does can be undone.</li>
</ul>
<p>It only uses Python's standard library and opens in the browser, so it runs on any Windows PC with no installation.</p>
""",
    },
    {
        "slug": "segunda-tela",
        "category": "programs",
        "title": "Segunda Tela",
        "short": "An old Android tablet (or phone) as a second monitor for my PC, no app needed.",
        "tags": ["Python", "aiohttp", "WebSocket", "DXGI", "Windows"],
        "ai": {"kind": "built", "how": "Built pairing with AI assistants, especially for the low level parts: screen capture from the GPU, the virtual display driver setup and tuning the streaming."},
        "cover": {"img": "/assets/img/apps/segundatela-phone.jpg"},
        "media": [{"img": "/assets/img/apps/segundatela-phone.jpg"}, {"img": "/assets/img/apps/segundatela-1.jpg"}],
        "body": """
<p>I had an old Galaxy Tab sitting in a drawer and wanted a second monitor. The apps that do this were paid, laggy or didn't support the tablet anymore. So I made my own, and the tablet doesn't even need an app. It just opens a page in the browser. Above it's running on my phone, showing my game.</p>
<h3>How it works</h3>
<ul>
  <li>A virtual display driver makes Windows think there's a real second monitor connected.</li>
  <li>The program captures that screen straight from the GPU, splits it into small blocks and only sends the parts that changed, as JPEG over a WebSocket.</li>
  <li>The tablet draws those pieces in the browser, and your taps are sent back to the PC as mouse clicks.</li>
  <li>It works over Wi‑Fi or USB cable. With the cable plugged in, a button in the panel opens the page on the tablet by itself.</li>
</ul>
<p>The control panel shows FPS and latency for each connected device and lets you choose between sharpness and smoothness, live, without reconnecting.</p>
""",
    },
    {
        "slug": "ponte-spinning",
        "category": "programs",
        "title": "Ponte Spinning",
        "short": "Makes my simple spin bike show up as a smart trainer in MyWhoosh.",
        "tags": ["Python", "Bluetooth LE", "FTMS", "Web UI"],
        "ai": {"kind": "built", "how": "Built pairing with AI assistants to figure out the Bluetooth fitness machine protocol and the power estimation."},
        "cover": {"img": "/assets/img/apps/ponte-1.jpg"},
        "media": [{"img": "/assets/img/apps/ponte-1.jpg"}],
        "body": """
<p>I have a simple spin bike with just a cadence sensor (XOSS). Apps like MyWhoosh want a smart trainer that sends power in watts, so my bike couldn't be used there. This program is the bridge between the two.</p>
<h3>How it works</h3>
<ul>
  <li>It connects to the XOSS sensor over Bluetooth and reads the cadence (rpm).</li>
  <li>From the cadence, the resistance level I set on the bike and my weight, it estimates power, speed and calories.</li>
  <li>Then the PC announces itself over Bluetooth as a smart trainer using the standard fitness machine profile, and MyWhoosh pairs with it like it's a real one.</li>
</ul>
<p>The dashboard shows everything live, and when I turn the resistance knob on the bike I just match the level on screen with the arrow keys.</p>
""",
    },
    {
        "slug": "hq-cam",
        "category": "programs",
        "title": "HQ Cam",
        "short": "My iPhone camera as a 4K webcam for the PC, over Wi‑Fi or cable.",
        "tags": ["Swift", "VideoToolbox", "Python", "D3D11", "OBS Virtual Camera"],
        "ai": {"kind": "built", "how": "Built pairing with AI assistants on both sides: the native Swift app on the iPhone and the Windows receiver with GPU decoding."},
        "cover": {"flow": True},
        "media": [{"flow": True}],
        "body": """
<p>My iPhone camera is way better than any webcam I have, so I wanted to use it on the PC at full quality, without compressing it to death over the network. So I built my own.</p>
<h3>How it works</h3>
<ul>
  <li><b>On the iPhone</b>, a native Swift app captures up to 4K at 60 fps and encodes it with the phone's own hardware (H.264 or HEVC, up to 120 Mbps).</li>
  <li>It announces itself on the network, so the PC finds it automatically. It also works over the USB cable.</li>
  <li><b>On the PC</b>, a small Windows app receives the video, decodes it on the GPU and publishes it as a webcam.</li>
  <li>From there it shows up in Zoom, Meet, Discord and OBS like any other camera.</li>
</ul>
""",
    },
]

CATEGORIES = {
    "games": {
        "title": "Games",
        "intro": "Playable worlds, expressive characters and experiments, mostly built in Unity.",
        "cover": {"video": "/assets/video/projeto01-loop.mp4", "poster": "/assets/img/projeto01-poster.jpg"},
    },
    "programs": {
        "title": "Programs",
        "intro": "Apps and tools I built because I needed them in my own day to day.",
        "cover": {"img": "/assets/img/programs-cover.jpg"},
    },
}

AI_KINDS = {
    "runs": {"label": "Runs AI", "title": "AI inside the product",
             "intro": "These programs run AI models themselves, locally on my own PC, with no paid API behind them."},
    "built": {"label": "Built with AI", "title": "Built with AI",
              "intro": "Here AI is part of how I work. I come up with the idea, design how it should look and feel, break it into steps and test everything, and I pair with AI coding assistants to write and debug the code a lot faster."},
}
