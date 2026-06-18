from datetime import date


# ========= Datenbasis =========
books = [
    {"id": 1, "title": "Python Basics", "category": "Programming", "available": True},
    {"id": 2, "title": "SQL Starter", "category": "Database", "available": True},
    {"id": 3, "title": "Clean Code", "category": "Programming", "available": False},
]

loans = [
    {"book_id": 3, "borrower": "Max", "year": 2026}
]


# ========= TODO-Funktionen =========

def find_book_by_id(book_id: int) -> dict:
    if not isinstance(book_id, int):
        raise ValueError("Buch id muss ein int sein")

    for book in books:
        if book["id"] == book_id:
            return book

    raise ValueError("Buch nicht gefunden")


def list_available_books() -> list:
    available_books = []
    for book in books:
        if book["available"] is True:
            available_books.append(book)
    return available_books


def borrow_book(book_id: int, borrower: str) -> str:
    book = find_book_by_id(book_id)

    borrower = borrower.strip()
    if borrower == "":
        raise ValueError("Name darf nicht leer sein")

    if " " in borrower:
        raise ValueError("Name darf keine Leerzeichen enthalten")

    if not borrower.isalpha():
        raise ValueError("Name darf nur Buchstaben enthalten")

    if book["available"] is False:
        raise ValueError("Buch ist bereits ausgeliehen")

    book["available"] = False
    loans.append({"book_id": book_id, "borrower": borrower, "year": date.today().year})

    return "Buch ausgeliehen: " + book["title"] + " an " + borrower


def return_book(book_id: int) -> str:
    book = find_book_by_id(book_id)

    if book["available"] is True:
        raise ValueError("Buch ist nicht ausgeliehen")

    book["available"] = True

    for loan in loans:
        if loan["book_id"] == book_id:
            loans.remove(loan)
            break

    return "Buch zurückgegeben: " + book["title"]


def count_books_by_category(category: str) -> int:
    category = category.strip()

    if category == "":
        raise ValueError("Kategorie darf nicht leer sein")

    count = 0

    for book in books:
        if book["category"].lower() == category.lower():
            count += 1

    return count


# ========= Prüfer =========

class Testfehler(AssertionError):
    pass


class Pruefer:
    def __init__(self):
        self.ok = 0
        self.fail = 0

    def _ok(self, msg):
        self.ok += 1
        print(f"✔ {msg}")

    def run(self):
        print("=== Starte Tests ===\n")

        try:
            book = find_book_by_id(1)
            if book["title"] != "Python Basics":
                raise Testfehler("find_book_by_id liefert falsches Buch")
            self._ok("find_book_by_id gültige ID")

            for bad in ["1", 1.5, None]:
                try:
                    find_book_by_id(bad)
                    raise Testfehler("find_book_by_id hätte ValueError werfen müssen")
                except ValueError:
                    pass
            self._ok("find_book_by_id ungültige Typen")

            try:
                find_book_by_id(999)
                raise Testfehler("Nicht vorhandene ID hätte ValueError werfen müssen")
            except ValueError:
                pass
            self._ok("find_book_by_id nicht vorhandene ID")

            available = list_available_books()
            if not isinstance(available, list):
                raise Testfehler("list_available_books muss Liste liefern")
            if len(available) != 2:
                raise Testfehler("Es sollten am Anfang 2 Bücher verfügbar sein")
            self._ok("list_available_books")

            msg = borrow_book(1, "Nina")
            if msg != "Buch ausgeliehen: Python Basics an Nina":
                raise Testfehler("borrow_book Rückgabe falsch")
            if find_book_by_id(1)["available"] is not False:
                raise Testfehler("Buch wurde nicht auf ausgeliehen gesetzt")
            self._ok("borrow_book gültig")

            try:
                borrow_book(1, "Tom")
                raise Testfehler("Bereits ausgeliehenes Buch hätte ValueError werfen müssen")
            except ValueError:
                pass
            self._ok("borrow_book verhindert doppelte Ausleihe")

            for bad_name in ["", "Max3", "Nina!", "   "]:
                try:
                    borrow_book(2, bad_name)
                    raise Testfehler("Ungültiger Name hätte ValueError werfen müssen")
                except ValueError:
                    pass
            self._ok("borrow_book Namensprüfung")

            msg = return_book(1)
            if msg != "Buch zurückgegeben: Python Basics":
                raise Testfehler("return_book Rückgabe falsch")
            if find_book_by_id(1)["available"] is not True:
                raise Testfehler("Buch wurde nicht verfügbar gesetzt")
            self._ok("return_book gültig")

            try:
                return_book(1)
                raise Testfehler("Nicht ausgeliehenes Buch hätte ValueError werfen müssen")
            except ValueError:
                pass
            self._ok("return_book verhindert falsche Rückgabe")

            count = count_books_by_category("programming")
            if count != 2:
                raise Testfehler("Kategorie-Zählung falsch")
            self._ok("count_books_by_category")

            print("\n✅ Alle Tests bestanden.")

        except Testfehler as e:
            self.fail += 1
            print(f"\n✘ Testfehler: {e}")


if __name__ == "__main__":
    Pruefer().run()