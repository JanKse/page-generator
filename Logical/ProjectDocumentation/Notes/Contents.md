# Content / Obsah
Obsah alebo po anglicky content je viditeľná časť stránky, do ktorej môžme vkladať widgety a konfigurovať ich. Súbor ma s obsahom ma príponu *.content* a obshaje príslušnú xml štruktúru. Obsah môže byť rovnako ako stránka editovatľný v grafickom dizajnéri alebo priamo v xml kode. 

B&R AS súbor s obsahom vytvoríme dvoj-klikom alebo pomocou funkcie "drag-and-drop" na položku Content, ktorý sa nachádza v "Object catalogu". Pričinok so stránkou môže obshahovať nieľko súborov s obsahom. Pre prehľadnosť projektu sa obsahy , ktoré využívajú viacere stránky sa umiestňuje do separatnej zložky s názvom "AreaContents". Takýto obsah môže byť napríklad hlavný rozcestník. 

**Grafický editor obsahu**
Graficky editor uľahčuje prácu pri editovaní súborov s príponou .content a programátor nemusí zasahovať priamo do XML kódu. V tomto prostredí môže obsahu vložiť požadovaný widget z widget catalogu, pozíciovať ho, konfigoravať a graficky upraviť podľa našich potrieb v okne vlastnosti (Properties window)

![[ContentEditor.jpg]]

XML štruktúra .content súboru

``` xml
<?xml version="1.0" encoding="utf-8"?>
<Content id="mainPageContent" height="550" width="600" xmlns="http://www.br-automation.com/iat2015/contentDefinition/v2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" >
	<Widgets>
		<Widget xsi:type="widgets.brease.NumericInput" id="NumericInput1" height="35" width="180" left="20" top="20" zIndex="0" />
	</Widgets>
</Content>
```

Tabuľka elementov v štruktúre .page súboru

| Element         |   Popis    				 	  		             |
|-----------------|--------------------------------------------------|
| Content         |Definovuje individuálny obsah. Subor musí obsahovať iba jeden element Content 	     	 | 
| Widgets    |Zoskupuje jednotlivé elementy Widget. Súbor musí obsahovať iba jeden element Widgets |
| Widget   	  |Jeden alebo viac widgetov z Object catalogu|

Tabuľka povinných atribútov elementu Content

| Atribút   | Popis    							  	  |Dátovy typ	 |
|-----------|------------------------------------------|--------------|
| id        |  Unikatný názov/identifikáror obsahu v rámci kontrétnej vizualizácie | ID			  |
| height| Výška obsahu v pixeloch    		   | Integer      |
| widths| Šírka obsahu v pixeloch    		   | Integer      |

Tabuľka povinných atribútov elementu Widget

| Atribút   | Popis    							  	  |Dátovy typ	 |
|-----------|------------------------------------------|--------------|
| id        |  Unikatný názov/identifikáror widgetu v rámci kontrétnej vizualizácie | ID			  |
| xsi:type| Jedinečný názov typu widgetu. Tieto názvy sú uvedené pri jednotlivých widgetoch (napr. widgets.brease.NumericInput)   		   | Reference      |


Všetký ostatné atribúty sa dedia z konkretného typu widgetu