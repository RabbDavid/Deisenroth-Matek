# Mathematics for Machine Learning · gyakorlási melléklet

**Rabb Dávid · 2. fejezet · Lineáris algebra**

Válogatott beszélgetésrészletek az eredeti írásmóddal. A kivonat összeállítása és az utólagos ellenőrzőprogram AI segítségével készült. A kutatási napló külön anyag.

## ChatGPT · Mathematics Study Plan

**Dávid**

> i1j1 1+6+2=9, i2j1 2+2+3=7,  i1j2 2+3+6 11, i2j2 =4+1+9=14,

**ChatGPT, a javításból**

> You got all four numbers right, but you assigned 7 and 11 to the wrong positions.

**Dávid**

> so in final number j increases first. in the output, when and i go horizontally. j is columns right? this isimpler for me to get . in poutput j increases first. so the sceodn number c11, c12,c13,c14.?

**ChatGPT**

> **YES. When reading horizontally, j increases first.**

**Dávid, a soreliminációról**

> Am I right in that we are basically just doing arithmetic on matrices?

**ChatGPT, részlet**

> **Exactly.** You're performing arithmetic on the rows of a matrix to transform it into a more computationally useful shape.

## Gemini · Deisenroth Linear Algebra

**Gemini, 2.4. feladat**

> Compute the matrix products, if possible:

**Dávid, a válasz számolási része**

```text
ok so a i cant do cause 2 and 3 dont match yes?

b 4 3 5 / 10 9 11 / 16 15 17

c 5 7 9 / 11 13 15 / 8 10 12

d 14 6 / -21 2

e 12 3 -3 -12 / -3 1 2 6 / 6 5 1 0 / 13 12 3 2
```

**Gemini, részlet**

> All 5 are 100% right.

## Számszerű ellenőrzés

Az [ellenőrzőprogram](ellenorzes.py) tartalmazza a bemeneti mátrixokat és az eredeti válaszokat. Futtatás a repó gyökeréből Python 3-mal, külön csomag nélkül.

```sh
python Gyakorlás/ellenorzes.py
```

A Gemini-feladathoz öt összehasonlítást, a ChatGPT-feladathoz a felcserélt elemek helyét írja ki.

[Keyrush bemutató](../Tanul%C3%B3%20j%C3%A1t%C3%A9k%20%C3%A9s%20j%C3%A1t%C3%A9kos%C3%ADtott%20k%C3%B6nyv/)
