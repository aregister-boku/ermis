"""ERM-086: shared local and hosted staging checks; synthetic data only."""
from playwright.sync_api import expect

def check_greek_translation(page):
    page.get_by_role("button",name="Home",exact=True).click()
    greeting=page.locator(".home-greeting .tr-word")
    expect(greeting).to_have_count(4)
    expect(page.locator(".home-greeting-meaning .tr-word")).to_have_count(0)
    expect(page.locator(".chapter-english [lang=en] .tr-word")).to_have_count(0)
    compact=page.locator("#learningTopics > .row button").count()>0
    expect(page.locator(".chapter-english .tr-word")).to_have_count(0 if compact else 2)
    first=greeting.first
    expect(first).to_have_attribute("lang","el")
    expect(first).to_have_attribute("tabindex","0")
    tip=page.locator("#tr-tooltip")
    first.focus()
    expect(tip).to_be_visible()
    expect(tip).to_contain_text("hello")
    expect(tip).to_contain_text("Pronunciation (approx.): yah")
    expect(first).to_have_attribute("aria-describedby","tr-tooltip")
    page.keyboard.press("Escape")
    expect(tip).to_be_hidden()
    first.press("Enter")
    expect(tip).to_be_visible()
    page.keyboard.press("Escape")
    first.click()
    expect(tip).to_be_visible()
    page.get_by_role("button",name="Lessons",exact=True).click()
    expect(tip).to_be_hidden()
    if "/staging/independent/" in page.url:
        expect(page.locator("#sharedLessons")).to_be_hidden()
        expect(page.locator("#sharedLessons")).to_be_empty()
    else:
        expect(page.locator("#sharedLessons")).to_contain_text("No class recaps have been published yet.")
    expect(page.locator("#sharedLessons .tr-word")).to_have_count(0)
    if compact:
        page.locator("#learningTopics article summary").first.click()
        word=page.locator("#learningTopics .lesson-guide .tr-word").first
        # Scrolling dismisses tooltips. Finish positioning before keyboard activation.
        word.evaluate("""el=>new Promise(done=>{
          el.scrollIntoView({block:"center",behavior:"instant"});
          requestAnimationFrame(()=>requestAnimationFrame(()=>done(true)));
        })""")
        expect(word).to_be_in_viewport()
        word.focus()
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        word.press("Enter")
        expect(tip).to_be_visible()
        expect(tip).to_contain_text("Pronunciation")
        page.keyboard.press("Escape")
        expect(tip).to_be_hidden()
        page.get_by_role("button",name="Search Reference").click()
        for phrase in ["Περίμενε λίγο","Ένα λεπτό.","Συγγνώμη.","Πες μου!","Για δες!","Πάμε!","Μην ανησυχείς.","Σιγά σιγά.","Άσ’ το!","Κάνε γρήγορα!"]:
            page.locator("#referenceQuery").fill(phrase)
            card=page.locator("#referenceResults .ref-card").filter(has=page.get_by_text(phrase,exact=True)).first
            expect(card.locator("h3")).to_have_text(phrase)
            expect(card.locator(".ref-pron").first).to_be_visible()
            expect(card.locator(".ref-pron").first).not_to_contain_text("not available")
        page.locator("#referenceQuery").fill("")
        page.get_by_role("button",name="Lessons",exact=True).click()
    else:
        page.get_by_text("Greetings and everyday expressions",exact=True).click()
        page.wait_for_function("document.querySelector('#learningTopics .tr-word') !== null")
        page.get_by_text("Everyday requests and reactions",exact=True).click()
        phrases=page.locator("#everydayRequests .tr-phrase")
        expect(phrases).to_have_count(10)
        expect(page.locator("#everydayRequests td:not([lang=el]) .tr-phrase, #everydayRequests td:not([lang=el]) .tr-word")).to_have_count(0)
        expect(phrases.first).to_have_text("Περίμενε λίγο")
        expect(phrases.first).to_have_attribute("lang","el")
        for i in range(10):
            phrase=phrases.nth(i)
            phrase.click()
            expect(tip).to_be_visible()
            expect(tip).to_contain_text("Pronunciation (approx.):")
            assert page.evaluate("""() => {const t=document.querySelector('#tr-tooltip');return t.textContent.endsWith('Pronunciation (approx.):')===false}""")
            page.keyboard.press("Escape")
            expect(tip).to_be_hidden()
        phrases.first.press("Enter")
        expect(tip).to_contain_text("peh-REE-meh-neh LEE-ghoh")
        page.keyboard.press("Escape")
    # A dynamic mixed-language fixture tests token boundaries, unknown words and nested controls.
    page.evaluate("""() => {
        const fixture=document.createElement('p');fixture.id='erm086-fixture';
        fixture.append('No class or Γεια, Γειa, ξξξ. ');
        const action=document.createElement('button');action.textContent='Γεια';fixture.append(action);
        // Model a published recap. Hidden empty panels skip translation decoration.
        const panel=document.querySelector('#sharedLessons');
        panel.dataset.wasHidden=String(panel.hidden);
        panel.hidden=false;
        panel.append(fixture);
    }""")
    fixture=page.locator("#erm086-fixture")
    expect(fixture.locator(".tr-word")).to_have_count(1)
    expect(fixture.locator(".tr-word")).to_have_text("Γεια")
    expect(fixture.locator("button .tr-word")).to_have_count(0)
    expect(fixture).to_have_text("No class or Γεια, Γειa, ξξξ. Γεια")
    assert page.evaluate(r"""[...document.querySelectorAll('.tr-word')].every(el=>/^[\p{Script=Greek}\p{M}]+$/u.test(el.textContent))""")
    assert page.evaluate("document.documentElement.dataset.translationEnglish")=="0"
    page.evaluate("""() => {
        document.querySelector('#erm086-fixture').remove();
        const panel=document.querySelector('#sharedLessons');
        panel.hidden=panel.dataset.wasHidden==='true';
        delete panel.dataset.wasHidden;
    }""")
    if page.locator("#moreButton").count(): page.locator("#moreButton").click()
    page.get_by_role("button",name="Stories",exact=True).click()
    story=page.locator('button[aria-describedby="story-tip-heading-title"]')
    story.press("Enter")
    expect(page.locator("#story-tip-heading-title")).to_have_text("The lost key")
    expect(page.locator("#story-tip-heading-title")).to_be_visible()
    page.keyboard.press("Escape")
    expect(page.locator("#story-tip-heading-title")).to_be_hidden()
    page.get_by_role("button",name="Home",exact=True).click()
    assert page.evaluate("S.events.length===0")
    print("PASS ERM-086: Greek-only dynamic glossary, plain English, keyboard/click, pronunciation and explicit story translation",flush=True)
