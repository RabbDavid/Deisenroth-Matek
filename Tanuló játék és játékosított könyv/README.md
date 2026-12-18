# Keyrush · Tanuló játék és játékosított könyv

**[Olvasó indítása](https://rabbdavid.github.io/Deisenroth-Matek/)** · [Forráskód](Keyrush/) · [Összes képernyőkép](Képek/)

Az eredeti ötlet egy gépelős játék volt, ahol a könyvek a pályák. A végleges olvasóban minden fejezet saját képet és színt kapott. A fejlesztés és a magyar magyarázatok elkészítése AI segítségével zajlott.

## Olvasás és súgó

![A 70. oldal a fejezethez tartozó videókkal és az interaktív távolságméréssel](Képek/olvasas.png)

A **70. oldalon** a jobb oldali súgóban a Légvonal és az Utcákon gombokkal ugyanazt az utat kétféleképpen lehet megmérni. A videóajánlók az aktuális oldalhoz igazodnak. A felső sávban a stopper és a görgetésből becsült olvasási tempó látszik. A Sorom gombbal az oldalon belül is megjelölhető az olvasás helye.

## Két példa a magyar magyarázatokra

Az aláhúzott fogalmak és képletszámok fölé húzva az egeret megjelenik a magyarázat. Telefonon elég rákoppintani.

**48. oldal · Miért 2 a rang?** A 2.84-es képletnél a kártya két majdnem azonos mátrixot hasonlít össze. Kattintásra további példák nyílnak.

![Rang és független sorok](Képek/oldal-48.jpg)

**61. oldal · Hová jutunk el?** A 2.131-es képletnél a rajzon látszik, miért érhető el a (3, 2) pont, miközben a (3, 3) kimarad.

![A paraméteres egyenlet magyarázata](Képek/oldal-61.jpg)

## Fejezetválasztó

A képekre kattintva megnyílik a teljes képernyőkép.

| | |
|---|---|
| **01 · Introduction and Motivation**<br>[![Introduction and Motivation](Képek/01.jpg)](Képek/01.jpg) | **02 · Linear Algebra**<br>[![Linear Algebra](Képek/02.jpg)](Képek/02.jpg) |
| **03 · Analytic Geometry**<br>[![Analytic Geometry](Képek/03.jpg)](Képek/03.jpg) | **04 · Matrix Decompositions**<br>[![Matrix Decompositions](Képek/04.jpg)](Képek/04.jpg) |
| **05 · Vector Calculus**<br>[![Vector Calculus](Képek/05.jpg)](Képek/05.jpg) | **06 · Probability and Distributions**<br>[![Probability and Distributions](Képek/06.jpg)](Képek/06.jpg) |
| **07 · Continuous Optimization**<br>[![Continuous Optimization](Képek/07.jpg)](Képek/07.jpg) | **08 · When Models Meet Data**<br>[![When Models Meet Data](Képek/08.jpg)](Képek/08.jpg) |
| **09 · Linear Regression**<br>[![Linear Regression](Képek/09.jpg)](Képek/09.jpg) | **10 · Principal Component Analysis**<br>[![Principal Component Analysis](Képek/10.jpg)](Képek/10.jpg) |
| **11 · Gaussian Mixture Models**<br>[![Gaussian Mixture Models](Képek/11.jpg)](Képek/11.jpg) | **12 · Support Vector Machines**<br>[![Support Vector Machines](Képek/12.jpg)](Képek/12.jpg) |

| [![Kezdőoldalak](Képek/00.jpg)](Képek/00.jpg) | [![Függelék](Képek/13.jpg)](Képek/13.jpg) |

## Helyi indítás

A Keyrush mappában futtasd a `python -m http.server 8000 --bind 127.0.0.1` parancsot, majd nyisd meg a `http://127.0.0.1:8000` címet. A böngésző a könyvet a szerzőktől tölti be. A magyarázatok előre elkészültek, a könyvjelzőket a böngésző tárolja.
