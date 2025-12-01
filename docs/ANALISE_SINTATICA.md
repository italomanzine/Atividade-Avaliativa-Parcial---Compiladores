# Análise Sintática - Documentação Técnica

## 📋 Resumo da Implementação

Este documento descreve a implementação da **Análise Sintática** adicionada ao projeto de compiladores, complementando a Análise Léxica previamente implementada.

## 🎯 Arquivo Implementado

**`src/analisadores/estruturas_c_ptbr.py`** - Analisador completo (léxico + sintático)

## ✅ Requisitos Atendidos

A partir do código da entrega prática anterior, foi implementada a análise sintática para reconhecer:

1. ✅ **Declaração de variáveis (tipos)**
   - Declarações simples: `int x;`
   - Declarações múltiplas: `int x, y, z;`
   - Tipos suportados: `int`, `float`, `char`

2. ✅ **Estruturas condicionais (simples e aninhadas)**
   - If simples: `if (condição) { ... }`
   - If-else: `if (condição) { ... } else { ... }`
   - Aninhamento completo suportado

3. ✅ **Estruturas de repetição**
   - For: `for (init; cond; incr) { ... }`
   - While: `while (condição) { ... }`

4. ✅ **Bloco principal main()**
   - Reconhece e valida: `int main() { ... }`

## 🔧 Tecnologia Utilizada

**PLY (Python Lex-Yacc)** - https://www.dabeaz.com/ply/ply.html
- Módulo `lex` para análise léxica
- Módulo `yacc` para análise sintática (parser LALR)

## 📝 Gramática Implementada

### Regras de Produção

```
programa → funcao_principal

funcao_principal → INTEIRO PRINCIPAL LPAREN RPAREN LBRACES lista_comandos RBRACES

lista_comandos → comando
              | lista_comandos comando

comando → declaracao_variavel
       | atribuicao
       | estrutura_condicional
       | estrutura_repeticao
       | comando_return
       | expressao_comando
       | NEWLINE

declaracao_variavel → tipo lista_identificadores SEMICOLON

tipo → INTEIRO | REAL | CARACTERE

lista_identificadores → ID
                     | lista_identificadores COMMA ID

atribuicao → ID EQUALS expressao SEMICOLON

estrutura_condicional → SE LPAREN expressao RPAREN LBRACES lista_comandos RBRACES
                     | SE LPAREN expressao RPAREN LBRACES lista_comandos RBRACES 
                       SENAO LBRACES lista_comandos RBRACES

estrutura_repeticao → PARA LPAREN atribuicao_for expressao SEMICOLON incremento RPAREN 
                      LBRACES lista_comandos RBRACES
                   | ENQUANTO LPAREN expressao RPAREN LBRACES lista_comandos RBRACES

atribuicao_for → ID EQUALS expressao SEMICOLON

incremento → ID PLUSPLUS
          | ID MINUSMINUS
          | ID EQUALS expressao

comando_return → RETORNA expressao SEMICOLON
              | RETORNA SEMICOLON

expressao_comando → ID PLUSPLUS SEMICOLON
                 | ID MINUSMINUS SEMICOLON

expressao → expressao PLUS expressao
         | expressao MINUS expressao
         | expressao TIMES expressao
         | expressao DIVIDE expressao
         | expressao LT expressao
         | expressao LE expressao
         | expressao GT expressao
         | expressao GE expressao
         | expressao EQ expressao
         | expressao NE expressao
         | expressao AND expressao
         | expressao OR expressao
         | NOT expressao
         | MINUS expressao
         | LPAREN expressao RPAREN
         | INTEGER
         | FLOAT
         | ID
         | STRING
```

### Precedência de Operadores

Definida da menor para a maior precedência:

```python
precedence = (
    ('left', 'OR'),          # || - Menor precedência
    ('left', 'AND'),         # &&
    ('left', 'EQ', 'NE'),    # ==, !=
    ('left', 'LT', 'LE', 'GT', 'GE'),  # <, <=, >, >=
    ('left', 'PLUS', 'MINUS'),         # +, -
    ('left', 'TIMES', 'DIVIDE'),       # *, /
    ('right', 'NOT'),        # ! - Maior precedência, associativo à direita
)
```

## 🧪 Testes Implementados

### Arquivo: `tests/test_analisador_sintatico.py`

**14 testes** cobrindo:

1. `test_declaracao_variavel_simples` - Declaração simples
2. `test_declaracao_variavel_multipla` - Múltiplas variáveis
3. `test_declaracao_variaveis_tipos_diferentes` - Tipos diferentes
4. `test_estrutura_if_simples` - If simples
5. `test_estrutura_if_else` - If-else
6. `test_estrutura_if_aninhada` - If aninhado
7. `test_estrutura_for` - Laço for
8. `test_estrutura_while` - Laço while
9. `test_for_com_if_dentro` - For com if interno
10. `test_while_com_incremento` - While com ++/--
11. `test_programa_completo` - Programa com todas estruturas
12. `test_expressoes_aritmeticas` - Operações aritméticas
13. `test_expressoes_relacionais` - Comparações
14. `test_expressoes_logicas` - Operadores lógicos

**Resultado:** 14/14 testes passando ✅

## 📂 Exemplos de Código

### Arquivo: `examples/c/exemplo_teste_sintatico.c`

