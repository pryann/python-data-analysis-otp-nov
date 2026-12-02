# Feladatok

Mindhárom feladathoz a ../files/webshop.xlsx fájl products munkalapját használd.

1. feladat – Beolvasás  
   Olvasd be a products munkalapot, de csak a product_name, category és price oszlopokat.
   Írd ki, hány sora és oszlopa van a táblának, és nézd meg az első 5 sort.
2. feladat – Szűrés  
   Hány olyan termék van, amelyik a Sports   kategóriába tartozik, és az ára 100-nál nagyobb?
3. feladat – Számított oszlop és rendezés  
   Adj a táblához egy  net_price oszlopot: a price értékét oszd el 1.27-tel, és kerekítsd két tizedesre.
   Utána listázd ki az 5 legdrágább terméket ár szerint csökkenő sorrendben.
4. feladat – Összekapcsolás  
   Olvasd be az orders és a products munkalapot, majd kapcsold össze őket a product_id oszlop alapján úgy, hogy minden rendelési tétel megmaradjon.
   Hány sora van az eredménynek? Nézd meg az első 5 sort, de csak az order_id, product_name, brand és item_total oszlopokat.
5. feladat – Csoportosítás  
   Hagyd ki a lemondott (cancelled) és a visszaküldött (returned) tételeket.
   Számold ki márkánként (brand) a bevételt (az item_total összegét), és rendezd csökkenő sorrendbe. Melyik márka hozta a legtöbb bevételt?
6. feladat – Kimutatás (pivot)  
   Készíts kimutatást, amelyben a sorok a márkák (brand), az oszlopok a rendelési státuszok (order_status), a cellákban pedig a tételek darabszáma szerepel.
   Ehhez az összes tételt használd, a lemondottakat és a visszaküldötteket is.
