"""Локальная модель чтения по учебному регистратору. Запускается без 1С."""

import unittest
from dataclasses import dataclass, replace
from datetime import datetime
from decimal import Decimal
from uuid import UUID


LIMIT = 50
DOCUMENT_TYPE = "ДокументСсылка.УчебнаяВыдача"
ACCOUNTING = "УчебныеПроводки"
STOCK = "УчебныеОстаткиМест"
STOCK_VALUE = "УчебныеЗапасыМест"
REGISTERS = (ACCOUNTING, STOCK, STOCK_VALUE)


@dataclass(frozen=True)
class Contour:
    server: str
    infobase: str
    configuration: str
    release: str


@dataclass(frozen=True)
class DocumentRef:
    type_name: str
    uuid: UUID


@dataclass(frozen=True)
class Header:
    ref: DocumentRef
    number: str
    date: datetime


@dataclass(frozen=True)
class Movement:
    registrar: DocumentRef
    line: int
    active: bool
    amount: Decimal | None = None
    item: str | None = None
    storage: str | None = None
    quantity: int = 0
    direction: int = 1


@dataclass(frozen=True)
class Selection:
    received: int
    truncated: bool
    rows: tuple[Movement, ...]


TARGET = Contour("training-1c.invalid", "TrainingRegistrarA", "УчебныйУчет", "0.0.0.1")
REGISTRAR = DocumentRef(DOCUMENT_TYPE, UUID("00000000-0000-4000-8000-000000000042"))
OTHER_REGISTRAR = DocumentRef(DOCUMENT_TYPE, UUID("00000000-0000-4000-8000-000000000043"))
HEADER = Header(REGISTRAR, "УЧ-00042", datetime(2001, 2, 3, 9, 15, 0))


class SyntheticSource:
    def __init__(self, contour=TARGET, header=HEADER, tables=None):
        self.contour = contour
        self.header = header
        self.tables = tables if tables is not None else {}
        self.reads = []

    def read_header(self, ref):
        self.reads.append(("шапка", ref))
        if self.header and self.header.ref == ref:
            return self.header
        return None

    def select_main_table(self, register, ref, limit):
        self.reads.append((register, ref))
        rows = (row for row in self.tables.get(register, ()) if row.registrar == ref)
        return tuple(sorted(rows, key=lambda row: row.line)[:limit])


def read_movements(source, expected=TARGET, expected_header=HEADER):
    if source.contour != expected:
        raise ValueError("контур или релиз отличается от ожидаемого")

    ref = expected_header.ref
    if ref.type_name != DOCUMENT_TYPE or ref.uuid.int == 0:
        raise ValueError("требуется непустая ссылка документа ожидаемого типа")

    if source.read_header(ref) != expected_header:
        raise ValueError("шапка недоступна или её реквизиты отличаются")

    results = {}
    for register in REGISTERS:
        selected = source.select_main_table(register, ref, LIMIT + 1)
        results[register] = Selection(len(selected), len(selected) > LIMIT, selected[:LIMIT])
    return results


def totals_by_analytics(rows):
    totals = {}
    for row in rows:
        key = (row.item, row.storage)
        totals[key] = totals.get(key, 0) + row.direction * row.quantity
    return totals


