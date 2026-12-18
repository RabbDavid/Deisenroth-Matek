# Keyrush · interaktív könyvolvasó

[Olvasó indítása](https://rabbdavid.github.io/Deisenroth-Matek/) · [A könyv hivatalos PDF-je](https://mml-book.github.io/book/mml-book.pdf) · [Forráskód](../docs/index.html)

Az eredeti ötlet egy gépelős játék volt, ahol a könyvek a pályák. A végleges változatban a fejezetválasztó megmaradt, az olvasó pedig teljes oldalakon mutatja a könyvet. A fejlesztés és a magyar magyarázatok elkészítése AI segítségével zajlott.

## Két kipróbálható példa

1. **48. oldal, 2.84.** A *linearly independent* kifejezésnél vagy a képletszámnál megjelenik két mátrix. Egyetlen elem változtatása megmutatja, mikor ad új irányt a második sor. Kattintásra további példák nyílnak.

![A rang összehasonlítása](tip54.png)

2. **61. oldal, 2.131.** A türkiz vonalon vízszintesen lehet mozogni. Az ábra megmutatja, miért érhető el a (3, 2) pont, miközben a (3, 3) kimarad.

![Paraméteres egyenlet magyarázata](tip67.png)

## Használat

A fejezet kiválasztása után az oldalmezőbe a könyv nyomtatott oldalszáma kerül. Az aláhúzott részek fölött egérrel, telefonon koppintással lehet segítséget kérni. A magyarázatok előre elkészültek, olvasáskor nincs nyelvimodell-hívás. A könyvjelző és az olvasási pozíció helyben marad. A stopper görgetési tempót becsül. A képletek feldolgozását és a megértést nem méri.

A PDF-et a böngésző közvetlenül a szerzőktől kéri le. A videók külső YouTube-tartalmak. A helyi indításhoz a repó gyökeréből futtatható a `python -m http.server 8000 --bind 127.0.0.1 --directory docs` parancs, majd a böngészőben a `http://127.0.0.1:8000` cím.
