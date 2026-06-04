# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Reserva(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		cliente: DF.Data | None
		correo: DF.Data
		fecha_y_hora: DF.Date | None
		hora_de_reserva: DF.Literal["13:00", "13:30", "15:00", "15:30"]
		mesa: DF.Link | None
		numero_de_personas: DF.Int
		telefono: DF.Phone | None
	# end: auto-generated types
	pass
