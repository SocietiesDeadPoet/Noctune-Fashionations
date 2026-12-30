# Noctune Fashionations

*Turn your fascinations into fashionations.*

A browser-based fashion prompt builder and companion to [Narrative Hallucinations](https://github.com/SocietiesDeadPoet/Narrative-Hallucinations).

[![Fashionations Alpha. The Blightworn Wanderer and The Living Manuscript Attendant shown side by side with garment details and color palettes.](assets/fashionations-alpha.png)](https://societiesdeadpoet.github.io/Noctune-Fashionations/)

[Open Fashionations Alpha](https://societiesdeadpoet.github.io/Noctune-Fashionations/) or download `index.html` and open it in a browser. No installation or API key is required. The app builds prompts locally. You supply the prompt to your preferred image generator.

1. Choose **Character sheet** to style an existing character or **Outfit only** to show the clothes on their own.
2. Choose from the **Add style** dropdown to mix any of the 304 styles. Use **Filter** to search descriptions or narrow the list by category. Close **Filter** to show all styles again. Select a style below the dropdown to remove it. Randomize starts with three styles and keeps larger selections at their current size. Choose whether they affect clothing, illustration, or both.
3. Adjust garment expression and optionally blend visual diffusion layers. Lock layers to keep them during randomization.
4. Copy your prompt. Attach the original character reference for character sheets. Download the optional PNG layout guide under **Sheet template**.

## Keep a character and change the outfit

Choose **Character sheet**. The prompt automatically locks the character’s appearance to your reference and requests a new sheet showing the finished outfit. In **Before & after**, only the after panel wears the new outfit. **Outfit only** stays free of characters.

1. Select **Design a new outfit** and enter an outfit brief, **Restyle existing outfit** to reinterpret the original clothes, or **Use a separate outfit sheet** for a specific design.
2. Copy the prompt and attach your character sheet first as `@image1` in your image generator. Attach a separate outfit sheet as `@image2` only if you selected that source. The generator needs the reference images to see the character and garments.
3. Optional local uploads accept PNG, JPEG and WebP. **Copy** next to a preview copies the image in supported browsers. For generators that handle one image better, upload both sheets here, check **One combined reference**, then choose **Download reference PNG**. Attach that single PNG as `@image1` with the updated prompt. The top sheet supplies identity and the bottom sheet supplies clothing.
4. Uploading a character sheet from **Outfit only** carries over the outfit brief and styles. Previews stay in the open tab. Reloading, importing or loading a setup clears them. Images are excluded from saved settings and links.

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
