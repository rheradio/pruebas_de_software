def crea_tabla(bd):
    bd.execute("CREATE TABLE pedidos (cliente TEXT, cp TEXT, importe REAL)")
    bd.execute("CREATE INDEX por_cliente ON pedidos (cliente)")

def guarda(bd, cliente, cp, importe):
    bd.execute("INSERT INTO pedidos VALUES (?, ?, ?)", (cliente, cp, importe))

def busca(bd, cliente):
    filas = bd.execute("SELECT cp, importe FROM pedidos WHERE cliente = ?", (cliente,))
    return filas.fetchall()
