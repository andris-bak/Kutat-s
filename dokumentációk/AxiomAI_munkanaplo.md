# AxiomAI – munkanapló és jegyzetek

Utolsó frissítés: 2026-12-13
Cél: 2027-01-28 – bemutatható, hiteles köztes anyag (működő prototípus + demo + előzetes pilot). A teljes 240 futásos kísérlet és a TDK a márciusi cél.

---

## 1. Jelenlegi állapot (2026-12-13)

| Terület | Állapot |
|---|---|
| Axiom (futtatható csomag, `Axiom.exe`) | Megvan, YAML-ban kézzel szerkeszthető tartalommal. A motor forráskódja NINCS meg. |
| Eredeti demó (fogadó, arany, persuasion) | Minták megvannak (lásd 2. pont). |
| AxiomAI v0.1 ellenőrző (Python 3.12) | Elkészült, a 5 teszt lefut a gépen. Jelenetgráfot ellenőriz. |
| Saját `default` modulon futtatás | MÉG NEM történt meg / eredmény még nincs rögzítve. |
| LLM-generálás | Még nincs bekötve. |
| Állapottér-elemzés (változók, tárgyak, statok) | Még nincs. |

## 2. Amit az Axiom formátumáról ténylegesen tudunk

Forrás: a saját fájljaid és az eredeti demó mintái.

- `module.yml`: `title`, `description`, `startScene`.
- Mappák: `assets`, `characters`, `items`, `scenes`, `stats`, `locales`.
- Jelenet: `id`, `title`, `contents` (szövegblokkok, opcionális `condition`), `presentation` (`layout`, `image`), `choices`.
- Választás: `id`, `text`, `actions`, opcionális `condition`.
- Akciók: `go-to-scene` (`arguments.sceneId`), `set-var` (`name`, `value`), `set-flag` (`name`), `remove-item` (`characterId`, `itemId`, `count`), `multiple` (beágyazott `actions`, opcionális `condition`).
- Feltételek: `var-equals`, `flag-set`, `has-item`, `character-stat-at-least`, `not`.
- Tárgy: `id`, `name`, `description`, `stackable`, `stackSize`.
- Stat: `id`, `name`, `description`.
- Karakter: `id`, `name`, `stats` (stat-id: érték), `inventory` (`itemId`, `count`).

Demó-értékek: játékos strength 5, persuasion 2, 10 arany; fogadós strength 2, persuasion 4.

## 3. Nyitott kérdések – futtatással kell tisztázni

Ezeket NEM szabad szabálynak venni, amíg nem teszteltük az Axiom alkalmazásban.

- [ ] A `character-stat-at-least` melyik irányban hasonlít (player >= innkeeper?), és mi történik hiányzó értéknél?
- [ ] A `set-var` és a `set-flag` ugyanazt az állapottárolót használja?
- [ ] Több igaz feltételű szövegblokk közül mind megjelenik, vagy csak egy?
- [ ] Mikor frissül a felület `set-var` után, ha nincs jelenetváltás?
- [ ] Hogyan jelöli az Axiom a végállapotot? (Jelenleg feltételezés: nincs választás = befejezés-jelölt.)
- [ ] A `stackSize: 100` tényleges viselkedése.
- [ ] Mely mezők kötelezők egy jelenetben, tárgyban, karakterben?
- [ ] Mi volt még befejezetlen az eredeti anyagban? (saját megjegyzés: később átnézni)

## 4. Eszköz: AxiomAI v0.1 ellenőrző

Futtatás (a kicsomagolt `AxiomAI` mappában):

    py -m pip install pyyaml
    py tests/test_checker.py
    py src/checker.py fixtures/invalid_missing_target
    py src/checker.py "<Copy Path-szal kimásolt útvonal>\modules\default"

Mit ellenőriz: YAML-szintaxis, jelenet `id`, duplikált `id`, `startScene` létezése, `go-to-scene` célok létezése (beágyazott `multiple`-lel együtt), elérhetőség a kezdőjelenetből, befejezés-jelöltek.

Mit NEM: feltételek, változók, tárgyak, statok, `locales`, képek, karakterfájlok.

Fontos: ez a saját szűk részhalmaz-ellenőrzőnk, nem az Axiom hivatalos validátora.

Tanulság: a példa-modulokon a hibás kimenet (elírt `ending-gooood` + elérhetetlen `ending-good`) a VÁRT eredmény.

## 5. Döntések

- Külön AxiomAI projekt, az Axiom belsejét nem módosítjuk.
- Először egyszerű jelenetgráf, utána változók/flagek, végül tárgyak és statok.
- Egy LLM-mel indulunk; saját modellt nem tanítunk.
- A kézzel/beszélgetésből generált minták fejlesztési anyagok, nem keverjük a fő kísérlet adataival.
- Az A és B generálási konfiguráció épül először; C, majd D később.

## 6. Következő lépések

1. [ ] Futtatás a saját `default` modulon; a JSON `issues` listájának rögzítése itt.
2. [ ] Az eredmények értelmezése: valódi hiba vs. az ellenőrző korlátja.
3. [ ] A nyitott kérdések (3. pont) közül a statösszehasonlítás tesztelése az Axiomban.
4. [ ] Feltételek és változók értelmezése az ellenőrzőben (állapottér első verziója).
5. [ ] Első LLM-prompt és generálási feladat (5 jelenetes egyszerű történet).
6. [ ] Mutációs mini-benchmark: jó modulból szándékosan hibás változatok.

## 7. Mérföldkövek (a kutatási tervből)

| Dátum | Cél |
|---|---|
| 2026-12-13 | Analizátor MVP (kapu) – csúszásban, az alap viszont megvan |
| 2027-01-17 | Teljes pipeline egy mintán |
| 2027-01-28 | Köztes bemutató |
| 2027-02-08 – 02-21 | Fő adatfelvétel (240 futás) |
| 2027-03-15 | TDK / végső csomag |

## 8. Napló

| Dátum | Mi történt | Eredmény / megjegyzés |
|---|---|---|
| 2026-11-17 | Állapotfelmérés indítása | Kiderült: csak YAML-szerkesztés van, kézi tartalomkészítés. |
| 2026-11-24 | Eredeti demó mintái | Tárgy, stat, karakter, feltételek, akciók dokumentálva. |
| 2026-11-29 | Python 3.12.6 megerősítve | Ellenőrző v0.1 elkészült. |
| 2026-12-13 | Ellenőrző a gépen | 5 teszt OK; példamodulon a várt hibajelzés. Saját modulon még futtatandó. |
|  |  |  |
