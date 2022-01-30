# Poznámky
Skript na generovanie xml súborov.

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
	- Pridavanie každé **.tmx**, z AS projektu do konfigurácie textov **.textconfig**
	- Vytvorenie konfigurácia pre **.textconfig** (optional), ak nie vytvoriť defaultnú konfiguráciu
	- Tvorba/Pridanie **package.pkg** súboru ak je to potreba
3. 