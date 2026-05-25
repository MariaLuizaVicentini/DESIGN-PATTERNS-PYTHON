from desconto import Desconto_por_cinco_itens, Desconto_por_mais_de_quinhentos_reais

class Calculador_de_descontos(object):
    def calcula(self, orcamento):
        desconto = Desconto_por_cinco_itens().calcula(orcamento)
        if desconto == 0:
            desconto = Desconto_por_mais_de_quinhentos_reais().calcula(orcamento)
        return desconto



if __name__ == '__main__':
    from orcamento import Orcamento, Item

    orcamento = Orcamento()
    orcamento.adiciona_item(Item('ITEM - 1', 100))
    orcamento.adiciona_item(Item('ITEM - 2', 50))
    orcamento.adiciona_item(Item('ITEM - 3', 400))

    print(f"Valor atual do orcamento: {orcamento.valor}")

    calculador = Calculador_de_descontos()

    desconto = calculador.calcula(orcamento)

    print(f"Desconto calculado: {desconto:.2f}")