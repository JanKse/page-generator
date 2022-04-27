# Pages
Stránka je viditeľná časť HMI aplikácie. Táto stránka môže byť rozdelená do jednej alebo viacerých oblastí pomocou referencie rozloženia (layoutu) stránky. Následne jednotlivým oblasťiam môžme prideliť príslušny obsah (content). Stránky vieme vytvárať dvoma spôsobmi. Prvým je grafický dizajner stránok a druhým je priama úprava xml kódu. Súbor, ktorý obsahuje xml kód, ktorý definuje konfiguráciú stránky sa nachádza v súbore s príponou .page
**Grafický dizajnér stránok**
Tento dizajnér slúži na jednoduchú konfiguráciu stránky, bez toho aby programátor musel zasohovať priamo do xml kódu. Vlastnosti stránky su zobrazené v okne s vlastnosťami (properties).

**Vytvorenie stránky**
Prvým krokom je pridelenie vytvoreného layoutu pomocou atribútu **layoutId**. Priradenie rozloženia stránke sa prejavý grafickou zmenou. Kliknuťím na jednotlivú oblasť pristúpime ku jej konfigurácií. Jednotlivým oblastiam môžme priradiť už existujúci obsah pomocou atribútu refId v kategórií common.

![[PagePropEditor.jpg]]
![[ContentPropEditor.jpg]]

**Editovanie stránky priamou úpravou XML kódu**
Stránku vieme taktiež upravovať priamým zásohom do jej xml štruktúry. 

**XML štruktúra**
``` xml
<?xml version="1.0" encoding="utf-8"?>
<pdef:Page id="MainPage" layoutRefId="Layout1" xmlns:pdef="http://www.br-automation.com/iat2015/pageDefinition/v2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
	<Assignments>
		<Assignment type="Content" baseContentRefId="headerConetnt" areaRefId="AreaHeader" />
		<Assignment type="Content" baseContentRefId="navigationContent" areaRefId="AreaLeft" />
                  <Assignment type="Content" baseContentRefId="mainPageContent" areaRefId="AreaMain" />
	</Assignments>
</pdef:Page>
```

Tabuľka poviných elementov v štruktúre .page súboru

| Element         |   Popis    				 	  		             |
|-----------------|--------------------------------------------------|
| Page            |Definovuje individuálnu stránku. Subor musí obsahovať iba jeden element Page 	     	 | 
| Assignmemets    |Zoskupuje jednotlivé elementy assingnment, ktorý obsahuje jednotlivú konfiguráciu oblasti stránky. Súbor musí obsahovať iba jeden element assignments |
| Assignment   	  |Element slúži na základne priradenie obsahu ku oblastiam. Počet týchto elementov sa musí rovnať počtu oblasti referencovaného rozloženia. Ku každej oblasti môžme prideliť len jeden obsah.|


Tabuľka povinných atribútov elementu Page

| Atribút   | Popis    							  	  |Dátovy typ	 |
|-----------|------------------------------------------|--------------|
| id        |  Unikatný názov/identifikáror stránky v rámci kontrétnej vizualizácie | ID			  |
| layoutRefId| Referenencia na rozloženie. Táto hodnota musí obsahovať ID existujúceho rozloženia.    		   | Reference      |

Tabuľka povinných atribútov elementu Assignments

| Atribút   | Popis    							  	  |Dátovy typ	 |
|-----------|------------------------------------------|--------------|
| type | Definuje typ priradeného obsahu. Validné hosdnoty sú **Content, Page, Visu**   | ContentType			  |
| baseContentRefId| Referenencia na kontrétny obsah. Táto hodnota musí obsahovať ID existujúceho rozloženia.    		   | Reference     |
| areaRefId| Referenencia na oblasť rozloženia. Táto hodnota musí obsahovať ID oblasti, existujúceho rozloženia.    		   | Reference     |

## Úloha skriptu
Skript vygeruje stránky s prideleným rozložením a pridelenými obsahmi podľa informácií, ktoré obsahuje konfiguračný súbor pre náš skript. Tento je generovaný grafickým rozhranim našej aplikácie. Uživateľ si bude môcť v GUI vytvoriť stránky, každej stránke priradiť existujúce rozloženie a stránku priradiť ku existujúcej vizualizacií. Následne ku každej oblasti rozloženia vytvoriť príslušný obsah s rozmermi oblasti. Taktiež pre jednotlivé obsahy vytvorí .binding, .eventbinding a .tmx súbory. Tieto súbory následne referencuje pre správne fungovanie vizualizície.