class SyntheticChecks(unittest.TestCase):
    def test_foreign_contour_or_release_stops_before_reading(self):
        for contour in (
            replace(TARGET, server="training-other.invalid"),
            replace(TARGET, infobase="TrainingRegistrarB"),
            replace(TARGET, configuration="УчебныйУчетДругой"),
            replace(TARGET, release="0.0.0.2"),
        ):
            with self.subTest(contour=contour):
                source = SyntheticSource(contour=contour)
                with self.assertRaisesRegex(ValueError, "контур или релиз"):
                    read_movements(source)
                self.assertEqual(source.reads, [])

    def test_wrong_type_or_empty_ref_stops_before_header(self):
        for ref in (
            replace(REGISTRAR, type_name="ДокументСсылка.УчебныйВозврат"),
            replace(REGISTRAR, uuid=UUID(int=0)),
        ):
            with self.subTest(ref=ref):
                source = SyntheticSource()
                with self.assertRaisesRegex(ValueError, "непустая ссылка"):
                    read_movements(source, expected_header=replace(HEADER, ref=ref))
                self.assertEqual(source.reads, [])

    def test_missing_header_or_wrong_number_or_date_stops_before_registers(self):
        for header in (
            None,
            replace(HEADER, ref=OTHER_REGISTRAR),
            replace(HEADER, number="УЧ-00043"),
            replace(HEADER, date=HEADER.date.replace(second=1)),
        ):
            with self.subTest(header=header):
                source = SyntheticSource(header=header)
                with self.assertRaisesRegex(ValueError, "шапка"):
                    read_movements(source)
                self.assertEqual(source.reads, [("шапка", REGISTRAR)])

    def test_zero_rows_is_a_successful_selection(self):
        unrelated = Movement(OTHER_REGISTRAR, 1, True, amount=Decimal("99.00"))
        source = SyntheticSource(tables={register: (unrelated,) for register in REGISTERS})
        selection = read_movements(source)
        self.assertEqual(selection, {register: Selection(0, False, ()) for register in REGISTERS})
        self.assertEqual(source.reads, [(table, REGISTRAR) for table in ("шапка", *REGISTERS)])

    def test_limit_has_one_sentinel_per_register(self):
        sizes = (50, 51, 52)
        for offset in range(len(REGISTERS)):
            counts = dict(zip(REGISTERS, sizes[offset:] + sizes[:offset]))
            tables = {
                name: tuple(Movement(REGISTRAR, line, True) for line in range(size, 0, -1))
                for name, size in counts.items()
            }
            selections = read_movements(SyntheticSource(tables=tables))
            for register, size in counts.items():
                with self.subTest(register=register, size=size):
                    selection = selections[register]
                    self.assertEqual(selection.received, min(size, 51))
                    self.assertEqual(selection.truncated, size >= 51)
                    self.assertEqual([row.line for row in selection.rows], list(range(1, 51)))

    def test_zero_amounts_are_preserved_and_quantities_match_report(self):
        accounting = tuple(
            Movement(REGISTRAR, line, line != 7, amount=Decimal(amount))
            for line, amount in enumerate(
                ("0.00", "18.25", "2.75", "10.40", "21.30", "1.00", "7.20"), start=1
            )
        )
        stock = (
            Movement(REGISTRAR, 2, True, item="Т-17", storage="Зона-04", quantity=3, direction=-1),
            Movement(REGISTRAR, 4, True, item="Т-25", storage="Зона-09", quantity=5, direction=-1),
        )
        stock_value = (
            replace(stock[0], line=1, amount=Decimal("0.00")),
            replace(stock[1], line=3, amount=Decimal("18.25")),
        )
        saved_report = {("Т-17", "Зона-04"): -3, ("Т-25", "Зона-09"): -5}

        source = SyntheticSource(tables={ACCOUNTING: accounting, STOCK: stock, STOCK_VALUE: stock_value})
        results = read_movements(source)
        self.assertEqual([results[name].received for name in REGISTERS], [7, 2, 2])
        self.assertTrue(all(not result.truncated for result in results.values()))
        self.assertEqual(results[ACCOUNTING].rows, accounting)
        self.assertTrue(results[ACCOUNTING].rows[0].active)
        self.assertEqual(results[ACCOUNTING].rows[0].amount, Decimal("0.00"))
        self.assertFalse(results[ACCOUNTING].rows[-1].active)
        self.assertEqual(results[STOCK_VALUE].rows[0].amount, Decimal("0.00"))
        self.assertEqual(totals_by_analytics(results[STOCK].rows), saved_report)
        self.assertEqual(totals_by_analytics(results[STOCK_VALUE].rows), saved_report)


if __name__ == "__main__":
    unittest.main(verbosity=2)
