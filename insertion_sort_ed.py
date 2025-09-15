
import time

class Node:
    def __init__(self, numero):
        self.valor = numero
        self.next = None
        self.prev = None

class Lista:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_valor(self, valor):
        novo_no = Node(valor)
        if self.head is None:
            self.head = novo_no
            self.tail = novo_no
        else:
            self.tail.next = novo_no
            novo_no.prev = self.tail
            self.tail = novo_no

    def imprime_lista(self):
        if self.head is None:
            print("A lista está vazia.")
        else:
            atual = self.head
            while atual is not None:
                print(f"Valor: {atual.valor}")
                atual = atual.next

    def ordena_insertion(self):
        # Casos base: lista vazia ou com apenas um elemento
        if self.head is None or self.head.next is None:
            return

        # Começa a partir do segundo elemento
        atual = self.head.next
        while atual is not None:
            chave = atual.valor  # Valor a ser posicionado
            mover = atual.prev   # Ponteiro para comparar com elementos anteriores

            # Move elementos maiores que a chave para a direita
            while mover is not None and mover.valor > chave:
                mover.next.valor = mover.valor  # Desloca valor para direita
                mover = mover.prev              # Move para o elemento anterior

            # Insere a chave na posição correta
            if mover is None:
                self.head.valor = chave  # Chave é o menor elemento
            else:
                mover.next.valor = chave  # Insere após o elemento menor ou igual

            atual = atual.next  # Avança para o próximo elemento

# Teste do algoritmo
lista_desordenada = [13, 95, 119, 184, 96, 102, 21, 48, 137, 57, 99, 5, 45, 170, 154, 146]
lista = Lista()
for numero in lista_desordenada:
    lista.add_valor(numero)

print("Lista Desordenada:")
lista.imprime_lista()

lista.ordena_insertion()

print("Lista Ordenada com Insertion Sort:")
lista.imprime_lista()