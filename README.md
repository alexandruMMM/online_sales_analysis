# Online Sales Analysis

Proiect Python (OOP) pentru gestionarea produselor unui magazin online și a coșului unui client.

## Clase

- **Product** (`product.py`): atributele `name`, `price`, `quantity`; afișează informațiile produsului și actualizează cantitatea.
- **ProductManager** (`product_manager.py`): păstrează lista de produse; adaugă, afișează și elimină produse după nume; calculează valoarea totală a inventarului.
- **Cart** (`cart.py`): păstrează produsele din coș în `cart_items`; adaugă produse, afișează conținutul și calculează suma de plată.

## Rulare

```bash
python main.py
```

Scriptul adaugă 4 produse, pune în coș 3 alese aleatoriu și afișează totalul de plată.