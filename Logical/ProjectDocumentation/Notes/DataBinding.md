# Data binding
HMI aplikácie slúžia na interakciu medzi operátorom a strojom. Preto HMI aplikácie musia byť schopné manipulovať s dátami z automatizačnej aplikácie (procesné veličiny, rôzne stavy stroja ..). Z týchto dôvod musí existovať prepojenie medzi prvkami vizualizácie (jednotlivé widgety) a prvkami (premmené/polia) automatizačným softwarom

V mappView na to slúži "prepojenie" po na anglicky binding a technológia UPC UA. Toto prepojene definuje o aký zdroj dát sa jedná (OPC UA uzol v aplikačnom SW), na aký prvok vizualizácie ma byť zdroj dát napojený a ako sa má chovať táto výmena dát. 

Mappview rozlišuje následujúce typy prepojenia
- **Value binding** - na prepojenie jednoduchých hodnôt (1 premmenná)
- **Node binding** - na prepojenie UPC UA uzlu, ktorý môže obsahovať okrem hodnoty procesnej veličiny aj jej jednotku, rozsah hodnôt
- **Array binding** - na prepajanie polí
- **List binding** - slúži na výber premennej zo zoznamu premmených

Pre požadovaný smer toku dát sa využívajú následovné módy prepojenia:
- **oneWay** -  mód poskytuje len čítanie veličin do zdroja
- **twoWay** - mód poskytuje čítanie  a zápis  veličin do zdroja
- **oneWayToSource** - mód poskytu len zápis veličin do zdroja

Tieto prepojenia obsahujú súbory s príponou .binding a nachádzajú sa vo Configuration view v B&R AS. Tieto súbory obsahuje potrebnú xml štruktúry pre správne fungovanie týchto prepojení. Každá binding súbor musí obsahovať globálny identifikátor (id) v rámci vizualizácie a toto id musí byť referencované v hlavnej konfigurácií vizualizácie, ktorá sa nachádza v súbore s príponou .vis

``` xml
<?xml version="1.0" encoding="utf-8"?>
<BindingsSet 
id="SettingPageGeneralContent_binding"
xmlns="http://www.br-automation.com/iat2015/binding/engineering/v2" xmlns:bt="http://www.br-automation.com/iat2015/bindingListTypes/engineering/v2" xmlns:be="http://www.br-automation.com/iat2015/bindingListEmbedded/engineering/v2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" >
	<Bindings>
		<Binding mode="oneWay">
			<Source xsi:type="opcUa" refId="::Program1:Speed" attribute="value"/>
			<Target xsi:type="brease" widgetRefId="NumericOutput1" contentRefId="Content1" attribute="value" />
		</Binding>
	</Bindings>
</BindingsSet>
```

**Úloha skriptu**

Skript pre každý novo vytvorený kontent vytvorí prázdný z binding súbor s jedinečným id a následne ho referencuje do konfiguračného súboru s príponou .vis