Contém um programa completo demonstrando:
- Declarações de variáveis de diferentes tipos
- Estruturas condicionais simples e aninhadas
- Estruturas de repetição for e while
- Expressões aritméticas, relacionais e lógicas
- Bloco main() completo

## 🔍 Como Funciona

### Fase 1: Análise Léxica
1. O lexer lê o código fonte caractere por caractere
2. Identifica padrões (regex) e gera tokens
3. Cada token tem: tipo, valor e linha

### Fase 2: Análise Sintática
1. O parser recebe a sequência de tokens
2. Aplica as regras gramaticais definidas
3. Constrói a árvore de derivação implícita
4. Valida se a estrutura está correta
5. Exibe mensagens de reconhecimento

## 📊 Saída do Analisador

### Exemplo de Execução

```bash
$ python src/analisadores/estruturas_c_ptbr.py

================================================================================
ANÁLISE LÉXICA E SINTÁTICA - ESTRUTURAS C COM TOKENS EM PORTUGUÊS BRASILEIRO
================================================================================

📋 Estruturas implementadas:
✓ Declaração de variáveis (tipos)
✓ Estruturas condicionais 'if', 'if-else' (simples e aninhadas)
✓ Estruturas de repetição 'for' e 'while'
✓ Bloco principal 'main()'

================================================================================
CÓDIGO ANALISADO:
================================================================================
[código aqui]

================================================================================
FASE 1: ANÁLISE LÉXICA (Tokens)
================================================================================
INTEIRO         : 'int'                [linha 2]
PRINCIPAL       : 'main'               [linha 2]
...
✓ Total de tokens identificados: 138

================================================================================
FASE 2: ANÁLISE SINTÁTICA (Estrutura Gramatical)
================================================================================
✓ Declaração de variáveis reconhecida: int ['idade', 'contador']
✓ Declaração de variáveis reconhecida: float ['altura', 'peso']
✓ Declaração de variáveis reconhecida: char ['nome']
✓ Estrutura condicional 'if-else' reconhecida
✓ Estrutura condicional 'if-else' reconhecida
✓ Estrutura condicional 'if' reconhecida
✓ Estrutura condicional 'if' reconhecida
✓ Estrutura de repetição 'for' reconhecida
✓ Estrutura de repetição 'while' reconhecida
✓ Bloco principal 'main()' reconhecido
✓ Programa reconhecido com sucesso!

================================================================================
✅ ANÁLISE CONCLUÍDA COM SUCESSO!
================================================================================

📊 Resumo:
✓ Análise léxica: Todos os tokens reconhecidos
✓ Análise sintática: Estrutura gramatical válida

🎉 O código está sintaticamente correto!
```

## ⚙️ Detalhes Técnicos

### Tratamento de Erros

```python
def p_error(p):
    if p:
        # Ignora erros de NEWLINE (normais)
        if p.type != 'NEWLINE':
            print(f"❌ Erro sintático na linha {p.lineno}: token inesperado '{p.value}'")
        parser.errok()  # Tenta recuperar
    else:
        print("❌ Erro sintático: fim de arquivo inesperado")
```

### Construção da Árvore Sintática

Cada regra gramatical retorna uma tupla representando o nó da árvore:

```python
def p_declaracao_variavel(p):
    '''declaracao_variavel : tipo lista_identificadores SEMICOLON'''
    p[0] = ('DECLARACAO', p[1], p[2])
    print(f"✓ Declaração de variáveis reconhecida: {p[1]} {p[2]}")
```

## 🚀 Execução

```bash
# Ativar ambiente virtual
source venv/bin/activate.fish

# Executar analisador
python src/analisadores/estruturas_c_ptbr.py

# Executar testes sintáticos
python tests/test_analisador_sintatico.py

# Executar todos os testes com pytest
python -m pytest tests/ -v
```

## 📈 Estatísticas

- **Regras gramaticais**: 23 funções de produção
- **Tokens suportados**: 35 tipos diferentes
- **Testes**: 14 testes sintáticos + 29 testes léxicos = 43 testes totais
- **Taxa de sucesso**: 100% (43/43 testes passando)
- **Linhas de código**: ~390 linhas (incluindo comentários)

## 💡 Recursos Avançados

1. **Precedência de Operadores**: Implementada corretamente
2. **Aninhamento**: Suporte completo para estruturas aninhadas
3. **Recuperação de Erros**: Parser tenta se recuperar de erros
4. **Mensagens Informativas**: Feedback claro durante a análise
5. **Tokens em PT-BR**: Mantém a característica da análise léxica

## 🔗 Relação com Análise Léxica

O analisador sintático **estende** o analisador léxico:
- Usa os mesmos tokens definidos no lexer
- Mantém a nomenclatura em português brasileiro
- Adiciona validação de estrutura gramatical
- Ambos os analisadores funcionam em sequência

## 📚 Referências

- PLY Documentation: https://www.dabeaz.com/ply/ply.html
- Python Lex-Yacc Tutorial: https://www.dabeaz.com/ply/ply.html#ply_nn3
- LALR Parsing: https://en.wikipedia.org/wiki/LALR_parser

---

**Data de Implementação**: 5 de novembro de 2025  
**Biblioteca**: Python Lex-Yacc (PLY) 3.11  
**Python**: 3.12

