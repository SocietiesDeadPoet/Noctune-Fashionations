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

## Change a character’s outfit

Start with **Character sheet**. The character name is optional. Attach your preferred character sheet in your image generator. The generated prompt includes a reminder and directs the generator to preserve identity, anatomy, markings and the character’s masked or unmasked state.

| Outfit source | What to attach | How the prompt uses it |
| --- | --- | --- |
| Restyle existing outfit | Character sheet | Rework the cut, silhouette, layers and materials in the selected style while retaining signature details. |
| Use a separate outfit sheet | Character sheet first, outfit sheet second | Take the identity from the first sheet and fit the clothing from the second to that character. |
| Design a new outfit | Character sheet | Create a new wardrobe fitted to the original body. |

Choose **Clothing only** to keep the original illustration technique. **Clothing and illustration** changes both. With an existing outfit, **Illustration only** keeps the garment design and changes how it is drawn.

Choose **Full fashion sheet** for a detailed breakdown, **Portrait + turnaround** for a portrait and four aligned views, or **Before & after** to compare the original with the conversion in the same pose. In the comparison, diffusion only applies to the after panel. The optional PNG layout guide follows this choice.

## Save and restore

Under the prompt, enter a setup name and choose **Save**. Select a saved setup and choose **Load** to use it again. Browser saves are local to this site and browser profile. Replacing or removing one asks for confirmation.

- **Download JSON** saves the full setup, including both sheet inputs, style order, garment expression, typed influences and every diffusion layer, strength and lock. Keep a JSON backup before clearing browser data or switching devices.
- **Download TXT** saves exactly the text in the prompt box, ready for your image generator.
- **Import TXT / JSON** or **Paste a prompt** to select the sheet type, character or outfit brief, style mix, application mode, garment expression and active diffusion layers. For pasted text, choose **Import pasted prompt**. Diffusion opens when enabled.
- Use a complete Fashionations prompt. Imports recognize wrapped lines and alternative dash separators. Styles match by full entry or unambiguous name, even after custom text. Unrecognized or ambiguous entries go into **Additional influences**. If you shortened a description, check the preview because the app uses current catalog wording.
- TXT only restores choices expressed in the prompt. Use JSON to preserve locks, muted layers and hidden fields. Incompatible files leave the current setup unchanged.
- **Copy setup link** opens the same choices in the live app. Anyone with the link can read all typed settings, including the character name and outfit brief. For long setups, share the JSON file.

To reuse an imported outfit prompt, select **Apply this style to a character**. This carries over the brief, styles, expression and diffusion. If you already have an image of the exact outfit, choose **Use a separate outfit sheet** and attach it second.

Older character prompts and saves open with **Design a new outfit**. Switch to **Restyle existing outfit** to convert the character’s original clothes instead.

## Browser regression test

With Python, Playwright and Chromium installed, run `python tests/save_restore.py`. Set `CHROMIUM_PATH` to use an existing Chromium executable.
