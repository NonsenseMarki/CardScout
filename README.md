# CardScout

App personal para mi colección de Pokémon TCG: precios en euros, álbum y escáner. Python y SQLite. En desarrollo.

> **Estado:** fase 1, recién empezada. Todavía no hay nada que instalar ni usar.

## Por qué

Es un proyecto para aprender Python y SQLite resolviendo tres molestias que tengo con las apps que uso:

- Limitan el número de cartas que puedo escanear.
- Muestran precios de Estados Unidos, no europeos.
- No me dejan montar las páginas del álbum para ver cómo quedan.

## Fases

- [ ] **1. Precios:** leer los precios de mis cartas desde TCGdex.
- [ ] **2. Base de datos:** guardarlos en SQLite y consultarlos.
- [ ] **3. Histórico:** registrar los precios cada día de forma automática.
- [ ] **4. Álbum:** gestionar la colección y diseñar sus páginas.
- [ ] **5. Avisos:** definir reglas de precio y recibir avisos por Telegram.
- [ ] **6. Móvil:** usar la app también desde el teléfono.
- [ ] **7. Escáner:** reconocer cartas con la cámara.

## Cómo funcionará

```text
TCGdex -> Python -> SQLite -> álbum y avisos
```

- **Python** pide los datos y aplica la lógica.
- **SQLite** guarda las cartas, la colección y el histórico de precios.
- **[TCGdex](https://tcgdex.dev)** aporta las fichas de las cartas y precios de Cardmarket en euros.

Los precios son orientativos: no distinguen el idioma ni el estado de cada carta.

---

Proyecto personal sin ánimo de lucro, no afiliado a Cardmarket, TCGdex ni The Pokémon Company.
