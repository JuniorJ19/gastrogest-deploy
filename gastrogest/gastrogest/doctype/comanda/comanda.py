# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Comanda(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.gastrogest.doctype.detalle_comanda.detalle_comanda import DetalleComanda
		from frappe.types import DF

		camarero: DF.Link | None
		mesa: DF.Link | None
		pedidos: DF.Table[DetalleComanda]
	# end: auto-generated types
	pass
