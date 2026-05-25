class Queue:
    def __init__(self, max_size= None):
            
        # Cria uma lista vazia
        
        # O max_size define o tamanho que a lista vai ter
        # Se for None, a lista não vai ter limite
        
            self.items = []
            self.max_size = max_size
    
    def enqueue(self, item):
        
        # Adiciona um item no final da fila.
        
        if self.is_full():
            raise OverflowError("A fila esta cheia")
        
        self.items.append(item)
        
    def dequeue(self):
        
        # Remove e retorna o primeiro item da lista
        
        if self.is_empty():
            raise IndexError("Não é possivel remover de uma fila vazia")
        
        return self.items.pop(0)
    
    def peek(self):
        
        # Apenas retorna o primeiro item da fila sem remover
        
        if self.is_empty():
            raise IndexError("A fila esta vazia")
        
        return self.items[0]
    
    def is_empty(self):
        
        # Vai verificar se a lista esta vazia
        
        return len(self.items) == 0
    
    def is_full(self):
        
        # Verifica se a fila atingiu o tamanho maximo
        
        if self.max_size is None:
            return False
        
        return len(self.items) >= self.max_size
    
    def size(self):
        
        # Retorna a quantidade de elementos presentes na fila
        
        return len(self.items)
    
    def clear(self):
        
        # Remove todos os elementos presentes na fila
        
        self.items.clear()
        
    def __str__(self):
        
        # Mostra os elementos da fila em texto
        
        return str(self.items)
        
    
# Testes

print("Teste 1:  Adicionar itens")

fila = Queue(3)

fila.enqueue("A")
fila.enqueue("B")

print(fila)
print()

print ("Teste 2: Remover itens")

removido = fila.dequeue()

print("Elemento removido:", removido)
print(fila)
print()

print("Teste 3: Verificar o primeiro item")

print("Primeiro da fila: ", fila.peek())
print()

print("Teste 4: Erro quando remover de uma fila vazia")

fila.clear()

try:
    fila.dequeue()
except IndexError as erro:
    print("Erro: ", erro)
    
print()

print("Teste 5: Erro de fila cheia")

fila.enqueue(10)
fila.enqueue(20)
fila.enqueue(30)

try:
    fila.enqueue(40)
except OverflowError as erro:
    print("Erro: ", erro)
    
print()

print("Teste 6: Tamanho da fila")

print("Quantidade de elementos: ", fila.size())