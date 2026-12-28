# Dentro do pacote utilidadesCeV que criamos no
# desafio111, temos um módulo chamado dado. Crie uma
# função chamada leia_dinheiro() que seja capaz de
# funcionar como a função input(), mas com uma validação
# para aceitar apenas valores que sejam monetários.
from desafio112.utilidadesCeV import moeda
from desafio112.utilidadesCeV import dado

p = dado.leiadinheiro('Digite o preço: R$')
moeda.resumo(p)
