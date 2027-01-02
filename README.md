# Noctune Fashionations

*Turn your fascinations into fashionations.*

A browser-based fashion prompt builder and companion to [Narrative Hallucinations](https://github.com/SocietiesDeadPoet/Narrative-Hallucinations).

[![Fashionations Alpha. The Blightworn Wanderer and The Living Manuscript Attendant shown side by side with garment details and color palettes.](assets/fashionations-alpha.png)](https://societiesdeadpoet.github.io/Noctune-Fashionations/)

[Open Fashionations Alpha](https://societiesdeadpoet.github.io/Noctune-Fashionations/) or download `index.html` and open it in a browser. No installation or API key is required. The app builds prompts locally. You supply the prompt to your preferred image generator.

1. Choose **Character sheet** or **Outfit only**. Outfit sheets exclude all wearers, species instructions and character targets.
2. Select any of the 305 styles and set its independent intensity. Zero mutes a style. Select its name to remove it. **Randomize** replaces unlocked styles, keeping each slot’s intensity and targets. Turn off **Keep intensity** to randomize strengths within the chosen range.
3. Adjust garment expression and optional diffusion layers. Lock individual layers to keep their settings during randomization.
4. Copy the prompt to your image generator. The optional PNG under **Sheet template** controls composition only.

## Noir

Open **Noir** and enable it for character or outfit-only sheets. It starts off. **Partial** adapts selected pieces. **Full** rebuilds the silhouette and all garments in 1920–1933 fashion while preserving identity, equipment and signature motifs. A supplied outfit becomes the starting design. If the sheet says not to change the clothing, Noir wardrobe won’t change it. A lock on one item protects only that item. A picture or description alone doesn’t lock clothing. Noir authorizes these changes independently of the art style targets, including Illustration only. With Era active, noir governs the cut of translated pieces and the selected era guides compatible materials and details.

Choose automatic tailoring or pick Streetwear of the era, Evening formal, Working clothes, Jazz club, High society, Travel wear or Sporting attire. Set lighting separately. **Random** draws a named choice for either menu. **Reroll random picks** changes only those choices. Saved setups and prompt imports keep the results. Use strict monochrome or retain a single reference-derived or selected hue. In Before and after, both panels share lighting and only AFTER receives the wardrobe and palette changes. Reset noir leaves the rest of the setup intact.

## Choose an era or mech treatment

Open **Era & mech** to select a decade from the 1900s through 2020–2026, enter an exact year from 1900 to 9999, or choose near, far or distant future. The era slider sets the influence of that period on the wardrobe. The dice button changes the period while keeping both intensities. Style randomization leaves these settings alone.

**Mech intensity** works on its own or alongside any era. Low settings introduce mechanical hardware, medium settings add articulated panels, and high settings suggest a wearable powered suit. Try 1937 at 85% with mech at 40% for period tailoring with mechanical joints. In **Before & after**, these cues apply to the after panel only. **Reset** clears just the era and mech controls.

## Create a character

**Auto** uses a supplied character sheet for identity. Without one, it generates a character. If you attach images only in the image generator, the Auto prompt tells it how to choose. Upload character references in the character slot and outfit references in the outfit slot. Attach a blank guide separately in the generator.

**Character Genesis** invents a new identity. Enter an optional name, then open **Species**. Choose Auto, Manual, Hybrid or Original Species. Hybrid supports three ancestries with independent weights. Zero disables a trait or ancestry.

**Character gender** starts on **Random**. Choose **Male** or **Female**, or choose **Androgynous** as a standalone option for a nonhuman species, Original Species or a hybrid with multiple active ancestries. Auto species and the Human group use Male and Female. If a species change removes the selected option, the slider returns to Random. **Garment expression** stays independent and runs from Masculine through Neutral to Feminine. Older saves open with Random and keep their clothing settings.

**Manual** starts with **Strict species** on. Human locks humanoid resemblance at 100%. Other species let you adjust resemblance. Strict locks anatomical divergence, supernatural manifestation, transformation, biological ornamentation and species influence on clothing at 0% for every species. The selected species keeps its defining anatomy. Turn Strict off to restore your adjustable values. Older Manual setups and prompts retain their custom settings.

In **Character Genesis**, **Character age** starts on **Automatic**. Choose **Adult (18+)**, **Mature adult** or **Elderly** to reveal **Body proportions** below Species. Check **Bust size** or **Butt size** to adjust garment fit independently. Both start off. Sizes run from 0 (smallest) through 50 (average) to 100 (largest) relative to the build. Randomize leaves age and size choices alone.

Switching to **Automatic**, **Child** or **Teen** clears both sizes and removes their instructions from the prompt. Child and Teen prompts request fully clothed, age-appropriate depictions in every panel. Auto character mode, Reference Lock and Outfit only omit these settings. Saved setups, setup links and imports follow the same age rules. Older setups without a selected age open on Automatic with both sizes cleared. These controls govern the instructions the app generates. They cannot police free text or changes made after copying a prompt.

Choose **Default targets** for the whole mix. Under **Style targets**, open a style and check the domains it should affect. For example, try Orphism for rendering and Gothic Revival for clothing. Clear all boxes for that style to restore the default. The prompt asks for variety between generations and consistent choices within each sheet.

Save the generated image and attach it with **Reference Lock** to reuse the character. Settings and text prompts alone cannot preserve a generated face. In Genesis, a separate outfit sheet supplies clothing only. Before & after uses a simple starting outfit if there is no original.

## Keep a character and change the outfit

Choose **Character sheet** and **Reference Lock**. The prompt locks the character’s appearance to your reference and requests a new sheet showing the finished outfit. In **Before & after**, only the after panel wears the new outfit. **Outfit only** stays free of characters.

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

- **Download JSON** saves the full setup, including character mode, species, targets, intensities, locks, both sheet inputs, style order, garment expression, typed influences and every diffusion layer, strength and lock. Keep a JSON backup before clearing browser data or switching devices.
- **Download TXT** saves exactly the text in the prompt box, ready for your image generator.
- **Import TXT / JSON** or **Paste a prompt** to select the sheet type, character or outfit brief, style mix, application mode, garment expression and active diffusion layers. For pasted text, choose **Import pasted prompt**. Diffusion opens when enabled.
- Use a complete Fashionations prompt. Imports recognize wrapped lines and alternative dash separators. Styles match by full entry or unambiguous name, even after custom text. Unrecognized or ambiguous entries go into **Additional influences**. If you shortened a description, check the preview because the app uses current catalog wording.
- TXT only restores choices expressed in the prompt. Use JSON to preserve locks, muted layers and hidden fields. Incompatible files leave the current setup unchanged.
- **Copy setup link** opens the same choices in the live app. Anyone with the link can read all typed settings, including the character name and outfit brief. For long setups, share the JSON file.

To reuse an imported outfit prompt, select **Apply this style to a character**. This carries over the brief, styles, expression and diffusion. If you already have an image of the exact outfit, choose **Use a separate outfit sheet** and attach it second.

Older character prompts and saves open with **Design a new outfit**. Switch to **Restyle existing outfit** to convert the character’s original clothes instead.

## Browser regression test

With Python, Playwright and Chromium installed, run `python tests/save_restore.py`. Set `CHROMIUM_PATH` to use an existing Chromium executable.
