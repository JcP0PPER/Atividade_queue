from typing import Any, List

class Stack:

    def __init__(self) -> None:
        self.__data: List[Any] = []

    def push(self, item: Any) -> None:
        self.__data.append(item)

    def __repr__(self) -> str:
            return str(self.__data)

    def pop(self) -> Any:
         if not self.__data:
              return None
         return self.__data.pop()    
    
    def is_enpty(self) -> bool:
        return len(self.__data) == 0
    
    def size(self) -> int:
         return len(self.__data)
    
    def peek(self) -> any:
         if not self.__data:
              return None
         return self.__data[-1]
    
    def invert_list(self) -> list:
         pilha_auxiliar = Stack()
         lista_invertida = []

         while not self.is_enpty():
              pilha_auxiliar.push(self.pop())

         while not pilha_auxiliar.is_enpty:
              item = pilha_auxiliar.pop()
              lista_invertida.append(item)
              self.push(item)
        
         return lista_invertida

if __name__ == "__main__":
    pilha = Stack()
    pilha.push("Livro 1")
    pilha.push("Livro 2")
    pilha.push("Livro 3")

    print("Pilha:", pilha)

    pilha.remover()

    print("Pilha após remover o topo:", pilha)

    print("Topo da pilha:", pilha.peek())

    print("Tamanho da pilha:", pilha.size())

    print("Está vazia?", pilha.is_enpty())

