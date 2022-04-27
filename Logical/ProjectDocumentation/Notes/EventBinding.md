# Udalosti a akcie
Pre popis chovania HMI aplikácie v technologií mapView som v predchádzujúcej podkapitole popísal prepojené dát mezdi automatizačným programom a vizualizáciou. Data binding jasne definuje, ktoré dáta sa majú prenášať a v akom smere. Pre niektoré HMI aplikácie to však môže byť nedostatučújece. MappView ponuká udalosti a akcie na indivuduálný popis správania jednotlývich časti vizualizácie. Udalosti slúžia na zachytenie zmien vo vyzualizácií a poskytuje nám možnosť reagovať na danú zmenu pomocou akcie. Akcia je odpoveď na vyvolaný event. Kombinácia spustenie udalosti nejaká postupnosť akcií sa označuje ako spracovanie udalosti.

**Udalosti**
Udolosť slúži na zachytenie zmien vyvoloných uživateľom alebo programom  (uživateľ klikol na tlačidlo, zmena pôvodnej hodnoty). A poskytuje možnosť reagovať na danú zmenu. Mappview nám poskytuje viacero typov udalosti:
- **OPC UA udalosti** - definuje udalosti, ktoré slúžia na detekciu zmien v procesných hodnotách automatizačného programu. Takáta udalosť má meno *ValueChanged*
- **Widget udalosti** - Widget udalosti poskýtuje informácie o zmene nejakých parameteroch daného widgetu. Rôzne skupiny widgetov poskytujú rôzne typy udalosti. Napr. tlačidlo má udalosť s znázvom *click*, ktorá nám dáva možnosť vyvolať akciu po tom čo na tlačidlo klikol užovateľ.
- **Session udalosti** - Tieto udalosti detekujú zmeny hodnôt na konkrétnom klientovy. Každý klient ma vlastné premenné na, ktoré môžme naviazať udalosť o zmene hodnoty.

**Akcie**
Akcia reprezentuje spústiteľnú operácie alebo motódu ako odpoveď na vyvolanú udalosť. V mappView máme 4 poskytovateľov akcií. Každa poskytovateľ poskytuje jednu alebo viac akcií.
Poskytovatelia akcíí:
- **OPC UA** -  akcie tohto poskytovateľa slúžia na manipuláciu s OPC UA uzlami. Takotou akciou môže byť napriklád metóda *SetValueNumber*, ktorá nastavaný danú premmenú na nami definovanú hodnotu.
- **Session** - Tieto akcie slúžia na manipuláciue so session premmenými, ktoré ma každý klient vlastné.
- **Client** - Tento typ akcií poskytuje priamo klient. Takotou akciou môže byť príhlasenie uživateľa.
- **Widgets** - Tieto akcie slúžia na manipuláciu s parametrami inštancie widgetu. Každý widget môže mať rôzne akcie. Príkladom môže byť akcia *SetVisible*, ktorá slúži na manipuláciu viditeľnosti widgetu.


**Súbor**
Udalosti a akcie sa definujú v súbory s príponou .eventbinding v sekcií Configuration view. Tieto súbory môžme upravovať v grafickom editore alebo priamo v xml kóde.

![[EventEditor.jpg]]

Xml kód generovaný grafickým editor

``` xml
<?xml version="1.0" encoding="utf-8"?>
<EventBindingSet id="SettingPageGeneralContent_eventbinding" xmlns="http://www.br-automation.com/iat2014/eventbinding/v2" xmlns:types="http://www.br-automation.com/iat2015/widgetTypes/v2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <Bindings>
    <EventBinding id="EventBinding_2">
      <Source xsi:type="widgets.brease.Button.Event" contentRefId="SettingPageGeneralContent" widgetRefId="Button1" event="Click" />
      <EventHandler>
        <Action>
          <Target xsi:type="opcUa.NodeAction" refId="::AsGlobalPV:Test">
            <Method xsi:type="opcUa.NodeAction.SetValueNumber" value="10" />
          </Target>
        </Action>
      </EventHandler>
    </EventBinding>
  </Bindings>
</EventBindingSet>
```

**Úloha skriptu**
Skript vytvorý pre každý obsah stránky jeden prázdny event bidnig súbor a zapíše ho do konfigurčného súboru.