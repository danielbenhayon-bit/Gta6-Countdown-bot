# GTA 6 Countdown Discord Bot — Complete handleiding

Deze gids neemt je van nul naar een werkende Discord-bot die 24/7 gratis online
staat, reageert op het `/gta6` slash-commando, en optioneel dagelijks
automatisch een update post. Alle stappen zijn ook vanaf je smartphone te
doen.

---

## Overzicht van de stappen

1. Bot aanmaken in het Discord Developer Portal
2. Bot-token veilig bewaren
3. Code op GitHub zetten
4. Gratis hosten via Railway
5. Bot uitnodigen op je server
6. `/gta6` testen en (optioneel) dagelijkse update instellen

---

## Stap 1: Bot aanmaken in het Discord Developer Portal

1. Ga naar [discord.com/developers/applications](https://discord.com/developers/applications) en log in met je Discord-account.
2. Klik rechtsboven op **New Application**.
3. Geef de applicatie een naam, bijvoorbeeld `GTA6 Countdown`, en klik op **Create**.
4. Ga in het linkermenu naar **Bot**.
5. Klik op **Reset Token** (of **Add Bot** als dat de eerste optie is die je ziet) en bevestig.
6. Klik op **Copy** om je token te kopiëren. **Bewaar dit ergens veilig** (bijvoorbeeld in je wachtwoordmanager) — je hebt het zo nog nodig, en je mag het nooit publiek delen of in code zetten.
7. Scrol naar beneden naar **Privileged Gateway Intents**. Voor deze bot hoef je hier niets aan te zetten, omdat we alleen slash-commands gebruiken.

---

## Stap 2: Applicatie-ID noteren

1. Ga naar het tabblad **General Information** (bovenaan het linkermenu).
2. Kopieer de **Application ID** — die heb je zo nodig voor de uitnodigingslink.

---

## Stap 3: Code op GitHub zetten

Dit kan volledig vanaf je telefoon via de GitHub-app of -website.

1. Maak een gratis account op [github.com](https://github.com) als je die nog niet hebt.
2. Klik op **New repository**. Geef 'm een naam, bijvoorbeeld `gta6-bot`. Zet 'm op **Private** als je liever niet hebt dat anderen meekijken (dit is niet verplicht, want het token staat sowieso niet in de code).
3. Upload de volgende drie bestanden aan de repository (via **Add file → Upload files**):
   - `bot.py`
   - `requirements.txt`
   - `README.md` (optioneel, puur ter documentatie)
4. Klik op **Commit changes** om de upload te bevestigen.

---

## Stap 4: Gratis hosten via Railway

Railway is op dit moment een van de makkelijkste manieren om een Discord-bot
gratis of zeer goedkoop 24/7 online te houden, zonder dat je zelf een
laptop of server aan hoeft te laten staan.

1. Ga naar [railway.app](https://railway.app) en log in met je GitHub-account.
2. Klik op **New Project → Deploy from GitHub repo**.
3. Kies je `gta6-bot` repository.
4. Railway herkent automatisch dat het een Python-project is (dankzij `requirements.txt`) en installeert `discord.py` vanzelf.
5. Ga naar het tabblad **Variables** binnen je project en voeg de volgende variabelen toe:
   - `DISCORD_BOT_TOKEN` → plak hier het token dat je in stap 1 hebt gekopieerd
   - `ANNOUNCEMENT_CHANNEL_ID` → (optioneel, zie stap 6) laat dit weg of zet op `0` als je geen dagelijkse update wilt
6. Railway start de bot automatisch. Onder het tabblad **Deployments** of **Logs** zie je of de bot succesvol is opgestart — je zoekt naar een regel zoals `Ingelogd als GTA6 Countdown#1234`.

**Kosten:** Railway geeft momenteel ongeveer $5 gratis tegoed per maand. Een simpele bot zoals deze verbruikt meestal maar een fractie daarvan, dus in de praktijk draai je 'm vrijwel gratis. Mocht je structureel op €0 willen blijven, dan is Oracle Cloud Free Tier het enige permanent gratis alternatief, maar dat vraagt meer technische kennis (Linux/SSH) om in te richten.

---

## Stap 5: Bot uitnodigen op je server

1. Ga terug naar het [Discord Developer Portal](https://discord.com/developers/applications) → jouw applicatie.
2. Ga naar **OAuth2 → URL Generator**.
3. Vink bij **Scopes** het volgende aan:
   - `bot`
   - `applications.commands` (dit is essentieel voor het `/gta6` slash-commando)
4. Vink bij **Bot Permissions** minimaal aan:
   - `Send Messages`
   - `Use Slash Commands`
5. Onderaan verschijnt een gegenereerde URL. Kopieer deze en open 'm in je browser (kan ook op je telefoon).
6. Kies de server waaraan je de bot wilt toevoegen en klik op **Autoriseren**.

---

## Stap 6: Testen en dagelijkse update instellen

### `/gta6` testen

Ga naar een kanaal op je server waar de bot toegang toe heeft en typ `/gta6`.
Discord toont automatisch de bot en zijn commando in een menu — selecteer het
en druk op enter. De bot antwoordt direct met de actuele aftelling.

Zie je het commando niet meteen verschijnen? Slash-commands kunnen tot een
uur nodig hebben om overal te synchroniseren bij de allereerste keer.
Een herstart van je Discord-app kan dit versnellen.

### Dagelijkse automatische update instellen (optioneel)

1. Zet in Discord **Ontwikkelaarsmodus** aan: **Instellingen → Geavanceerd → Ontwikkelaarsmodus**.
2. Rechtermuisklik (of lang indrukken op mobiel) op het kanaal waarin de dagelijkse melding moet verschijnen → **Kopieer kanaal-ID**.
3. Ga terug naar je Railway-project → **Variables** → zet `ANNOUNCEMENT_CHANNEL_ID` op het gekopieerde ID (alleen cijfers, geen aanhalingstekens nodig).
4. Railway herstart de bot automatisch na het opslaan van de variabele. Vanaf dat moment post de bot elke 24 uur automatisch een update in dat kanaal, naast dat `/gta6` gewoon op elk moment blijft werken.

---

## Uiterlijk van het bericht aanpassen

De bot toont de aftelling nu als een nette **embed**: een kader met kleur,
een titel, een paar velden (releasedatum en dagen te gaan) en een thumbnail
rechtsboven. Wil je dit personaliseren?

- **Kleur wijzigen:** pas `EMBED_KLEUR` bovenaan `bot.py` aan naar een andere
  hexadecimale kleurcode (bijvoorbeeld `0x1E90FF` voor blauw).
- **Andere afbeelding:** vervang de `THUMBNAIL_URL` door een link naar een
  andere afbeelding. Let op: gebruik alleen afbeeldingen waar je de rechten
  toe hebt of die vrij te gebruiken zijn — Discord haalt de afbeelding
  rechtstreeks van die URL op, dus je hoeft niets te uploaden.
- **Extra velden:** je kunt met `embed.add_field(name=..., value=..., inline=True)`
  nog meer informatie toevoegen, bijvoorbeeld een link naar de laatste trailer.

Dit heeft geen enkele invloed op je hostingkosten — een embed is voor Railway
qua resourcegebruik nagenoeg identiek aan een gewoon tekstbericht.

---

## Toekomstige aanpassingen doen

Wil je later bijvoorbeeld de tekst van het bericht aanpassen? Bewerk `bot.py`
direct in de GitHub-app of -website (potloodicoontje bij het bestand), sla
op — Railway ziet de wijziging automatisch en herstart de bot met de nieuwe
code. Je hebt hier geen laptop of lokale installatie voor nodig.

---

## Overzicht: wat gebeurt waar?

| Onderdeel | Waar? |
|---|---|
| Bot-account en token aanmaken | Discord Developer Portal |
| Code schrijven/bewerken | GitHub (via app of website, ook op je telefoon) |
| Bot daadwerkelijk laten draaien (24/7) | Railway |
| Bot gebruiken (`/gta6`) | Discord-app, zoals je die al gebruikt |

Je telefoon of laptop hoeft op geen enkel moment aan te blijven staan zodra
de bot eenmaal op Railway draait — alleen om wijzigingen door te voeren heb
je even internettoegang nodig, verder draait alles in de cloud.
