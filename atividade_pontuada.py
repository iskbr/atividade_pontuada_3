# ISAAC WILLIAM SANTOS RIBEIRO
# NATANAEL DA CONCEIÇÃO SANTOS

import os
from dataclasses import dataclass
os.system("cls")

# CLASSE PARA ARMAZENAR UMA RESERVA
@dataclass
# Classe para armazenar cada reserva
class Reserva:
    def __init__(self, numero_aviao, nome_passageiro):
        # Número do avião reservado
        self.numero_aviao = numero_aviao
        # Nome do passageiro da reserva
        self.nome_passageiro = nome_passageiro

# Função para verificar se uma lista está vazia
def lista_vazia(lista):
    return not lista  # True se lista estiver vazia, False caso haja elementos

# Listas principais do sistema
lista_aviao = []        # Lista que vai armazenar os números dos aviões
lista_assentos = []     # Lista que vai armazenar os assentos disponíveis para cada avião
lista_reservas = []     # Lista que vai armazenar as reservas como objetos da classe Reserva
LIMITE_RESERVAS = 20    # Limite máximo de reservas globais

# Função para registrar os números dos aviões
def registrar_avioes():
    lista_aviao.clear()  # Limpa qualquer dado antigo
    print("\n--- REGISTRAR NÚMEROS DOS AVIÕES ---")
    for i in range(4):  # Precisamos de 4 aviões
        numero = int(input(f"Digite o número do avião {i + 1}: "))  # Solicita número do avião
        lista_aviao.append(numero)  # Adiciona na lista de aviões
    print("Aviões registrados com sucesso!")

# Função para registrar assentos para cada avião
def registrar_assentos():
    if lista_vazia(lista_aviao):
        # Se ainda não houver aviões cadastrados, não podemos registrar assentos
        print("Primeiro registre os aviões na opção 1!")
        return

    lista_assentos.clear()  # Limpa a lista antiga de assentos
    print("\n--- REGISTRAR ASSENTOS ---")
    for numero_aviao in lista_aviao:
        assentos_disponiveis = int(input(f"Assentos disponíveis para o avião {numero_aviao}: "))
        lista_assentos.append(assentos_disponiveis)  # Adiciona os assentos na lista
    print("Assentos registrados com sucesso!")

# Função para criar uma nova reserva
def criar_reserva():
    if len(lista_reservas) >= LIMITE_RESERVAS:
        # Não permite novas reservas se atingir o limite
        print("Limite máximo de reservas atingido!")
        return

    if lista_vazia(lista_aviao):
        # Não é possível reservar se não houver aviões
        print("Nenhum avião cadastrado ainda!")
        return
    if lista_vazia(lista_assentos):
        # Não é possível reservar se os assentos ainda não foram registrados
        print("Primeiro registre os assentos disponíveis na opção 2!")
        return

    # Mostrar aviões disponíveis e assentos
    print("\nAviões disponíveis para reserva:")
    for numero_aviao, assentos_disponiveis in zip(lista_aviao, lista_assentos):
        print(f"Avião número: {numero_aviao} | Assentos disponíveis: {assentos_disponiveis}")

    # Solicita ao usuário qual avião deseja reservar
    numero_aviao_escolhido = int(input("Informe o número do avião que deseja reservar: "))
    if numero_aviao_escolhido not in lista_aviao:
        print("Este avião não existe!")  # Valida existência do avião
        return

    indice_aviao = lista_aviao.index(numero_aviao_escolhido)  # Descobre o índice do avião na lista
    if lista_assentos[indice_aviao] <= 0:
        print("Não há assentos disponíveis para este avião!")  # Verifica assentos
        return

    # Solicita nome do passageiro
    nome_passageiro = input("Informe o nome do passageiro: ")
    # Cria uma reserva e adiciona na lista de reservas
    lista_reservas.append(Reserva(numero_aviao_escolhido, nome_passageiro))
    # Reduz 1 do número de assentos disponíveis
    lista_assentos[indice_aviao] -= 1
    print("Reserva realizada com sucesso!")

# Função para consultar reservas por avião
def consultar_por_aviao():
    if lista_vazia(lista_reservas):
        print("Não há reservas realizadas!")  # Não há reservas para mostrar
        return

    numero_aviao_consulta = int(input("Informe o número do avião: "))
    if numero_aviao_consulta not in lista_aviao:
        print("Este avião não existe!")  # Valida se o avião existe
        return

    encontrou_reserva = False  # Flag para verificar se há reservas
    print(f"\n--- Reservas para o avião {numero_aviao_consulta} ---")
    for reserva_atual in lista_reservas:
        if reserva_atual.numero_aviao == numero_aviao_consulta:
            print(f"- Passageiro: {reserva_atual.nome_passageiro}")
            encontrou_reserva = True

    if not encontrou_reserva:
        print("Não há reservas realizadas para este avião!")

# Função para consultar reservas por passageiro
def consultar_por_passageiro():
    if lista_vazia(lista_reservas):
        print("Não há reservas realizadas!")  # Não há reservas para mostrar
        return

    nome_passageiro_consulta = input("Informe o nome do passageiro: ")
    encontrou_reserva = False
    print(f"\n--- Reservas para o passageiro {nome_passageiro_consulta} ---")
    for reserva_atual in lista_reservas:
        if reserva_atual.nome_passageiro.lower() == nome_passageiro_consulta.lower():
            print(f"- Avião número: {reserva_atual.numero_aviao}")
            encontrou_reserva = True

    if not encontrou_reserva:
        print("Não há reservas realizadas para este passageiro!")

# Função para cancelar uma reserva
def cancelar_reserva():
    if lista_vazia(lista_reservas):
        print("Não há reservas para cancelar!")  # Sem reservas, nada a cancelar
        return

    nome_passageiro_cancelar = input("Informe o nome do passageiro a cancelar: ")
    numero_aviao_cancelar = int(input("Informe o número do avião da reserva: "))

    # Percorre todas as reservas procurando a correta
    for reserva_atual in lista_reservas:
        if (reserva_atual.nome_passageiro.lower() == nome_passageiro_cancelar.lower()
                and reserva_atual.numero_aviao == numero_aviao_cancelar):
            lista_reservas.remove(reserva_atual)  # Remove a reserva
            indice_aviao = lista_aviao.index(numero_aviao_cancelar)
            lista_assentos[indice_aviao] += 1  # Libera o assento
            print("Reserva cancelada com sucesso!")
            return

    print("Reserva não encontrada.")

# Loop principal do menu
while True:
    print("\n=== MENU SWEET FLIGHT ===")
    print("1 - Registrar números dos aviões")
    print("2 - Registrar assentos dos aviões")
    print("3 - Reservar passagem aérea")
    print("4 - Consultar reservas por avião")
    print("5 - Consultar reservas por passageiro")
    print("6 - Cancelar reserva")
    print("7 - Encerrar sistema")

    opcao_escolhida = int(input("Escolha uma opção: "))

    match opcao_escolhida:
        case 1:
            registrar_avioes()
        case 2:
            registrar_assentos()
        case 3:
            criar_reserva()
        case 4:
            consultar_por_aviao()
        case 5:
            consultar_por_passageiro()
        case 6:
            cancelar_reserva()
        case 7:
            print("Sistema encerrado. Até logo!")
            break
        case _:
            print("Opção inválida! Tente novamente.")
