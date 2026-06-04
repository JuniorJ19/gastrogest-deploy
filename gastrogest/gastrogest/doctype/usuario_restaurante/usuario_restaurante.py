# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class UsuarioRestaurante(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		correo_electrónico: DF.Data | None
		id_empleado: DF.Data
		nombre_completo: DF.Data
		rol: DF.Literal["Camarero", "Cocinero", "Gerente"]
	# end: auto-generated types
	pass
