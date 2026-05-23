from impostos import ICMS, ISS

class Calculador_de_impostos(object):
    def realiza_calculo(self, orcamento, imposto):
        if not imposto:
            return "Imposto nao informado"
        if not orcamento:
            return "Orcamento nao informado"
        
        # QUANTO + TIPO DE IMPOSTO + LINHA DE CODIGO
        # if imposto == "ISS":
        #     imposto_calculado = calcula_ISS(orcamento)
        # if imposto == "ICMS":
        #     imposto_calculado = calcula_ICMS(orcamento)

        imposto_calculado = imposto.calcula(orcamento)
        
        print(imposto_calculado)
            


if __name__ == '__main__':
    from orcamento import Orcamento

    calculador = Calculador_de_impostos()
    orcamento = Orcamento(500)
    calculador.realiza_calculo(orcamento, ISS())
    calculador.realiza_calculo(orcamento, ICMS())