# Package systém
Pri vývoji veľkých aplikácií pomáha orginizovať súbory (dátove typy, súbory s premennými adť.) do jednotlivých samostatných jednotiek. B&R programovací model sa nazýva **package**.
Tieto packages sa používajú na logické zoskupovanie aplikačných súborov podľa funkcie. Viditeľnosť súborov s dátovými typmi a premennými je obmedzená na package, v ktorom sa nachádzajú. Package sú voľne spojené s ostatnými packagami v aplikácií. Sú zapúzdrené a majú definové rozhranie pre každý element. AS dovoľuje definovať package v **logical view**
 a **configiration view***.

#### Obmedzenia package systému v POU ( Program organization units )
- packages/podadresáre v adresárcoh, ktoré obsahujú knižnice a v programy/tasky aplikácie nemôžu obsahovať súbory s príponou .typ, .var, .fun
		- Deklaračné súbory v POU , su validné pre všetky package/podadresáre v POU, a preto musia byť uložené v korenoňov adresáry. V opačnom prípade nastane chyba pri kompilácií projektu. 
		- Lokálne funkcie a funkčné bloky sa musia nachádzať vždy v koreňovom adresáry.
 - [ ] kontrolovať  
*To by malo mať na starosti AS, môj skript nebude manipulovať s adresármi, ktoré obsahujú knižnicea  programy*
---
- Package s taskom nemôžu obsahovať iné tasky. 
 - [ ] kontrolovať  ?
 *to by malo zabezpečiť AS*
---
- Akcie v tasku su deklarované globálne, preto musia mať unikátny názov v celom adresári aj podadresároch (? kontrolovať ?)
- [ ] kontrolovať  ?
*To by malo mať na starosti AS, môj skript nebude manipulovať s adresármi, ktoré obsahujú task/program*
---
- Programy/tasky, knižnice, dátove objekty nesmú obsahovať žiadne packages s predponou **SG**.  
*to asi budem kontrolovať, pretože budem vytvárať nové package/adresáre. Skript bude genorovať adresáre bez prípony SG, aj keď sa nebudú nachádzať v spomínaných adresároch.
---
- Mena jednotlivých zdrojových súboroch v adresároch musia byť vždy unikátne. 
 - [ ] kontrolovať  ?
 *to by mal zabezpečiť windows + skript* 
 ---
- Maximálny počet podadresárov a zdrojových súborov je v podstate obmedzený vlastnosťami operačného systému ( Windows ) ale aj následujúcimi faktormi :
	- Hĺbka a dĺžka vnorených adresároch a zdrojových súborov.
	- Maximálna dlžka cesty pre adresárov a zdrojových súborov je 260 znakov
	- Maximálny počet znakov prikazové riadka odovzdaných funkcií operačného systému CreateProcessAPI počas kompilácie má veľkosť 32767 bajtov.
*Kontrolojume či absolutná cesta ma menej ako 260 znakov*
 ---
#### Obsluha package systému
Skript po každom builde projektu v AS, prejde rekurzivne adresáre **Logical view** a **Physical** a v každom adresáry vytvorí súbor **package.pkg** ak tam neexituje. A zapíše doň obsah adresára vo forme XML stromu. 
##### Príklad. 
![[PackageTree.PNG]]
##### Xml formát package súboru
``` xml
<?xml version="1.0" encoding="utf-8"?>
<?AutomationStudio FileVersion="4.9"?>
<Package xmlns="http://br-automation.co.at/AS/Package">
	<Objects>
		<Object Type="Package" Description="textSystem">textSystem</Object>
		<Object Type="File" Description="poetry.lock">poetry.lock</Object>
		<Object Type="File" Description="main.py">main.py</Object>
		<Object Type="File" Description="functions.py">functions.py</Object>
		<Object Type="File" Description="constants.py">constants.py</Object>
		<Object Type="File" Description="package.py">package.py</Object>
		<Object Type="File" Description="pyproject.toml">pyproject.toml</Object>
		<Object Type="File" Description="setup.cfg">setup.cfg</Object>
		<Object Type="File" Description="xmlFile.py">xmlFile.py</Object>
	</Objects>
</Package>
```

#####  Class diagram
```mermaid
classDiagram

XmlFile <|-- Package
Directory <|-- PackageSystem
PackageObject "1..*" --o "1" Package
Package "1..*" --o "1" PackageSystem
	
	class Directory{
		+hasSuffix()
		isProgramPackage()
	}
	class XmlFile{
		+str fileName
		+str filePath
		+any xmlTree
		+saveFile()
		+fileExists()
		+suffixExists()
		+loadXmlFile()
	}
	
	class PackageObject {
		+str name
		+str type
	 }
	
	class Package {
		+list[PackageObject] objects
		+getObjects()
		+createXmlTree()
		+updateXmlTree()
		- __getIndexByName()
	 }

	class PackageSystem{
		+set[Package] packages
		+getPackages()
		+packageWatcher()
	}
	
```
