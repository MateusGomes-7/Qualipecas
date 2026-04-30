Mateus Gomes dos Santos  
1º semestre de Inteligência Artificial e Automação Digital  
Disciplina: Algoritmos e Lógica de Programação  

---

### Funcionamento

Este projeto simula o controle de qualidade de peças em uma linha de produção. O sistema permite cadastrar peças informando id, peso, cor e comprimento, verifica automaticamente se atendem aos critérios definidos e classifica como aprovadas ou reprovadas. As peças aprovadas são armazenadas em caixas com capacidade de 10 unidades. Também é possível listar peças, remover peças cadastradas, visualizar caixas fechadas e gerar um relatório final.

---

### Como rodar

É necessário ter o Python 3 instalado no computador. Você pode utilizar um editor de código como VS Code, PyCharm ou IDLE, ou rodar online em plataformas como Replit ou GDB Online.

Após obter o código, execute o programa pelo terminal ou pela própria IDE utilizada.

---

### Exemplos de entrada e saída

Entrada:
Opção: 1
ID: 001
Peso: 100
Cor: azul
Comprimento: 15

Saída:
Resultado: Aprovada

---

Entrada:
Opção: 1
ID: 002
Peso: 120
Cor: vermelho
Comprimento: 25

Saída:
Resultado: Reprovada
Motivo: Peso inválido

---

Entrada:
Opção: 5

Saída:
RELATÓRIO FINAL
Aprovadas: 1
Reprovadas: 1
Caixas usadas: 1

Peças aprovadas:
001

Reprovadas detalhadas:
002 - Peso inválido
