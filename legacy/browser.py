from shutil import which
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=which('chromium'))
 p=b.new_page()
 p.set_default_timeout(2000)
 p.on('pageerror',lambda e: print(e))
 p.goto("http://127.0.0.1:8000")
 print(p.locator('.hero').inner_text())
 def click(x):p.get_by_text(x,exact=True).first.click()
 def save(**fields):
  for k,v in fields.items():p.locator('form [name='+k+']').fill(v)
  click('Speichern')
 click('Lehrpläne');click('Lehrplan erstellen');save(name='Test')
 for name,d in [('Kurz','1:00'),('Lang','3:00')]:
  click('Thema hinzufügen');save(name=name,duration=d)
 click('Gruppen');click('Gruppe erstellen');p.locator('form select').select_option('1');save(name='Neu')
 click('Übersicht');click('Mitglied hinzufügen');save(name='Alex')
 click('Alex');click('Zeit erfassen');save(duration='2:00')
 click('Übersicht');assert '25 %' in p.inner_text('.hero')
 for i in ['0','1']:
  click('Gruppen');p.get_by_text('Bearbeiten',exact=True).last.click();p.locator('form select').select_option(i);save();click('Übersicht')
 assert '25 %' in p.inner_text('.hero')
 p.reload()
 assert p.evaluate('db.groups[1].members[0].hours[46]')==120
 print('OK')
