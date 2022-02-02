# Poznámky
[[Zadanie]]
Skript na generovanie xml súborov.

**Technológie použite v projekte**
- Python 3.10
	- lxml
	- pyqt5 ?
- XML
- Automation studio 
	- MappView
		- HTML
		- JS
		- CSS

**Skript**
- Layouty pre Pages sú demoštračného projektu mvHighlight
- Bude podporovať rôzne uhlopriečky/rozlíšenie
- načítanie konfigurácie pomocou xml súboru alebo generované GUI

**Predpoklady pre skript**
- Priečinok so skriptom sa musí nachádzať v projekte AS (Automation studio)
- AS by mal obsahovať MappView package + Visualization package

**Skript bude generovať :**
1. Pages 
	- Pages zo zvolenou konfiguráciou
	- Do každej oblasti layoutu vytvorí **.content** s požadovaným rozmerom. 
	- Pre každý content vytvorí **.binding**, **.eventbinding**,**.tmx**
	- všetko pridá do **vis configu**
	- nové súbory pridá do **package.pkg** ak je to nutné
2. Tmx
	[[textSystem]]
	- Obsluha **.tmx** súborv a  **.textconfig** súboru
4. Package
	- V každom priečinku vytvorí **Package.pkg**. ak neexistuje
	- do súboru **Package.pkg** zapíše obsah aktálneho priečinku

**GUI - konfigurácia automatického skriptu + tvorba pages**
1. Rozhranie na kofinguráciu automatického skriptu
	- Pridavanie/sledovanie **package.pkg** po každom builde v projekte AS
	- Pridavanie/sledovanie **.tmx** po každom builde v projekte AS
2. Tvorba konfigurácie pages.
	- Pridanie ľubovoľneho počtu strániek.
	- konfigurácia jednotlivej stránky - layout, bindig, eventbinding, tmx