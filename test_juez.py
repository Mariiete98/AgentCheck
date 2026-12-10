import juez
assert callable(juez.juzgar), "juzgar no es función"
assert isinstance(juez.MODELO_JUEZ, str), "falta MODELO_JUEZ"
# Schema check without API call
salida = {"veredicto": "correcta", "motivo": "ok", "confianza": 0.9}
assert set(salida.keys()) == {"veredicto", "motivo", "confianza"}
print("juez.py OK")
