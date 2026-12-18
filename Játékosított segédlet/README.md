# Játékosított segédlet (Keyrush)

**[Online megnyitás böngészőben](https://rabbdavid.github.io/Deisenroth-Matek/)** · [Letölthető fájlok (`Keyrush/`)](Keyrush/) · [Összes kép (`Képek/`)](K%C3%A9pek/)

A könyv feldolgozásához készítettem egy játékosított olvasófelületet (*Keyrush*). Az eredeti ötlet egy gépelős játék volt, ahol a könyvek a pályák; a végleges változatban minden fejezet saját képet és színvilágot kapott, magyar nyelvű felugró magyarázatokkal és oldalszámhoz igazított videóajánlókkal.

## Olvasás és súgó

![A 70. oldal a fejezethez tartozó videókkal és az interaktív távolságméréssel](K%C3%A9pek/olvasas.png)

A **70. oldalon** a jobb oldali súgóban a *Légvonal* és az *Utcákon* gombokkal ugyanazt az utat kétféleképpen lehet megmérni. A videóajánlók az aktuális oldalhoz igazodnak, a felső sávban stopper és a görgetésből becsült olvasási tempó látszik, a *Sorom* gombbal pedig az oldalon belül is megjelölhető az olvasás helye.

## Példák a magyar magyarázatokra

Az aláhúzott fogalmak és képletszámok fölé húzva az egeret megjelenik a magyarázat (telefonon koppintással).

**48. oldal · Miért 2 a rang?** A 2.84-es képletnél a kártya két majdnem azonos mátrixot hasonlít össze, kattintásra további példák nyílnak.

![Rang és független sorok](K%C3%A9pek/oldal-48.jpg)

**61. oldal · Hová jutunk el?** A 2.131-es képletnél a rajzon látszik, miért érhető el a (3, 2) pont, miközben a (3, 3) kimarad.

![A paraméteres egyenlet magyarázata](K%C3%A9pek/oldal-61.jpg)

## Fejezetválasztó

A képekre kattintva megnyílik a teljes képernyőkép.

| | |
|---|---|
| **01 · Introduction and Motivation**<br>[![Introduction and Motivation](K%C3%A9pek/01.jpg)](K%C3%A9pek/01.jpg) | **02 · Linear Algebra**<br>[![Linear Algebra](K%C3%A9pek/02.jpg)](K%C3%A9pek/02.jpg) |
| **03 · Analytic Geometry**<br>[![Analytic Geometry](K%C3%A9pek/03.jpg)](K%C3%A9pek/03.jpg) | **04 · Matrix Decompositions**<br>[![Matrix Decompositions](K%C3%A9pek/04.jpg)](K%C3%A9pek/04.jpg) |
| **05 · Vector Calculus**<br>[![Vector Calculus](K%C3%A9pek/05.jpg)](K%C3%A9pek/05.jpg) | **06 · Probability and Distributions**<br>[![Probability and Distributions](K%C3%A9pek/06.jpg)](K%C3%A9pek/06.jpg) |
| **07 · Continuous Optimization**<br>[![Continuous Optimization](K%C3%A9pek/07.jpg)](K%C3%A9pek/07.jpg) | **08 · When Models Meet Data**<br>[![When Models Meet Data](K%C3%A9pek/08.jpg)](K%C3%A9pek/08.jpg) |
| **09 · Linear Regression**<br>[![Linear Regression](K%C3%A9pek/09.jpg)](K%C3%A9pek/09.jpg) | **10 · Principal Component Analysis**<br>[![Principal Component Analysis](K%C3%A9pek/10.jpg)](K%C3%A9pek/10.jpg) |
| **11 · Gaussian Mixture Models**<br>[![Gaussian Mixture Models](K%C3%A9pek/11.jpg)](K%C3%A9pek/11.jpg) | **12 · Support Vector Machines**<br>[![Support Vector Machines](K%C3%A9pek/12.jpg)](K%C3%A9pek/12.jpg) |

| [![Kezdőoldalak](K%C3%A9pek/00.jpg)](K%C3%A9pek/00.jpg) | [![Függelék](K%C3%A9pek/13.jpg)](K%C3%A9pek/13.jpg) |
|---|---|

## Helyi indítás (letöltés után)

Ha szeretnéd a saját gépeden kipróbálni, a repó letöltése után a `Keyrush` mappában futtasd a következő parancsot:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Ezután nyisd meg a böngészőben a `http://127.0.0.1:8000` címet. (A böngésző a könyvet a szerzők oldaláról tölti be, a könyvjelzőket pedig helyben tárolja.)
