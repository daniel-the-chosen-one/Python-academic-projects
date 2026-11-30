"""
Prova Prática (PP) - Questão 4 - POO (Prof. Barbosa)
Tema: Jogo de RPG de fantasia.

Entidades (3 classes):
    - Personagem  -> superclasse ABSTRATA (herda de ABC)
    - Guerreiro   -> subclasse concreta
    - Mago        -> subclasse concreta

Este arquivo contém apenas as classes. O método main está em main.py.
"""
from abc import ABC, abstractmethod


# ======================================================================
# SUPERCLASSE ABSTRATA
# ======================================================================
class Personagem(ABC):
    """Personagem genérico do jogo. Não pode ser instanciado diretamente."""

    # Item 3: construtor com 3 atributos comuns (nome, vida, nivel)
    #         e atributos com valor default (vida=100, nivel=1).
    def __init__(self, nome, vida=100, nivel=1):
        # Usamos os sets no construtor para que a validação também valha aqui.
        self.set_nome(nome)
        self.set_vida(vida)
        self.set_nivel(nivel)

    # ---------------- Item 4: GETS ----------------
    def get_nome(self):
        return self.__nome

    def get_vida(self):
        return self.__vida

    def get_nivel(self):
        return self.__nivel

    # ---------------- Item 5: SETS (com validação) ----------------
    def set_nome(self, nome):
        if not isinstance(nome, str) or nome.strip() == "":
            raise ValueError("O nome do personagem não pode ser vazio.")
        self.__nome = nome.strip()

    def set_vida(self, vida):
        if vida < 0:
            raise ValueError("A vida não pode ser negativa.")
        self.__vida = vida

    def set_nivel(self, nivel):
        if nivel < 1 or nivel > 50:
            raise ValueError("O nível deve estar entre 1 e 50.")
        self.__nivel = nivel

    # ---------------- Item 6: MÉTODO ABSTRATO ----------------
    @abstractmethod
    def atacar(self):
        """Cada tipo de personagem ataca de um jeito. Retorna o dano causado."""
        pass

    # ---------------- Item 7: MÉTODOS FUNCIONAIS ----------------
    def esta_vivo(self):
        return self.__vida > 0

    def receber_dano(self, dano):
        """Diminui a vida do personagem (nunca abaixo de zero)."""
        if dano < 0:
            raise ValueError("O dano não pode ser negativo.")
        self.__vida = max(0, self.__vida - dano)
        return self.__vida

    def curar(self, quantidade):
        """Aumenta a vida do personagem (somente se ele estiver vivo)."""
        if not self.esta_vivo():
            print(f"{self.__nome} está derrotado e não pode ser curado.")
            return self.__vida
        if quantidade < 0:
            raise ValueError("A cura não pode ser negativa.")
        self.__vida += quantidade
        return self.__vida

    def subir_nivel(self):
        """Sobe 1 nível e ganha 10 pontos de vida de bônus."""
        if self.__nivel >= 50:
            print(f"{self.__nome} já está no nível máximo.")
            return self.__nivel
        self.__nivel += 1
        self.__vida += 10
        return self.__nivel

    def exibir_status(self):
        situacao = "vivo" if self.esta_vivo() else "derrotado"
        print(f"[{self.__class__.__name__}] {self.__nome} | "
              f"Nível {self.__nivel} | Vida {self.__vida} ({situacao})")


