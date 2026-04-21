class Cliente:
    def __init__(self, n, fone):
        self._nome = n
        self._telefone = fone

    # Agora estão fora do __init__, pertencem à classe
    def get_nome(self):
        return self._nome

    def get_telefone(self):
        return self._telefone

    def set_nome(self, nome):
        self._nome = nome

    def set_telefone(self, telefone):
        self._telefone = telefone