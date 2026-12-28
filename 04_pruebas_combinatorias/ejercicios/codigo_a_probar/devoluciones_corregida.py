def se_admite(dias, abierto, personalizado, socio, defectuoso):
    por_plazo = not abierto and not personalizado and dias <= 14
    por_socio = socio and not personalizado and dias <= 30
    por_garantia = defectuoso and dias <= 3 * 365
    return por_plazo or por_socio or por_garantia
