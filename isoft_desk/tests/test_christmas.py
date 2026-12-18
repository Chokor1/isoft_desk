import unittest

import frappe

from isoft_desk.activation import _christmas_dates


def settings_doc(**values):
	"""An unsaved copy: the site's own settings are never written."""
	doc = frappe.new_doc("Isoft Desk Settings")
	doc.update(values)
	return doc


class TestChristmasMode(unittest.TestCase):
	def test_off_sends_nothing(self):
		doc = settings_doc(christmas_enabled=0, christmas_from="2026-12-01", christmas_to="2027-01-06")
		self.assertIsNone(_christmas_dates(doc))

	def test_on_sends_both_dates_as_text(self):
		doc = settings_doc(christmas_enabled=1, christmas_from="2026-12-01", christmas_to="2027-01-06")
		self.assertEqual(_christmas_dates(doc), {"from": "2026-12-01", "to": "2027-01-06"})

	def test_no_dates_means_december_every_year(self):
		doc = settings_doc(christmas_enabled=1, christmas_from=None, christmas_to=None)
		self.assertEqual(_christmas_dates(doc), {"from": "12-01", "to": "12-31"})
		doc.validate()

	def test_new_sites_have_it_on(self):
		self.assertEqual(frappe.new_doc("Isoft Desk Settings").christmas_enabled, 1)

	def test_dates_come_in_pairs_and_in_order(self):
		with self.assertRaises(frappe.ValidationError):
			settings_doc(christmas_enabled=1, christmas_from="2026-12-01").validate()
		with self.assertRaises(frappe.ValidationError):
			settings_doc(christmas_enabled=1, christmas_from="2027-01-06", christmas_to="2026-12-01").validate()
		settings_doc(christmas_enabled=1, christmas_from="2026-12-25", christmas_to="2026-12-25").validate()
