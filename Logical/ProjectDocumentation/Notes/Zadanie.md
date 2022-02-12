           

# Automatické generování kódu pomocí skriptovacích jazyků

Externí tvorba souborů projektu pro Automation Studio. Především v Pythonu.

## Generátor stránek

### Obecný popis
- Pro mvHighlight.
- Bute podporovat více úhlopříček.
#### Backend - Python
- Doplňování nových souborů do .package souborů
- Doplňování do .vis souborů
- Generování prázdné stránky (.content + .page)
- Příprava prázdných .binding a .evenbinding souborů + registrace do .vis jako komentář
- Registrace tmx do TC.textconfig (pokud je potřeba)
- Zpracování konfigurace pro vygenerování stránky.

#### Frontend - JavaScript
- Vizuální stránka frontendu bude vzhledem blízká výsledné stránce v mapp View.
- Nabídka podporovaných úhlopříček. (Podle navolené úhlopříčky se generuje stránka.)
- Možnost automatické hlavičky. Vložení zadaného názvu stránky do hlavičky podle stylu konfigurace.
- Hlavní stránka má rozcestník. Možnost přidat novou stránku do rozcestníku.
- Možnost automatického vytvoření lokalizovaných textů. (Vytvoření tmx souboru.)
- Součástí stránky bude vždy odkaz na hlavní stránku.
- Umožnit výběr předdefinovaných rozvržení stránky (rozdělení na sekce).
- Vložení obsahu do vytvořených sekcí. (Volitelný bod.)
- Výsledkem bude pro konfigurace stránky pro backend ve vhodném formátu.

#### Formulace zadání
- Přezkoumat možnosti generování stránek pro různá rozlišení.
- Přezkoumat syntax potřebnou pro generování stránek.
- Vybrat vhodné programovací jazyky.
- Praktická část podle bodů uvedených výše.