# ======================================================================
# SUBCLASSE 1: GUERREIRO
# ======================================================================
class Guerreiro(Personagem):
    # Item 9: 3 atributos específicos (forca, armadura, arma),
    #         com defaults (armadura=5, arma="Espada"); vida/nivel também têm default.
    def __init__(self, nome, forca, armadura=5, arma="Espada", vida=120, nivel=1):
        super().__init__(nome, vida, nivel)
        self.set_forca(forca)
        self.set_armadura(armadura)
        self.set_arma(arma)

    # ---------------- Item 10: GETS ----------------
    def get_forca(self):
        return self.__forca

    def get_armadura(self):
        return self.__armadura

    def get_arma(self):
        return self.__arma

    # ---------------- Item 11: SETS (com validação) ----------------
    def set_forca(self, forca):
        if forca <= 0:
            raise ValueError("A força deve ser maior que zero.")
        self.__forca = forca

    def set_armadura(self, armadura):
        if armadura < 0:
            raise ValueError("A armadura não pode ser negativa.")
        self.__armadura = armadura

    def set_arma(self, arma):
        if not isinstance(arma, str) or arma.strip() == "":
            raise ValueError("A arma não pode ser vazia.")
        self.__arma = arma.strip()

    # ---------------- Item 12: sobrescrita do método abstrato ----------------
    def atacar(self):
        dano = self.__forca * 2 + self.get_nivel() * 3
        print(f"{self.get_nome()} golpeia com {self.__arma} e causa {dano} de dano!")
        return dano

    # ---------------- Item 12: método concreto funcional ----------------
    def defender(self, dano_recebido):
        """A armadura absorve parte do dano antes de ele atingir a vida."""
        dano_real = max(0, dano_recebido - self.__armadura)
        self.receber_dano(dano_real)
        print(f"{self.get_nome()} se defende: armadura absorveu "
              f"{dano_recebido - dano_real} e ele sofreu {dano_real} de dano.")
        return dano_real

    # Estende o método da superclasse com informações próprias
    def exibir_status(self):
        super().exibir_status()
        print(f"    Força {self.__forca} | Armadura {self.__armadura} | Arma {self.__arma}")


# ======================================================================
# SUBCLASSE 2: MAGO
# ======================================================================
class Mago(Personagem):
    ELEMENTOS_VALIDOS = ("Fogo", "Gelo", "Raio")
    CUSTO_FEITICO = 10

    # Item 9: 3 atributos específicos (poder_magico, mana, elemento),
    #         com defaults (mana=100, elemento="Fogo"); vida/nivel também têm default.
    def __init__(self, nome, poder_magico, mana=100, elemento="Fogo", vida=80, nivel=1):
        super().__init__(nome, vida, nivel)
        self.set_poder_magico(poder_magico)
        self.set_mana(mana)
        self.set_elemento(elemento)

    # ---------------- Item 10: GETS ----------------
    def get_poder_magico(self):
        return self.__poder_magico

    def get_mana(self):
        return self.__mana

    def get_elemento(self):
        return self.__elemento

    # ---------------- Item 11: SETS (com validação) ----------------
    def set_poder_magico(self, poder_magico):
        if poder_magico <= 0:
            raise ValueError("O poder mágico deve ser maior que zero.")
        self.__poder_magico = poder_magico

    def set_mana(self, mana):
        if mana < 0:
            raise ValueError("A mana não pode ser negativa.")
        self.__mana = mana

    def set_elemento(self, elemento):
        if elemento not in Mago.ELEMENTOS_VALIDOS:
            raise ValueError(f"Elemento inválido. Use um destes: {Mago.ELEMENTOS_VALIDOS}")
        self.__elemento = elemento

    # ---------------- Item 12: sobrescrita do método abstrato ----------------
    def atacar(self):
        if self.__mana < Mago.CUSTO_FEITICO:
            print(f"{self.get_nome()} está sem mana suficiente para lançar o feitiço!")
            return 0
        self.__mana -= Mago.CUSTO_FEITICO
        dano = self.__poder_magico * 3 + self.get_nivel() * 2
        print(f"{self.get_nome()} lança um feitiço de {self.__elemento} e causa {dano} de dano! "
              f"(mana restante: {self.__mana})")
        return dano

    # ---------------- Item 12: método concreto funcional ----------------
    def meditar(self):
        """Recupera 20 pontos de mana."""
        self.__mana += 20
        print(f"{self.get_nome()} medita e recupera mana (agora: {self.__mana}).")
        return self.__mana

    def exibir_status(self):
        super().exibir_status()
        print(f"    Poder mágico {self.__poder_magico} | Mana {self.__mana} | Elemento {self.__elemento}")
