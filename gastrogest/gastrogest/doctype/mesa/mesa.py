# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Mesa(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		capacidad: DF.Int
		estado: DF.Literal["Libre", "Ocupada", "Reservada"]
		numero_mesa: DF.Int
		pin: DF.Data | None
	# end: auto-generated types
	pass
