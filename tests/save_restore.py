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


def check_gender(page):
    page.goto(app)
    page.reload()
    prompt = lambda: page.input_value('#promptText')
    gender = lambda: page.locator('#characterGender').get_attribute('aria-valuetext')
    options = lambda: page.locator('#genderSteps button').all_text_contents()
    choose = lambda name: page.locator('#genderSteps').get_by_role('button', name=name, exact=True).click()
    assert not page.is_visible('#genderField')
    page.select_option('#creator', 'genesis')
    assert page.is_visible('#genderField') and gender() == 'Random'
    assert options() == ['Male', 'Random', 'Female']
    assert 'Choose Male or Female.' in prompt() and 'Androgynous' not in prompt()
    assert 'pronoun' not in prompt().lower() and 'Garment expression only: Neutral.' in prompt()
    page.click('#species summary')
    page.select_option('#speciesMode', 'Manual')
    primary = page.get_by_label('Primary species', exact=True)
    for human in ('Human', 'Enhanced human', 'Cursed human'):
        primary.select_option(human)
        assert 'Androgynous' not in options()
    primary.select_option('Human')
    legacy = prompt().replace('Garment expression only: Neutral.', 'Garment expression only: Androgynous.')
    legacy = legacy.replace(page.evaluate("genderPrompt(configuration())") + ' Define age, height,',
                            'Define age, gender presentation, height,').replace(page.evaluate("sheetLabels"), '')
    page.fill('#characterGender', '0')
    page.fill('#slider', '100')
    assert gender() == 'Male' and 'Character gender · Male.' in prompt()
    assert '100% toward feminine' in prompt()
    choose('Female')
    page.fill('#slider', '-100')
    primary.select_option('Elf')
    assert gender() == 'Female' and 'Character gender · Female.' in prompt()
    assert '100% toward masculine' in prompt()
    choose('Androgynous')
    page.fill('#extra', 'Copper earrings, caption: Studio 12')
    saved = prompt()
    assert 'Character gender · Androgynous.' in saved and '100% toward masculine' in saved
    assert 'Male' not in saved and 'Female' not in saved and 'caption: Studio 12' in saved
    backup = download(page, '#downloadJson')
    text = download(page, '#downloadTxt')
    for data, name in ((backup, 'setup.json'), (text, 'setup.txt')):
        primary.select_option('Human')
        assert gender() == 'Random' and 'Androgynous' not in prompt()
        upload(page, data, name)
        assert gender() == 'Androgynous' and prompt() == saved
    upload(page, legacy.encode(), 'old.txt')
    assert gender() == 'Random' and 'Androgynous' not in prompt()
    assert page.input_value('#slider') == '0'
    invalid = page.evaluate('configuration()')
    invalid['gender'] = 'Androgynous'
    upload(page, json.dumps(invalid).encode())
    assert 'unchanged' in page.inner_text('#projectStatus') and gender() == 'Random'
    page.select_option('#speciesMode', 'Hybrid')
    assert 'Androgynous' not in options()
    secondary = page.get_by_label('Secondary weight', exact=True)
    secondary.fill('40')
    assert 'Choose Male, Female or Androgynous.' in prompt()
    choose('Androgynous')
    secondary.fill('0')
    assert gender() == 'Random' and 'Androgynous' not in options()
    page.select_option('#speciesMode', 'Original Species')
    choose('Androgynous')
    page.select_option('#creator', 'lock')
    assert not page.is_visible('#genderField') and 'Character gender' not in prompt()
    page.select_option('#sheet', 'outfit')
    assert not page.is_visible('#genderField') and 'Character gender' not in prompt()


