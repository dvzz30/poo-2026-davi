class Pessoa:
    def __init__(self, nome, cpf, mensalidade_base):
        self._nome = nome
        self._cpf = cpf
        self._mensalidade_base = mensalidade_base

    @property
    def nome(self):
        return self._nome

    @property
    def cpf(self):
        return self._cpf

    def calcular_pagamento(self):
        return self._mensalidade_base


class Aluno(Pessoa):
    def __init__(self, nome, cpf, mensalidade_base, nota_desempenho):
        super().__init__(nome, cpf, mensalidade_base)
        self._nota_desempenho = nota_desempenho

    def calcular_pagamento(self):
        valor = super().calcular_pagamento()
        if self._nota_desempenho >= 9.0:
            valor *= 0.80  # desconto de 20% por mérito acadêmico
        return valor


class Professor(Pessoa):
    def __init__(self, nome, cpf, mensalidade_base, horas_extras):
        super().__init__(nome, cpf, mensalidade_base)
        self._horas_extras = horas_extras

    def calcular_pagamento(self):
        return super().calcular_pagamento() + (self._horas_extras * 40.00)



def exibir_relatorio_financeiro(pessoa):
    print("-" * 40)
    print(f"Nome: {pessoa.nome}")
    print(f"CPF: {pessoa.cpf}")
    print(f"Valor final: R$ {pessoa.calcular_pagamento():.2f}")
    print("-" * 40)



def ler_float_positivo(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor > 0:
                return valor
            print("Erro: o valor deve ser maior que zero.")
        except ValueError:
            print("Erro: digite um número válido.")


def ler_int_positivo(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor >= 0:
                return valor
            print("Erro: o valor não pode ser negativo.")
        except ValueError:
            print("Erro: digite um número inteiro válido.")


def main():
    try:
        print("=== SISTEMA ACADÊMICO ===")
        print("1 - Aluno")
        print("2 - Professor")
        opcao = input("Escolha o tipo de pessoa: ").strip()

        nome = input("Nome: ").strip()
        cpf = input("CPF: ").strip()
        mensalidade = ler_float_positivo("Mensalidade base (R$): ")

        if opcao == "1":
            nota = ler_float_positivo("Nota de desempenho: ")
            pessoa = Aluno(nome, cpf, mensalidade, nota)
        elif opcao == "2":
            horas = ler_int_positivo("Horas extras: ")
            pessoa = Professor(nome, cpf, mensalidade, horas)
        else:
            raise ValueError("Opção inválida no menu.")

        exibir_relatorio_financeiro(pessoa)
        print("Relatório gerado com sucesso!")

    except ValueError as erro:
        print(f"Relatório interrompido: {erro}")
    except KeyboardInterrupt:
        print("\nRelatório interrompido pelo usuário.")
    finally:
        print("Execução finalizada.")


if __name__ == "__main__":
    main() 
