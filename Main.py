from Conta import Conta


class Main:
    pass

from Cliente import Cliente
from Conta import Conta


c1 = Cliente("João", "2322423-3232")
conta = Conta(c1.get_nome(), 6565, 0)

conta.deposita(100)
conta.saque(60)
conta.extrato()