def check(browser):
    page = browser.new_page()
    page.set_default_timeout(15000)
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(app)
    cfg = lambda: page.evaluate('configuration()')
    prompt = lambda: page.input_value('#promptText')
    lock = 'Lock the character’s appearance to the supplied character sheet.'
    assert '@image1' in prompt() and '@image2' not in prompt()
    assert lock in prompt() and 'Character Genesis' in prompt() and 'ask for it' not in prompt()
    assert page.input_value('#creator') == 'auto'
    page.select_option('#creator','lock')
    assert 'outfit created by this prompt in every view' in prompt()
    assert 'Character Genesis' not in prompt() and not page.is_visible('#species')
    page.select_option('#creator','auto')
    page.select_option('#sheet','outfit')
    assert '@image' not in prompt()
    assert lock not in prompt() and 'Create a new character sheet' not in prompt()
    page.select_option('#sheet','character')
    assert lock in prompt()
    assert page.locator('select#addStyle optgroup option').count() == 305
    assert page.locator('#addStyle option', has_text='Goth Glam').count() == 1
    assert not page.is_visible('#filters')
    page.click('#filterStyles')
    page.select_option('#group', 'Horror')
    page.fill('#q', 'Biomechanical Horror')
    page.select_option('#addStyle', label='Biomechanical Horror')
    assert page.locator('#picked button').count() == 1
    page.fill('#q', 'not a valid search 241')
    assert page.is_disabled('#addStyle')
    page.click('#filterStyles')
    page.locator('#picked button').first.click()
    assert not cfg()['styles']
    for name in ['Persian miniature', 'Retro 1960s anime', 'Biomechanical Horror', 'Extreme chiaroscuro']:
        page.select_option('#addStyle', label=name)
    page.click('#randomize')
    assert len(set(cfg()['styles'])) == 4
    page.locator('#picked input[type=range]').first.fill('37')
    page.locator('#picked input[type=checkbox]').nth(1).check()
    original = cfg()
    page.click('#randomize')
    mixed = cfg()
    assert mixed['styleLevels'] == original['styleLevels'] and '[37%]' in prompt()
    assert mixed['styles'][1] == original['styles'][1]
    assert len(set(mixed['styles']) & set(original['styles'])) == 1
    page.uncheck('#keepIntensity')
    page.fill('#low', '61')
    page.fill('#high', '61')
    page.fill('#rollCount', '6')
    page.click('#randomize')
    assert [l['strength'] for l in cfg()['styleLevels']] == [61,100,61,61,61,61]
    assert cfg()['styles'][1] == original['styles'][1]
    page.locator('#picked input[type=range]').first.fill('0')
    assert '[0%]' not in prompt()
    assert page.evaluate('parsePrompt(promptText.value).styles.length') == 5
    page.check('#keepIntensity')
    page.click('#clear')

    # Use in-memory PNG fixtures from the layout guide, without network access.
    page.select_option('#sheet','outfit')
    page.fill('#brief', 'Midnight coat')
    page.select_option('#addStyle', label='Persian miniature')
    sheet = download(page, '#downloadTxt')
    page.click('#templatePanel summary')
    png = download(page, '#save')
    page.click('#templatePanel summary')
    def attach(role, data=png):
        page.set_input_files('#'+role+'File', dict(name='private.png',mimeType='image/png',buffer=data))
        if data == png:
            page.wait_for_selector('#'+role+'Ref img')
    attach('character')
    assert page.input_value('#layout') == 'full' and page.input_value('#sheet') == 'character'
    assert page.input_value('#wardrobe') == 'new' and 'Midnight coat' in prompt()
    assert 'Persian miniature' in prompt() and 'Create a new character sheet' in prompt()
    assert 'A blank layout guide defines composition only' in prompt() and 'ask for it' not in prompt()
    assert page.is_visible('#templatePanel')
    page.evaluate('''() => {
      Object.defineProperty(navigator,'clipboard',{configurable:true,value:{write: async items=>{
        const blob=await items[0].getType('image/png')
        window.copiedImage=blob.size
      }}})
    }''')
    page.get_by_role('button', name='Copy character image').click()
    page.wait_for_function('window.copiedImage>0')
    attach('character', b'bad')
    page.wait_for_selector('#refStatus.error')
    assert page.is_visible('#characterRef img')
    attach('outfit')
    assert page.input_value('#wardrobe') == 'second' and 'character sheet first and the outfit sheet second' in prompt()
    assert '@image1' in prompt() and '@image2' in prompt()
    page.check('#combine')
    assert '@image1' in prompt() and '@image2' not in prompt()
    assert 'single combined reference' in prompt()
    board = download(page, '#saveBoard')
    assert board.startswith(b'\x89PNG') and int.from_bytes(board[16:20], 'big') == 1680
    assert int.from_bytes(board[20:24], 'big') == 2*(945+84)
    saved = download(page, '#downloadJson')
    assert json.loads(saved)['combined'] and b'private.png' not in saved and b'blob:' not in saved
    combined = prompt()
    for width in [320, 375, 801, 1024, 1440]:
        page.set_viewport_size(dict(width=width,height=800))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
    page.get_by_role('button', name='Remove outfit sheet').click()
    assert page.is_disabled('#saveBoard')
    upload(page, saved)
    assert prompt() == combined and not page.locator('.reference img').count()
    upload(page, combined.encode(), 'combined.txt')
    assert page.is_checked('#combine') and prompt() == combined
    upload(page, sheet, 'outfit.txt')
    assert page.input_value('#sheet') == 'outfit'
    page.reload()
    page.fill('#person', 'Aislynn')
    page.select_option('#sheet', 'outfit')
    page.fill('#brief', 'Velvet Alibi')
    page.fill('#extra', 'Gilded roses / silver vines 🌹')
    page.fill('#slider', '-100')
    page.click('#randomize')
    next_id = page.locator('#addStyle optgroup option:enabled').first.get_attribute('value')
    page.select_option('#addStyle', next_id)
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
    assert sorted(page.locator('#addStyle optgroup option:disabled').all_text_contents()) == sorted(names)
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
    assert page.locator('#addStyle optgroup option:disabled').count() == 3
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
    assert 'outfit created by this prompt in AFTER' in prompt()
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
        if(!text.includes('Create a new character sheet') || !text.includes('Lock the character’s appearance'))throw Error('Missing character lock')
        if(!text.includes('@image1') || text.includes('@image2')!==(wardrobe==='second'))throw Error('Incorrect reference order')
        const old=text.replace(characterLock(layout==='pair',wardrobe,false),'')
        if(formatPrompt(parsePrompt(old))!==text)throw Error('Legacy character prompt did not upgrade')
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
    # Exercise the public controls with a hybrid and two independent routes.
    page.goto(app)
    page.reload()
    page.select_option('#creator','genesis')
    assert page.input_value('#wardrobe') == 'new'
    assert '@image' not in prompt() and 'the attached character' not in prompt()
    page.click('#species summary')
    free = cfg()['species']['traits']
    page.select_option('#speciesMode','Manual')
    assert page.is_checked('#strictSpecies')
    assert cfg()['species']['traits'] == [100,0,0,0,0,0]
    assert page.locator('#speciesValues input[type=range]:disabled').count() == 6
    assert 'ordinary human anatomy only' in prompt()
    assert 'Adult proportions' not in prompt()
    assert page.input_value('#characterAge') == 'auto'
    assert not page.is_visible('#proportions') and 'Character age ·' not in prompt()
    page.select_option('#characterAge','adult')
    assert 'Character age · Adult (18+)' in prompt() and page.is_visible('#proportions')
    page.click('#proportions summary')
    assert page.is_disabled('#bustSize') and page.is_disabled('#buttSize')
    page.check('#bustOn')
    page.fill('#bustSize','0')
    assert 'Bust size 0%' in prompt() and 'Butt size' not in prompt()
    page.check('#buttOn')
    page.fill('#buttSize','100')
    assert 'Bust size 0%, Butt size 100%' in prompt()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    strict_setup, strict_prompt = cfg(), prompt()
    for age in ('auto','child','teen'):
        page.select_option('#characterAge',age)
        assert not page.is_visible('#proportions') and cfg()['sizes']=={}
        assert 'Adult proportions' not in prompt() and 'Bust size' not in prompt() and 'Butt size' not in prompt()
        assert page.evaluate('parsePrompt(promptText.value).age') == age
        assert page.evaluate('formatPrompt(parsePrompt(promptText.value))') == prompt()
        if age!='auto':
            assert 'fully clothed' in prompt()
        page.select_option('#characterAge','adult')
        assert cfg()['sizes']=={} and 'Adult proportions' not in prompt()
        assert all(page.input_value('#'+k+'Size')=='50' and not page.is_checked('#'+k+'On') for k in ('bust','butt'))
        page.evaluate('c=>restore(c)',strict_setup)
    for age in ('mature','elderly','adult'):
        page.select_option('#characterAge',age)
        assert page.is_visible('#proportions') and cfg()['sizes']==strict_setup['sizes']
        assert page.evaluate('parsePrompt(promptText.value).age') == age
        assert page.evaluate('formatPrompt(parsePrompt(promptText.value))') == prompt()
    for age in ('teen','child','auto',None):
        stale = dict(strict_setup, age=age)
        if age is None:
            del stale['age']
        assert 'Adult proportions' not in page.evaluate('c=>formatPrompt(c)',stale)
        upload(page,json.dumps(stale).encode())
        assert 'cleared' in page.inner_text('#projectStatus')
        assert not page.is_visible('#proportions') and cfg()['sizes']=={}
        assert 'Adult proportions' not in prompt() and cfg()['age']==(age or 'auto')
    upload(page,json.dumps(dict(strict_setup,age='unknown')).encode())
    assert 'unchanged' in page.inner_text('#projectStatus') and cfg()['sizes']=={}
    legacy_line = ('Adult proportions · Bust size 50%. Create an adult. Use independent size scales relative to the build, '
                   'from 0% (smallest) through 50% (average) to 100% (largest) within natural anatomy. '
                   'Keep these proportions consistent under clothing in every view.')
    old_prompt = prompt().replace('Create a new character sheet using',legacy_line+'\nCreate a new character sheet using')
    upload(page,old_prompt.encode(),'legacy.txt')
    assert 'cleared' in page.inner_text('#projectStatus') and cfg()['sizes']=={} and cfg()['age']=='auto'
    assert 'Adult proportions' not in prompt() and page.is_checked('#strictSpecies')
    page.select_option('#characterAge','teen')
    teen = prompt()
    size_line = next(line for line in strict_prompt.splitlines() if line.startswith('Adult proportions'))
    modified = teen.replace('Create a new character sheet using',size_line+'\nCreate a new character sheet using')
    upload(page,modified.encode(),'invalid.txt')
    assert 'unchanged' in page.inner_text('#projectStatus') and prompt()==teen
    page.click('#randomize')
    assert cfg()['age']=='teen' and cfg()['sizes']=={} and 'Adult proportions' not in prompt()
    page.select_option('#characterAge','adult')
    page.click('#randomize')
    assert cfg()['sizes']=={} and 'Adult proportions' not in prompt()
    page.evaluate('c=>restore(c)',strict_setup)
    page.click('#proportions summary')
    for mode in ['lock','auto']:
        page.select_option('#creator',mode)
        assert not page.is_visible('#proportions') and 'Adult proportions' not in prompt()
        assert not page.is_visible('#ageField') and 'Character age ·' not in prompt() and cfg()['sizes']=={}
    page.select_option('#creator','genesis')
    page.select_option('#sheet','outfit')
    assert 'Adult proportions' not in prompt() and 'Strict species' not in prompt()
    assert not page.is_visible('#ageField') and cfg()['sizes']=={}
    page.select_option('#sheet','character')
    assert prompt() == strict_prompt
    page.uncheck('#bustOn')
    assert 'Butt size 100%' in prompt() and 'Bust size' not in prompt()
    page.uncheck('#strictSpecies')
    assert cfg()['species']['traits'] == free
    page.get_by_label('Transformation intensity', exact=True).fill('37')
    custom = prompt()
    assert 'Strict species' not in custom
    upload(page, strict_prompt.encode(), 'strict.txt')
    assert page.is_checked('#strictSpecies') and prompt() == strict_prompt
    assert page.input_value('#bustSize') == '0' and page.input_value('#buttSize') == '100'
    upload(page, custom.encode(), 'custom.txt')
    assert not page.is_checked('#strictSpecies') and prompt() == custom
    upload(page, json.dumps(strict_setup).encode())
    assert cfg() == strict_setup
    invalid = dict(strict_setup, sizes={'bust':101})
    upload(page, json.dumps(invalid).encode())
    assert 'unchanged' in page.inner_text('#projectStatus') and cfg() == strict_setup
    page.evaluate('''()=>{
      for(const name of speciesNames){
        const pick=document.querySelector('#speciesValues select')
        pick.value=name
        pick.dispatchEvent(new Event('change'))
        const ranges=[...document.querySelectorAll('#speciesValues input[type=range]')]
        if(ranges.length!==6||ranges.slice(1).some(r=>!r.disabled||r.value!=='0'))throw Error(name)
        const text=promptText.value
        if(!text.includes('Manual · '+name+'.')||formatPrompt(parsePrompt(text))!==text)throw Error(name)
      }
    }''')
    page.get_by_label('Primary species', exact=True).select_option('Cursed human')
    page.get_by_label('Humanoid resemblance', exact=True).fill('83')
    assert cfg()['species']['traits'] == [83,0,0,0,0,0]
    page.get_by_label('Primary species', exact=True).select_option('Human')
    assert cfg()['species']['traits'] == [100,0,0,0,0,0]
    # Cycling all primaries also swaps the inactive hybrid slots.
    page.evaluate('c=>restore(c)', strict_setup)
    page.uncheck('#bustOn')
    page.uncheck('#buttOn')
    page.click('#proportions summary')
    page.select_option('#speciesMode','Hybrid')
    assert cfg()['species']['traits'] == free and 'Adult proportions' not in prompt()
    page.get_by_label('Primary species', exact=True).select_option('Dragonkin')
    page.get_by_label('Secondary weight', exact=True).fill('81')
    page.get_by_label('Transformation intensity', exact=True).fill('47')
    page.select_option('#addStyle',label='Gothic Revival')
    page.select_option('#addStyle',label='Orphism')
    page.click('#routing > summary')
    page.locator('#routes summary').first.click()
    page.locator('#routes details').first.get_by_text('Anatomy and morphology').click()
    page.locator('#routes summary').nth(1).click()
    page.locator('#routes details').nth(1).get_by_text('Illustration and rendering').click()
    page.locator('#picked input[type=range]').first.fill('89')
    result=prompt()
    assert 'Dragonkin 100% + Fae 81% + Avian 0%' in result
    assert 'Transformation intensity 47%' in result
    assert '[89%] (Targets: Anatomy and morphology) Gothic Revival' in result
    assert '(Targets: Illustration and rendering) Orphism' in result
    assert 'wrought iron' in result and 'full vocabulary' in result
    assert page.evaluate('formatPrompt(parsePrompt(promptText.value))') == result
    for width in (320,375,801,1024):
        page.set_viewport_size(dict(width=width,height=800))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
    backup=cfg()
    page.select_option('#sheet','outfit')
    assert 'Targets:' not in prompt() and 'Dragonkin' not in prompt()
    assert not page.is_visible('#species') and 'full vocabulary' in prompt()
    page.select_option('#sheet','character')
    page.select_option('#creator','lock')
    assert 'Species ·' not in prompt() and lock in prompt() and 'Targets:' not in prompt()
    page.evaluate('c=>restore(c)', backup)
    assert cfg()==backup and prompt()==result
    page.click('#randomize')
    assert cfg()['styleLevels']==backup['styleLevels']
    page.evaluate('''()=>{
      for(const creator of ['auto','genesis'])for(const layout of ['full','turn','pair'])
      for(const wardrobe of ['new','second','current'])for(const mode of modes)
      for(const kind of speciesModes){
        if(creator==='genesis'&&wardrobe==='current')continue
        const c={...configuration(),creator,layout,wardrobe,mode}
        c.species.mode=kind
        c.diffusion.enabled=true
        const txt=formatPrompt(c), restored=parsePrompt(txt)
        if(formatPrompt(restored)!==txt)throw Error('Genesis round trip failed '+[creator,kind,layout,wardrobe,mode])
      }
    }''')
    # Era controls work independently from style targets, diffusion and identity.
    page.set_viewport_size(dict(width=320,height=800))
    before=prompt()
    page.click('#eraPanel summary')
    assert not page.is_visible('#yearRow') and not page.is_visible('#eraLevel')
    page.fill('#mechStrength','23')
    assert 'Mech · 23%' in prompt() and 'Era · ' not in prompt()
    assert page.evaluate('formatPrompt(parsePrompt(promptText.value))') == prompt()
    page.select_option('#eraPeriod','year')
    page.fill('#eraYear','1937')
    page.fill('#eraStrength','84')
    page.fill('#mechStrength','95')
    assert 'Era · 1937 at 84%' in prompt() and 'powered suit' in prompt()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    mixed=cfg()
    page.click('#rollEra')
    assert cfg()['era']['period'] not in ('year','off')
    assert cfg()['era']['mech']==95 and cfg()['era']['strength']==84
    page.click('#resetEra')
    assert prompt()==before
    page.evaluate('c=>restore(c)', mixed)
    assert cfg()==mixed and page.input_value('#eraYear')=='1937'
    page.click('#randomize')
    assert cfg()['era']==mixed['era']
    page.select_option('#sheet','outfit')
    assert 'Era · 1937' in prompt() and 'Character Genesis' not in prompt()
    page.evaluate('''()=>{
      for(const period of ['off','year',...periods])
      for(const year of period==='year'?[1900,2026,2027,3100]:[2026])
      for(const mech of [0,52,90])
      for(const sheet of ['outfit','character']){
        const c={...configuration(),sheet,layout:'pair',wardrobe:'second',era:{period,year,strength:77,mech}}
        c.diffusion.enabled=true
        const txt=formatPrompt(c)
        if(formatPrompt(parsePrompt(txt))!==txt)throw Error('Era round trip '+period)
        if(sheet==='character'&&(period!=='off'||mech)&&!txt.includes('only in AFTER'))throw Error('Before modified')
      }
      const c=configuration()
      delete c.era
      restore(c)
      if(eraPrompt(configuration()))throw Error('Legacy setup gained an era')
    }''')
    invalid=cfg()
    invalid['era']['year']=1899
    upload(page,json.dumps(invalid).encode())
    assert 'unchanged' in page.inner_text('#projectStatus') and cfg()['era']['year']==2026
    check_gender(page)
    assert not errors, errors
    print('Era, mech, Genesis, gender, species, routing, dropdown, uploads, PNG, reference tags, appearance lock, save, reload, TXT, JSON, links and mobile layout passed.')


if __name__ == '__main__':
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        check(browser)
        browser.close()
