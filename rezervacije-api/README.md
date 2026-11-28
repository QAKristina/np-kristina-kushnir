# Mini projekat 3: testiran i obezbijeđen API

## 1. Bezbjednosni rizici i mjere smanjenja

1. **Neispravni ulazni podaci.** Neispravne vrijednosti mogu izazvati greške pri obračunu cijene. Za provjeru podataka koristi se Pydantic. Maksimalna cijena ograničena je na 1.000.000, a vrijednosti Infinity i NaN nijesu dozvoljene.

2. **Ranjive zavisnosti.** Biblioteke mogu sadržati poznate bezbjednosne ranjivosti. Za njihovu provjeru koristi se pip-audit. U slučaju otkrivanja ranjivosti potrebno je ažurirati biblioteke.

3. **Prekomjerne dozvole u GitHub Actions.** Nepotrebne dozvole za pisanje mogu omogućiti neželjene izmjene repozitorijuma. Zbog toga su dozvole ograničene na čitanje sadržaja repozitorijuma (`permissions: contents: read`).

## 2. Rezultati bezbjednosne provjere

Bandit i pip-audit uspješno su pokrenuti kroz GitHub Actions. Bandit nije pronašao bezbjednosne probleme u kodu, a pip-audit nije pronašao poznate ranjivosti u zavisnostima aplikacije.