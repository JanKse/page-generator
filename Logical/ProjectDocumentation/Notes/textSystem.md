# Textový systém
Táto časť skriptu bude obsluhovať textový systém v MappView. Textový systém spočíva v hlavnej textovej konfigurácií, ktorá sa nachádza v súbore **.textconfig**, v jazykovej konfigurácií projektu, ktorý sa nachádza v súbore **language** a jednotlivých textových súboroch, ktoré končia príponou **.tmx**. Pre každý content/obsah page/stránky, je vytvorený jeden textový súbor.


**Obsluha textového systému**
- Ak neexistuje **.language** súbor, tak ho vytvorí so základnou konfiguráciou
- Ak neexituje **.textconfig** súbor, tak ho vytvorí so základnou konfiguráciou
- Po každom builde projektu v AS prejde celý AS projekt a nájdené **.tmx** súbory zapíše do **.textconfing** súboru.

---

## .language
##### Základna konfigurácia
**Jazyky** : angličtina (en) , nemčina (de), čeština (cs)

##### Úkážka súboru .language - defaultná konfigurácia
``` xml
<?xml version="1.0" encoding="utf-8"?>
<?AutomationStudio FileVersion="4.9"?>
<Configuration>
	<Element ID="en" Type="Language">
		<Property ID="LanguageName" Value="English" />
		<Property ID="NativeName" Value="English" />
		<Property ID="IsDesignLanguage" Value="TRUE" />
	</Element>
	<Element ID="de" Type="Language">
		<Property ID="LanguageName" Value="German" />
		<Property ID="NativeName" Value="Deutsch" />
	</Element>
	<Element ID="cs" Type="Language">
		<Property ID="LanguageName" Value="Czech" />
		<Property ID="NativeName" Value="čeština" />
	 </Element>
</Configuration>
```

**id** : medzinárodny jazykový kód, ktorý sa skladá z 2 alebo 3 malých písmen (en, de, cs ...). Poprípade môže nasledovať kódom krajiny, ktorý sa skladá z 2 veľkých písmen, oddeľovačom "-" a medzinarodným jazykovým kódom.
**name** : Názov jazyk v angličtine, ktorý používa AS
**nativeName** : Názov jazyka v danom jazyku
**isDesignLanguage** : znamená či konkretný jazyk sa používá pre texty pri navrhovaní projektu v AS. Hodnotu True može nadobudnúť len jeden z jazykov

---

## .textconfig
##### Základna konfigurácia
systémovy ( primárny ) jazyk : Anličtina (en)
záložny jazyk : Čeština (cs)
Cieľove jazyky : Všetky jazyky zo súboru **.language**

##### Úkážka súboru .textconfig - defaultná konfigurácia
``` xml
<?xml version="1.0" encoding="utf-8"?>
<?AutomationStudio FileVersion="4.9"?>

<Configuration>
	<Element ID="TextConfig" Type="TextConfig">
		<Group ID="Languages">
			<Property ID="UserDefaultLanguage" Value="en" />
			<Property ID="UserFallbackLanguage" Value="cs" />
			<Group ID="TargetLanguages">
				<Property ID="TargetLanguage[1]" Value="en" />
				<Property ID="TargetLanguage[2]" Value="cs" />
				<Property ID="TargetLanguage[3]" Value="de" />
				<Property ID="TargetLanguage[4]" Value="fr" />
			</Group>
		</Group>
		<Group ID="TargetFiles">
			 <Property ID="TargetFile[1]" Value="mappView.Resources.Texts.TestA.tmx"/>
			 <Property ID="TargetFile[1]" Value="mappView.Resources.Texts.TestB.tmx"/>
		</Group>
	</Element>
</Configuration>
```

**defaultLanguage** : prímarny jazyk, tento jazyk sa pokusí plc/target použiť na prístup ku textom ihneď po nabootovaní. (en, de ...)
**fallbackLanguage** : záložny jazyk (en, de ...)
**targetLanguages** : Zoznam jazykov, ktoré sa presunú na target/plc. Môže to byť jazyky, len zo súboru **.language**.

---

#####  Class diagram
```mermaid
classDiagram
XmlFile <|-- ProjectLanguages
XmlFile <|-- TextConfig
Language "1..*" --o "1" ProjectLanguages


	class XmlFile{
		+str fileName
		+str filePath
		+any xmlTree
		+saveFile()
		+fileExists()
		+loadXmlFile()
	
	}
	class ProjectLanguages {
		+list[Language] languages 
		+getLanguages()
		+createXmlTree()
	 
	 }
	class TextConfig {
		+str defaultLanguage  
		+str fallbackLanguage  
		+set[str] targetLanguages
		+set[str] tmxFiles
		-__updateIds()
		+getLangConfig()
		+getTmxFiles()
		+updateTmxFiles()
		+createXmlTree()
		+textConfigWatcher()
	}
	class Language {
		+str id  
		+str name  
		+str nativeName
		+bool isDesignLanguage
	}
```