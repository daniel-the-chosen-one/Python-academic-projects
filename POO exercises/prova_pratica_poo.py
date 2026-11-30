# Prova Prática - Programação Orientada a Objetos
# Questão 1

class Produto:
    def __init__(self, nome, preco, quantidade, codigo):
        self.__nome = nome              # string
        self.__preco = float(preco)     # float
        self.__quantidade = int(quantidade)  # int
        self.__codigo = int(codigo)     # int

    # Métodos GET
    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_quantidade(self):
        return self.__quantidade

    def get_codigo(self):
        return self.__codigo

    # Métodos SET
    def set_nome(self, nome):
        self.__nome = nome

    def set_preco(self, preco):
        self.__preco = float(preco)

    def set_quantidade(self, quantidade):
        self.__quantidade = int(quantidade)

    def set_codigo(self, codigo):
        self.__codigo = int(codigo)

    # Método funcional: aumenta um atributo numérico
    def aumentar_quantidade(self, valor):
        self.__quantidade += int(valor)

    # Método funcional criado para o sistema
    def calcular_valor_estoque(self):
        return self.__preco * self.__quantidade

    def exibir_dados(self):
        print("\n--- DADOS DO PRODUTO ---")
        print("Nome:", self.__nome)
        print("Preço: R$", self.__preco)
        print("Quantidade:", self.__quantidade)
        print("Código:", self.__codigo)
        print("Valor total em estoque: R$", self.calcular_valor_estoque())


def main():
    # Instanciando três objetos
    produto1 = Produto("Teclado", 150.50, 10, 101)
    produto2 = Produto("Mouse", 80.00, 15, 102)
    produto3 = Produto("Monitor", 900.00, 5, 103)

    # Exibindo os dados iniciais
    produto1.exibir_dados()
    produto2.exibir_dados()
    produto3.exibir_dados()

    # Pedindo ao usuário o valor do aumento
    aumento = int(input("\nDigite a quantidade que deseja adicionar ao estoque do Teclado: "))

    # Chamando o método para aumentar o atributo numérico
    produto1.aumentar_quantidade(aumento)

    # Usando os métodos SET
    produto2.set_nome("Mouse Gamer")
    produto2.set_preco(95.00)
    produto2.set_quantidade(20)
    produto2.set_codigo(202)

    # Usando os métodos GET
    print("\n--- TESTE DOS MÉTODOS GET ---")
    print("Produto:", produto2.get_nome())
    print("Preço: R$", produto2.get_preco())
    print("Quantidade:", produto2.get_quantidade())
    print("Código:", produto2.get_codigo())

    # Testando novamente todos os objetos
    print("\n--- RESULTADO FINAL ---")
    produto1.exibir_dados()
    produto2.exibir_dados()
    produto3.exibir_dados()


if __name__ == "__main__":
    main()
