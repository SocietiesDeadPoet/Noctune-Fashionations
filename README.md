# Noctune Fashionations

*Turn your fascinations into fashionations.*

A browser-based fashion prompt builder and companion to [Narrative Hallucinations](https://github.com/SocietiesDeadPoet/Narrative-Hallucinations).

[![Fashionations Alpha. The Blightworn Wanderer and The Living Manuscript Attendant shown side by side with garment details and color palettes.](assets/fashionations-alpha.png)](https://societiesdeadpoet.github.io/Noctune-Fashionations/)

[Open Fashionations Alpha](https://societiesdeadpoet.github.io/Noctune-Fashionations/) or download `index.html` and open it in a browser. No installation or API key is required. The app builds prompts locally. You supply the prompt to your preferred image generator.

1. Choose **Character sheet** to style an existing character or **Outfit only** to show the clothes on their own.
2. Use **+ Add style** to combine as many of the 304 styles as you like. Randomize starts with three styles and keeps larger selections at their current size. Choose whether they affect clothing, illustration, or both.
3. Adjust garment expression and optionally blend visual diffusion layers. Lock layers to keep them during randomization.
4. Copy your prompt. Attach the original character reference for character sheets. Download the optional PNG layout guide under **Sheet template**.

Character prompts prioritize the original face and physique. Check the generated result against your reference for consistency.

## Save and restore

Under the prompt, enter a setup name and choose **Save**. Select a saved setup and choose **Load** to use it again. Browser saves are local to this site and browser profile. Replacing or removing one asks for confirmation.

- **Download JSON** saves the full setup, including both sheet inputs, style order, garment expression, typed influences and every diffusion layer, strength and lock. Keep a JSON backup before clearing browser data or switching devices.
- **Download TXT** saves exactly the text in the prompt box, ready for your image generator.
- **Import TXT / JSON** or **Paste a prompt** to select the sheet type, character or outfit brief, style mix, application mode, garment expression and active diffusion layers. For pasted text, choose **Import pasted prompt**. Diffusion opens when enabled.
- Use a complete Fashionations prompt. Imports recognize wrapped lines and alternative dash separators. Styles match by full entry or unambiguous name, even after custom text. Unrecognized or ambiguous entries go into **Additional influences**. If you shortened a description, check the preview because the app uses current catalog wording.
- TXT only restores choices expressed in the prompt. Use JSON to preserve locks, muted layers and hidden fields. Incompatible files leave the current setup unchanged.
- **Copy setup link** opens the same choices in the live app. Anyone with the link can read all typed settings, including the character name and outfit brief. For long setups, share the JSON file.

Reference images stay separate. To reuse an outfit setup for a character, load it, switch to **Character sheet**, enter the character name and attach the reference sheets in your image generator.

## Browser regression test

With Python, Playwright and Chromium installed, run `python tests/save_restore.py`. Set `CHROMIUM_PATH` to use an existing Chromium executable.
