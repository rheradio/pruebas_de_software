def acceso_permitido(empleado, minuto, dia, codigo, auditor):
    en_horario = 9 * 60 <= minuto <= 17 * 60
    laborable = dia <= 6  # 1 = lunes, ..., 7 = domingo
    return (
        (empleado and en_horario and laborable)
        or (empleado and codigo)
        or (auditor and en_horario)
    )
