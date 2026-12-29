"""Run with Python and Playwright Chromium installed. No network access required."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

app = (Path(__file__).resolve().parents[1] / 'index.html').as_uri()


def download(page, button):
    with page.expect_download() as event:
        page.click(button)
    return event.value.path().read_bytes()


def upload(page, data, name='setup.json'):
    with page.expect_file_chooser() as event:
        page.click('#importSetup')
    event.value.set_files({'name': name, 'mimeType': 'text/plain', 'buffer': data})
    page.wait_for_function("!document.getElementById('importSetup').disabled")


def check(browser):
    page = browser.new_page()
    page.set_default_timeout(5000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(app)
    cfg = lambda: page.evaluate('configuration()')
    prompt = lambda: page.input_value('#promptText')
    page.fill('#person', 'Aislynn')
    page.select_option('#sheet', 'outfit')
    page.fill('#brief', 'Velvet Alibi')
    page.fill('#extra', 'Gilded roses / silver vines 🌹')
    page.fill('#slider', '-100')
    page.click('#randomize')
    page.click('#addStyle')
    page.locator('#grid button[aria-pressed=false]').first.click()
    page.click('#fx summary')
    page.check('#fxOn')
    page.get_by_label('Global intensity strength', exact=True).fill('85')
    page.get_by_label('Diffusion mode', exact=True).select_option('Hybrid')
    page.get_by_label('Diffusion medium', exact=True).select_option('Organic growth')
    page.get_by_label('Organic growth strength', exact=True).fill('57')
    page.get_by_label('Diffusion effect', exact=True).select_option('Particle Dispersion')
    page.get_by_label('Particle Dispersion strength', exact=True).fill('30')
    page.get_by_label('Lock Particle Dispersion', exact=True).check()
    page.get_by_label('Lock Global intensity', exact=True).check()
    page.get_by_role('button', name='Add effect', exact=True).click()
    page.get_by_label('Seamless transition strength', exact=True).fill('0')
    expected, text = cfg(), prompt()
    assert len(expected['styles']) == 4 and 'Organic growth 57%' in text
    assert 'Particle Dispersion 30%' in text and 'Seamless transition' not in text
    page.fill('#projectName', 'Look 1')
    page.click('#saveNamed')
    backup = download(page, '#downloadJson')
    txt = download(page, '#downloadTxt')
    assert json.loads(backup) == expected and txt.decode() == text
    page.reload()
    page.select_option('#saved', 'Look 1')
    page.click('#loadNamed')
    assert cfg() == expected and prompt() == text
    page.click('#clear')
    page.once('dialog', lambda d: d.dismiss())
    page.click('#saveNamed')
    page.click('#loadNamed')
    assert cfg() == expected
    page.once('dialog', lambda d: d.accept())
    page.click('#removeNamed')
    assert page.is_disabled('#saved') and cfg() == expected
    page.click('#clear')
    upload(page, txt.replace(b'\n', b'\r\n'), 'prompt.txt')
    assert prompt() == text and cfg()['styles'] == expected['styles']
    assert cfg()['diffusion']['effect'] == [dict(name='Particle Dispersion', strength=30, locked=False)]
    upload(page, backup)
    assert cfg() == expected
    if not page.is_visible('#rollFx'):
        page.click('#fx summary')
    page.click('#rollFx')
    assert cfg()['diffusion']['effect'][0] == expected['diffusion']['effect'][0]
    assert cfg()['diffusion']['strength'] == 85
    upload(page, backup)
    assert cfg() == expected
    for bad in [b'{', b'{}', b'Unrelated text', txt[:-40], b'x'*2500001,
                json.dumps(dict(expected, version=2)).encode(),
                json.dumps(dict(expected, styles=['missing'])).encode(),
                json.dumps(dict(expected, diffusion=dict(expected['diffusion'], strength=-1))).encode()]:
        upload(page, bad)
        assert 'unchanged' in page.inner_text('#projectStatus')
        assert cfg() == expected and prompt() == text
    # Verify the visible controls, not just the regenerated prompt. A style
    # with a shorter description used to hide every later style from the UI.
    names = ['Biomechanical Horror', 'Persian miniature', 'Retro 1960s anime']
    sample = page.evaluate('''names=>{
      const c=configuration()
      c.styles=names.map(name=>rows.find(r=>r.name===name).id)
      c.extra=''
      return formatPrompt(c)
    }''', names)
    page.click('#clear')
    page.select_option('#sheet', 'character')
    page.select_option('#mode', 'Illustration only')
    page.fill('#slider', '22')
    page.uncheck('#fxOn')
    page.click('#fx summary')
    shortened = sample.replace('intricate manuscript composition and ornament',
                               'intricate ornament / silver trim')
    copied = shortened.replace(' — ', ' - ').replace(' / ', ' /\n').replace('\n\n', '\n')
    upload(page, copied.encode(), 'outfit.txt')
    assert page.input_value('#sheet') == 'outfit' and page.input_value('#brief') == 'Velvet Alibi'
    assert page.input_value('#slider') == '-100'
    assert page.input_value('#mode') == 'Clothing and illustration'
    assert page.locator('#picked button').all_text_contents() == [name+' ×' for name in names]
    assert sorted(page.locator('#grid [aria-pressed=true] b').all_text_contents()) == sorted(names)
    assert page.input_value('#extra') == 'silver trim'
    assert page.is_checked('#fxOn') and page.is_visible('#fxControls')
    for kind, name, strength in [('mode', 'Hybrid', '100'), ('medium', 'Organic growth', '57'),
                                 ('effect', 'Particle Dispersion', '30')]:
        assert page.get_by_label('Diffusion '+kind, exact=True).input_value() == name
        assert page.get_by_label(name+' strength', exact=True).input_value() == strength
    assert page.get_by_label('Global intensity strength', exact=True).input_value() == '85'
    page.click('#pastePanel summary')
    page.fill('#pasteText', sample)
    page.click('#applyText')
    assert prompt() == sample and page.input_value('#extra') == ''
    assert page.locator('#grid [aria-pressed=true]').count() == 3
    upload(page, sample.replace('Hybrid 100%', 'Hybrid 101%').encode(), 'bad.txt')
    assert prompt() == sample and 'unchanged' in page.inner_text('#projectStatus')
    character = page.evaluate('''()=>{
      const c=configuration()
      c.sheet='character';c.person='Aislynn';c.mode='Clothing only';c.expression=76
      c.styles=[];c.diffusion.enabled=false
      return formatPrompt(c)
    }''')
    upload(page, character.encode(), 'character.txt')
    assert page.input_value('#person') == 'Aislynn' and page.is_visible('#identity')
    assert not page.is_checked('#fxOn') and not page.is_visible('#fxControls')
    assert page.input_value('#mode') == 'Clothing only' and page.input_value('#slider') == '76'
    assert not page.locator('#picked button').count()
    assert prompt() == character
    upload(page, backup)
    # Convert an imported style without losing its mix, brief or diffusion.
    upload(page, backup)
    page.click('#onCharacter')
    page.fill('#person', 'Preach')
    assert page.input_value('#wardrobe') == 'current'
    assert cfg()['styles'] == expected['styles'] and cfg()['diffusion'] == expected['diffusion']
    assert 'Attach your preferred character sheet' in prompt()
    assert 'Restyle the existing outfit.' in prompt() and 'Invent an original outfit.' not in prompt()
    assert 'Show only garments' not in prompt() and 'Velvet Alibi' in prompt()
    page.fill('#person', 'DaMadHattah')
    page.fill('#brief', 'The Blightworn Wanderer')
    page.select_option('#wardrobe', 'second')
    page.select_option('#layout', 'turn')
    assert 'character sheet first and the outfit sheet second' in prompt()
    assert 'signature mask' in prompt() and 'Portrait and turnaround' in prompt()
    assert 'six color swatches' in prompt() and 'eight color swatches' not in prompt()
    page.click('aside > details summary')
    turn_guide = download(page, '#save')
    page.select_option('#layout', 'pair')
    pair_guide = download(page, '#save')
    assert turn_guide != pair_guide
    assert 'BEFORE' in prompt() and 'in the AFTER panel only' in prompt()
    assert 'same character exactly once per panel' in prompt()
    pair_data = cfg()
    pair_txt = download(page, '#downloadTxt')
    pair_json = download(page, '#downloadJson')
    page.select_option('#sheet', 'outfit')
    assert 'BEFORE' not in prompt() and 'signature mask' not in prompt()
    assert 'Show only garments' in prompt()
    assert not page.is_visible('#wardrobe') and not page.is_visible('#layout')
    upload(page, pair_txt, 'pair.txt')
    assert page.input_value('#layout') == 'pair' and page.input_value('#wardrobe') == 'second'
    assert prompt().encode() == pair_txt
    upload(page, pair_json)
    assert cfg() == pair_data
    legacy = dict(pair_data)
    del legacy['wardrobe'], legacy['layout']
    upload(page, json.dumps(legacy).encode())
    assert page.input_value('#wardrobe') == 'new' and page.input_value('#layout') == 'full'
    assert 'Invent an original outfit.' in prompt()
    for k in ['layout', 'wardrobe']:
        before = cfg()
        upload(page, json.dumps({**pair_data, k: 'invalid'}).encode())
        assert cfg() == before and 'unchanged' in page.inner_text('#projectStatus')
    page.evaluate('''() => {
      for(const wardrobe of ['current','second','new'])for(const layout of ['full','turn','pair'])
      for(const mode of modes)for(const enabled of [true,false]){
        const c={...configuration(),wardrobe,layout,mode}
        c.diffusion.enabled=enabled
        const text=formatPrompt(c), parsed=parsePrompt(text)
        if(parsed.wardrobe!==wardrobe||parsed.layout!==layout||parsed.mode!==mode||
           formatPrompt(parsed)!==text)throw Error('Conversion did not round-trip')
      }
    }''')
    upload(page, pair_json)
    expected = pair_data
    page.evaluate("Object.defineProperty(navigator,'clipboard',{value:{writeText:t=>window.copied=t}})")
    page.click('#shareSetup')
    link = page.evaluate('window.copied')
    assert link.startswith('https://societiesdeadpoet.github.io/Noctune-Fashionations/#setup=')
    page.goto(app+'#'+link.split('#')[1])
    page.wait_for_function("document.getElementById('projectStatus').textContent.includes('Shared setup loaded')")
    assert cfg() == expected
    page.evaluate('''() => {
      for(const sheet of ['outfit','character'])for(const mode of modes)
      for(const expression of [-100,0,100])for(const count of [0,rows.length]){
        const c={...configuration(),sheet,mode,expression,extra:'',brief:'',person:'',
                 styles:rows.slice(0,count).map(r=>r.id)}
        c.diffusion.enabled=!!count
        for(const [k,values] of Object.entries(fxOptions))c.diffusion[k]=values.map(layer)
        const text=formatPrompt(c),result=parsePrompt(text)
        if(formatPrompt(result)!==text||result.styles.length!==count)throw Error('TXT mismatch')
      }
    }''')
    page.set_viewport_size({'width': 360, 'height': 780})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors, errors
    print('Save, reload, TXT, JSON, locks, rejected imports, links and mobile layout passed.')


if __name__ == '__main__':
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        check(browser)
        browser.close()
