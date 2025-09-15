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

    def ordena_merge(self):
        # Inicia a ordenação merge sort
        self.head = self._merge_sort(self.head)
        
        # Atualiza tail e ponteiros prev após ordenação
        atual = self.head
        prev = None
        while atual:
            atual.prev = prev  # Corrige ponteiro anterior
            prev = atual
            if atual.next is None:
                self.tail = atual  # Atualiza tail
            atual = atual.next

    def _merge_sort(self, head):
        # Caso base: lista vazia ou com um elemento
        if head is None or head.next is None:
            return head

        # Divide a lista em duas metades
        meio = self._divide(head)
        
        # Ordena recursivamente cada metade
        esquerda = self._merge_sort(head)
        direita = self._merge_sort(meio)

        # Combina as duas metades ordenadas
        return self._merge(esquerda, direita)

    def _divide(self, head):
        # Usa a técnica do ponteiro rápido e lento para encontrar o meio
        lento = head
        rapido = head

        while rapido.next and rapido.next.next:
            lento = lento.next
            rapido = rapido.next.next

        meio = lento.next  # Segunda metade da lista
        lento.next = None  # Divide a lista
        if meio:
            meio.prev = None  # Remove ponteiro anterior
        return meio

    def _merge(self, esquerda, direita):
        # Casos base: uma das listas está vazia
        if esquerda is None:
            return direita
        if direita is None:
            return esquerda

        # Escolhe o menor valor entre os dois elementos
        if esquerda.valor <= direita.valor:
            resultado = esquerda
            # Combina recursivamente o restante
            resultado.next = self._merge(esquerda.next, direita)
            if resultado.next:
                resultado.next.prev = resultado  # Corrige ponteiro anterior
        else:
            resultado = direita
            resultado.next = self._merge(esquerda, direita.next)
            if resultado.next:
                resultado.next.prev = resultado  # Corrige ponteiro anterior

        resultado.prev = None
        return resultado

# Teste do algoritmo
lista_desordenada = [13, 95, 119, 184, 96, 102, 21, 48, 137, 57, 99, 5, 45, 170, 154, 146]
lista = Lista()
for numero in lista_desordenada:
    lista.add_valor(numero)

print("Lista Desordenada:")
lista.imprime_lista()

lista.ordena_merge()
print("Lista Ordenada com Merge Sort:")
lista.imprime_lista()