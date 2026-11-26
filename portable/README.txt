ClipKit - turn long videos into captioned clips, on your own computer
=====================================================================

Start
  1. Unzip this folder somewhere with a short path, for example C:\ClipKit
     (not inside Downloads\something\something: Windows can't read very long paths).
  2. Double-click "Start ClipKit.bat". It opens in your browser at http://127.0.0.1:8765
     The first start takes up to a minute while it loads the speech model.
  3. Open the AI page (bottom of the sidebar), pick an AI service, paste your key and press Save and test.
     A free Gemini key works: https://aistudio.google.com/apikey
     Or a model on your own computer with Ollama or LM Studio, no key needed.

Make clips
  Paste a YouTube, Twitch or Kick link (or press Upload), choose a Style and a size
  (9:16 vertical, 4:5 portrait or 1:1 square), and press Make clips.
  Any finished clip can be copied in another size from its window.

Your brand
  Settings > Brand kit: upload your logo, choose where it goes and how big, add a tagline
  like @yourname, and pick your usual clip size. It goes on every new clip.
  Fonts and colours of the captions are on the Styles page.

Stop
  Double-click "Stop ClipKit.bat" (or Settings > App > Close ClipKit).

Where things are kept
  Everything (videos, clips, settings, your AI key) is in the "data" folder next to this file.
  To move ClipKit to another computer, copy the whole folder. To delete it, delete the folder.

Nothing is installed. The only things sent out go to the AI service you choose (the transcript text,
and with Gemini also the sound of the chosen moments) and to the sites you download videos from.

Credits
  ClipKit is based on PeakCut (MIT licence, see app\LICENSE). Speech recognition by NVIDIA Parakeet
  (CC-BY-4.0) through sherpa-onnx. Video work by FFmpeg (GPL, see bin\FFMPEG-LICENSE.txt).
  Python by the Python Software Foundation (see python\LICENSE.txt).
