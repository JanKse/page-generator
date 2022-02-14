# Layouty
## Teoria
Layouty/rozloženie stránok, udáva ako má dana stranka vyzerať. Stránku rozdeľuje do nami definovaných arei/oblasti. Každá layout ma svoju fixnú šírku aj výšku udávanu v pixeloch. Taktiež každá oblasť ma svoju fixnú šírku, výšku a tiež svoju pozíciu udávanú v pixeloch, ktorá udáva vzdialenosť od hornej (top) a ľavej (left) strany rozloženia. Každej stránky musí byť pridelené rozloženie pri jej konfigurácií. Následne sa do definovaných oblastí sa pridelia príslušné obsahy.

Rozležnie sa pridáva z Object Catalogu pomocou dvojkliku alebo drag-and-drop funkcionality na položku "Layout" do existujúceho priečinka "Layouts", ktorý sa nachádza v priečinku mappView. Súbor s rozložením ma príponu .layout ale súbor obshaju XML kód. Tento súbor sa dá editovať pomocou grafického editoru alebo úpravou XML kódu.

``` xml
<?xml version="1.0" encoding="utf-8"?>
<ldef:Layout id="Layout1" height="600" width="800" xmlns:ldef="http://www.brautomation.com/iat2015/layoutDefinition/">
	<Areas>
		<Area id="AreaHeader" height="50" width="800" left="0" top="0" zIndex="0" />
        <Area id="AreaLeft" height="550" width="200" left="0" top="50" zIndex="1" />
		<Area id="AreaMain" height="550" width="600" left="200" top="50" zIndex="2" />
	</Areas>
</ldef:Layout>
```

Súbore .layout obsahuje následujúce informácie

| Element |   Popis    							  		             |
|----------|---------------------------------------------------------|
| Layout   |  Definovuje konkrétny layout 				  		     | 
|          |  Subor musí obsahovať iba jeden element Layout 		 | 
| Areas    |  Zoskupuje jednotlivé elementy Area    		  		 |
|          |  Element Layout musí obsahovať iba jeden element Areas  |
| Area     |  Element Areas musí obsahovať aspoň jeden element Area  |

Popis elementu Layout

| Element   | Popis    							  	  |Dátovy typ	 | Povinný |
|-----------|------------------------------------------|--------------|---------|
| id        |  Unikatný názov/identifikáror rozloženia | ID			  | Áno     |
| height    |  Výška rozloženia v pixeloch    		   | Integer      | Áno     |
| width     |  Výška rozloženia v pixeloch             | Integer      | Áno     |

Popis elementu Area

| Element   | Popis    							  	             |Dátovy typ   | Povinný |
|-----------|----------------------------------------------------|--------------|---------|
| id        |  Unikatný názov/identifikáror oblasti v  rozložení | ID			| Áno     |
| height    |  Výška oblasti v pixeloch    		             	 | Integer      | Áno     |
| left      |  Horizontálna pozícia oblasti                      | Integer      | Áno     |
| top       |  Vertikálna pozícia oblasti                        | Integer      | Áno     |
| zIndex    |  zIndex definuje poradie oblastí v smere osi z. Ak sa oblasti prekrívajú, toto poradie definuje, ktorá oblasť prekrije ostatné. Oblasť s väčším zIndexom prekrije oblasť s nižším zIndexom.    | Integer      | Nie     |
| tabIndex  |  Definuje "focus order" pre widgety, ktoré obsahuje obsah pridelený ku tejto oblasti                     	 | UInteger      | Nee     |

## Úloha skriptu
Skript najde veštky vytvorené layouty, a ponukne ich uživateľovi pri tvorbe stránok. Layouty budu obsahovať 3 globálne oblasti. 
1.	Hlavné menu
2.	Hlavičku
3.	Pätu
Skript pri tvorbe prvej stránky vytvorí pre tieto 3 globálne oblasti 3 globálne obsahy. Ostatné oblasti budu lokálne pre každá stránku.

#####  Class diagram
```mermaid
classDiagram
	Area "1..*" --o "1" Layout
	Layout "1..*" --o "1" Layouts
	class Area{
		+str id
		+int height
		+int weight
	}
	class Layout{
		+str id
		+str fileName
		+int height
		+int weight
		+list[Area] areaList
	}
	class Layouts{
		+list[Layout] layoutList 
		+getLayouts()
	 
	 }
```