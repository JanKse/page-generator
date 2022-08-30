# Page generator

## Úvod
Aplikácia bola vytvorená a spracovaná na základe zadania od Ing. Ľubomíra Bubeníka. Aplikácia slúži ako nástroj/doplnok pri vývoji mappView vizualizácií a ma vývojarom spríjemníť vývoj týchto vizualizácií tým, že niekto kroky spraví automatizovane za nich. Aplikácia je vyvynutána plaftorme Python a kladnie dôraz na modularitu. To znamená, že každá časť aplikácie je nezávisla a dá sa využiť samostatne. Backend aplikácie môže tiež slúžiť ako python framework/knižnica pre automatizovanú úpravu mappView vizualizácií.

## Požiadavky na aplikáciu
- [python 3.10 - 3.11](https://www.python.org/downloads/release/python-3100/)
- [lxml ^4.7.1](https://lxml.de/)
- [PySide6 ^6.2.3](https://pypi.org/project/PySide6/)
- [qt-material ^2.10](https://pypi.org/project/qt-material/)

## Doporučené technológie
- [Poetry](https://python-poetry.org/)

## Architektúra aplikácie
- Konfiguračný súbor - Obsahuje niektoré nastavenia skriptu a zoznam stránok a ich súčastí, ktoré následne vygeneruje backend aplikácie
- Backend - Spracuváva konfiguračný súbor
- Grafické rozhranie - Slúži na editáciu a tvorbu konfiguračného súboru

## Čo aplikácie robí
- Obsluhuje súborový systém AS (obsluha .pkg súborov).
- Obsluhuje textový systém mappView (pridavanie .tmx súborov do textového konfiguračného súboru).
- Obsluhuje objekt vizualizácie (obsluha .vis súboru).
- Genereje súbory stránok na základe zvoleného layoutu.
- Generuje súbory s contentmi so správnymi rozmermi na základen zvolenej arei.
- Generuje prázdne data binding, event binding a tmx súbory pre každý content. Pridí im ID a správne ich referencuje do .vis súboru.

## Možné vylepšenia do búducna
Plánoval sa prechod na webové grafické rozhranie (Html/CSS/JS) ako to má v spravené Ľubomír Bubeník (Rieter).

## Autor
Meno: Ján Kseňak\
E-mail: <jan.ksenak@gmail.com>

## Dodatočné info
[BP](Docs/2022_BP_Ksenak_Jan_217372.pdf)

