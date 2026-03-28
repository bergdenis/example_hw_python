from selene import browser, be, have

browser.open('https://duckduckgo.com/')
browser.element('[name="q"]').should(be.blank).type('Selene').press_enter()
browser.element('#web_content_wrapper').should(have.text('Selene'))
