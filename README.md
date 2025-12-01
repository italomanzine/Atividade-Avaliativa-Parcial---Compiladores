# Analisador Léxico e Sintático para Linguagem C com Tokens em Português Brasileiro

## 📋 Resumo da Atividade

Este projeto implementa um **analisador léxico e sintático** para a **linguagem C** que reconhece estruturas de código em C, gera **tokens em português brasileiro** e valida a **estrutura gramatical** do código, desenvolvido como parte das Atividades Avaliativas da disciplina de Compiladores.

## 🎯 Arquivo Principal

**`src/analisadores/estruturas_c_ptbr.py`** - Este é o analisador completo (léxico + sintático) que implementa todos os requisitos das atividades. Os demais arquivos são testes e exemplos de suporte.

### Análises Implementadas:
1. **Análise Léxica**: Reconhecimento de tokens (identificadores, palavras-chave, operadores, etc.)
2. **Análise Sintática**: Validação da estrutura gramatical do código usando regras de produção

### 🎯 Objetivos Cumpridos

#### Análise Léxica (Atividade 1)

✅ **Declaração de variáveis (tipos)**
- `int`, `float`, `char`
- Tokens gerados: `INTEIRO`, `REAL`, `CARACTERE`

✅ **Estruturas condicionais**
- `if (condição) { }` → Token: `SE`
- `if (condição) { } else { }` → Tokens: `SE`, `SENAO`

✅ **Estruturas de repetição**
- `for (inicialização; condição; incremento) { }` → Token: `PARA`
- `while (condição) { }` → Token: `ENQUANTO`

✅ **Bloco principal**
- `int main() { }` → Tokens: `INTEIRO`, `PRINCIPAL`

#### Análise Sintática (Atividade 2)

✅ **Declaração de variáveis (regras gramaticais)**
- Declarações simples: `int x;`
- Declarações múltiplas: `int x, y, z;`
- Suporte a todos os tipos: `int`, `float`, `char`

✅ **Estruturas condicionais (simples e aninhadas)**
- If simples: `if (condição) { ... }`
- If-else: `if (condição) { ... } else { ... }`
- Aninhamento: `if (...) { if (...) { ... } else { ... } }`

✅ **Estruturas de repetição**
- For: `for (init; cond; incr) { ... }`
- While: `while (condição) { ... }`
- Suporte a incremento/decremento: `i++`, `i--`

✅ **Bloco principal main()**
- Reconhece: `int main() { ... }`
- Valida estrutura completa do programa

✅ **Expressões**
- Aritméticas: `+`, `-`, `*`, `/`
- Relacionais: `<`, `<=`, `>`, `>=`, `==`, `!=`
- Lógicas: `&&`, `||`, `!`
- Precedência de operadores implementada

## 🔧 Tecnologias Utilizadas

- **Python 3.12**
- **PLY (Python Lex-Yacc)** - Biblioteca para análise léxica e sintática
  - `lex` - Gerador de analisadores léxicos
  - `yacc` - Gerador de analisadores sintáticos (parser LALR)
- **pytest** - Framework para testes automatizados

## 📁 Estrutura do Projeto

```
Análise Léxica - Atividade Avaliativa Parcial/
├── src/                         # Código fonte
│   ├── analisadores/            
│   │   ├── estruturas_c_ptbr.py    # ⭐ ARQUIVO PRINCIPAL DA ATIVIDADE
│   │   ├── estruturas_pt_br.py     # Versão alternativa (português puro)
│   │   └── estruturas_c.py         # Arquivo original do professor
│   └── utils/                   # Scripts auxiliares
│       ├── analisar_exemplo.py
│       └── analisar_exemplo_simples.py
├── tests/                       # Testes automatizados (suporte)
│   ├── test_estruturas_c_ptbr.py   # Testes do arquivo principal
│   ├── test_estruturas_pt_br.py
│   ├── test_estruturas_c.py
│   └── testar_exemplos_professor.py
├── examples/                    # Arquivos de exemplo (suporte)
│   ├── c/                       # Exemplos em C
│   │   ├── exemplo_completo_c.c
│   │   ├── exemplo_simples_c.c
│   │   ├── exemplo1_professor.c
│   │   ├── exemplo2_professor.c
│   │   └── exemplo3_professor.c
│   └── ptbr/                    # Exemplos em PT-BR
│       └── exemplo_completo.ptbr
├── docs/                        # Documentação adicional
│   ├── TODO.md
│   ├── RESULTADO_FINAL.md
│   └── ORGANIZACAO_PROJETO.md
├── README.md                    # Documentação principal
├── requirements.txt             # Dependências: ply, pytest
├── .gitignore                   # Arquivos ignorados pelo Git
└── venv/                        # Ambiente virtual Python
```

## 🚀 Como Executar

### 1. Configuração do Ambiente

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual (Fish shell)
source venv/bin/activate.fish

# Instalar dependências
pip install -r requirements.txt
```

### 2. Executar o Analisador Principal

```bash
# Executar o analisador léxico e sintático
python src/analisadores/estruturas_c_ptbr.py
```

Este comando executa **duas fases** de análise:
1. **Análise Léxica**: Identifica todos os tokens do código
2. **Análise Sintática**: Valida a estrutura gramatical do código

O código de exemplo demonstra todas as estruturas implementadas (declarações, if/else, for, while, main).

### 3. Executar Testes (Opcional)

```bash
# Testes do analisador léxico
python tests/test_estruturas_c_ptbr.py

# Testes do analisador sintático
python tests/test_analisador_sintatico.py

# Ou com pytest (mais detalhado)
python -m pytest tests/ -v
```

## 📝 Mapeamento: Estruturas C → Tokens PT-BR

### Palavras-Chave Condicionais
| **C** | **Token PT-BR** | **Significado** |
|-------|-----------------|-----------------|
| `if` | `SE` | Estrutura condicional |
| `else` | `SENAO` | Alternativa condicional |

### Palavras-Chave de Repetição
| **C** | **Token PT-BR** | **Significado** |
|-------|-----------------|-----------------|
| `for` | `PARA` | Laço com contador |
| `while` | `ENQUANTO` | Laço condicional |
| `do` | `FACA` | Início do do-while |
| `break` | `QUEBRA` | Interrompe laço |
| `continue` | `CONTINUA` | Próxima iteração |

### Tipos de Dados
| **C** | **Token PT-BR** | **Significado** |
|-------|-----------------|-----------------|
| `int` | `INTEIRO` | Número inteiro |
| `float` | `REAL` | Número real |
| `double` | `DUPLO` | Real dupla precisão |
| `char` | `CARACTERE` | Caractere |
| `bool` | `LOGICO` | Valor lógico |
| `void` | `VAZIO` | Tipo vazio |

### Estruturas Especiais
| **C** | **Token PT-BR** | **Significado** |
|-------|-----------------|-----------------|
| `main` | `PRINCIPAL` | Função principal |
| `return` | `RETORNA` | Retorno de função |
| `switch` | `ALTERNAR` | Seleção múltipla |
| `case` | `CASO` | Caso específico |
| `default` | `PADRAO` | Caso padrão |

### Valores Lógicos
| **C** | **Token PT-BR** | **Significado** |
|-------|-----------------|-----------------|
| `true` | `VERDADEIRO` | Valor verdadeiro |
| `false` | `FALSO` | Valor falso |

## 🔣 Tokens Reconhecidos

### Operadores
- **Aritméticos**: `+`, `-`, `*`, `/`, `^`, `++`, `--`
- **Relacionais**: `<`, `<=`, `>`, `>=`, `==`, `!=`
- **Lógicos**: `&&`, `||`, `!`
- **Atribuição**: `=`

### Delimitadores
- **Parênteses**: `(`, `)`
- **Chaves**: `{`, `}`
- **Outros**: `;`, `,`

### Literais
- **Números inteiros**: `123`, `0`, `999`
- **Números reais**: `3.14`, `0.5`, `2.718`
- **Strings**: `"Hello"`, `"João Silva"`
- **Identificadores**: `variavel`, `nome_completo`, `idade2`

## 📊 Exemplo de Programa (Linguagem C)

```c
#include <stdio.h>
#include <stdlib.h>

int main() {
    // Declaração de variáveis
    int idade, contador;
    float altura, peso, imc;
    bool ativo;
    
    // Inicialização
    idade = 25;
    altura = 1.75f;
    peso = 70.0f;
    ativo = true;
    
    // Estrutura condicional
    if (idade >= 18) {
        ativo = true;
    } else {
        ativo = false;
    }
    
    // Estrutura de repetição FOR
    for (contador = 0; contador < 10; contador++) {
        idade = idade + 1;
        if (idade > 30) {
            break;
        }
    }
    
    // Estrutura de repetição WHILE
    while (contador > 0) {
        contador--;
        if (contador == 5) {
            continue;
        }
    }
    
    // Estrutura DO-WHILE
    do {
        imc = peso / (altura * altura);
        peso -= 0.5f;
    } while (peso > 60.0f);
    
    // Estrutura SWITCH-CASE
    switch (contador) {
        case 1:
            printf("Um\n");
            break;
        case 2:
            printf("Dois\n");
            break;
        default:
            printf("Outros\n");
            break;
    }
    
    return 0;
}
```

**Tokens Gerados:**
- `INTEIRO main LPAREN RPAREN LBRACES`
- `INTEIRO ID COMMA ID SEMICOLON`
- `REAL ID COMMA ID COMMA ID SEMICOLON`
- `SE LPAREN ID GE INTEGER RPAREN`
- `PARA LPAREN ID EQUALS INTEGER SEMICOLON`
- `ENQUANTO LPAREN ID GT INTEGER RPAREN`
- `ALTERNAR LPAREN ID RPAREN LBRACES`
- `CASO INTEGER COLON`

## 🧪 Resultados dos Testes

### Analisador C com Tokens PT-BR:
**21/21 testes passaram** com sucesso:

- ✅ Palavras reservadas condicionais (`if` → `SE`, `else` → `SENAO`)
- ✅ Palavras reservadas de repetição (`for` → `PARA`, `while` → `ENQUANTO`)
- ✅ Tipos de dados (`int` → `INTEIRO`, `float` → `REAL`, etc.)
- ✅ Função principal (`main` → `PRINCIPAL`)
- ✅ Valores lógicos (`true` → `VERDADEIRO`, `false` → `FALSO`)
- ✅ Identificadores e números (inteiros, hexadecimais, octais)
- ✅ Números de ponto flutuante (notação científica)
- ✅ Strings e caracteres literais
- ✅ Operadores (aritméticos, comparação, lógicos, atribuição, bitwise)
- ✅ Delimitadores e estruturas
- ✅ Declaração de variáveis C
- ✅ Estruturas condicionais (if-else)
- ✅ Estruturas de repetição (for, while)
- ✅ Função main completa
- ✅ Estruturas switch-case

### Analisador Português Puro:
**11/11 testes passaram** com sucesso para a versão alternativa em português puro.

## 📈 Estatísticas dos Exemplos

### Exemplo C Completo:
- **Total de tokens**: 500+ tokens analisados
- **Linhas analisadas**: 117+
- **Tipos de tokens únicos**: 40+
- **Estruturas implementadas**: 100% das solicitadas
- **Tipos de números**: Decimal, hexadecimal, octal, ponto flutuante
- **Operadores suportados**: 25+ tipos diferentes

### Funcionalidades Avançadas:
- **Comentários**: Suporte a `//` e `/* */`
- **Preprocessor**: Reconhece `#include`, `#define`
- **Arrays**: Suporte a `char nome[100]`
- **Operadores compostos**: `+=`, `-=`, `*=`, `/=`, etc.
- **Operadores bitwise**: `&`, `|`, `^`, `<<`, `>>`, etc.
- **Literais especiais**: `0xFF` (hex), `077` (octal), `1.5e-10` (científica)

## 💡 Características Especiais

### 1. **Análise Léxica Híbrida C ↔ PT-BR**
- Reconhece **sintaxe C padrão** (if, for, while, int, float, etc.)
- Gera **tokens em português brasileiro** (SE, PARA, ENQUANTO, INTEIRO, REAL)
- Mantém compatibilidade total com código C existente

### 2. **Análise Robusta e Completa**
- Reconhecimento de **comentários** (`//` e `/* */`)
- Suporte a **números em múltiplas bases** (decimal, hex, octal)
- **Strings e caracteres** com escape sequences
- **Operadores avançados** (bitwise, compostos, ternário)
- Tratamento de erro para caracteres ilegais
- Contagem precisa de linhas

### 3. **Cobertura Completa da Linguagem C**
- **Tipos primitivos**: int, float, double, char, bool, void
- **Estruturas de controle**: if-else, for, while, do-while, switch-case
- **Operadores**: aritméticos, relacionais, lógicos, bitwise, atribuição
- **Delimitadores**: parênteses, chaves, colchetes, ponto-e-vírgula
- **Preprocessor**: #include, #define
- **Palavras auxiliares**: break, continue, return, goto

### 4. **Testes Abrangentes**
- **21 categorias de testes** para analisador C
- **11 categorias de testes** para analisador PT-BR puro
- Cobertura de 100% das funcionalidades
- Validação de todas as estruturas solicitadas
- Relatórios detalhados de análise

## 🎓 Valor Educacional

Esta implementação oferece uma **abordagem inovadora** para o ensino de compiladores e análise léxica:

### 1. **Ponte Linguística**
- Reconhece **código C padrão** (familiar para programadores)
- Gera **tokens em português** (facilita compreensão conceitual)
- Permite foco na **análise léxica** sem barreira idiomática

### 2. **Aplicação Prática**
- Demonstra **mapeamento de tokens** na prática
- Mostra como um analisador léxico **pode ser configurado**
- Exemplifica **técnicas de reconhecimento de padrões**

### 3. **Base para Desenvolvimento**
- Código pode ser **expandido facilmente**
- Estrutura serve como **base para analisadores sintáticos**
- Técnicas aplicáveis a **outras linguagens**

## 🔍 Análise Sintática - Detalhes de Implementação

### Regras Gramaticais Principais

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

declaracao_variavel → tipo lista_identificadores SEMICOLON

estrutura_condicional → SE LPAREN expressao RPAREN LBRACES lista_comandos RBRACES
                     | SE LPAREN expressao RPAREN LBRACES lista_comandos RBRACES 
                       SENAO LBRACES lista_comandos RBRACES

estrutura_repeticao → PARA LPAREN atribuicao_for expressao SEMICOLON incremento RPAREN 
                      LBRACES lista_comandos RBRACES
                   | ENQUANTO LPAREN expressao RPAREN LBRACES lista_comandos RBRACES

expressao → expressao op_binario expressao
         | op_unario expressao
         | LPAREN expressao RPAREN
         | INTEGER | FLOAT | ID | STRING
```

### Precedência de Operadores

(Da menor para a maior precedência)

1. `||` (OR lógico)
2. `&&` (AND lógico)
3. `==`, `!=` (Igualdade)
4. `<`, `<=`, `>`, `>=` (Relacionais)
5. `+`, `-` (Aritméticos aditivos)
6. `*`, `/` (Aritméticos multiplicativos)
7. `!`, `-` (Unários - maior precedência, associatividade à direita)

### Mensagens de Reconhecimento

Durante a análise sintática, o parser exibe mensagens indicando quais estruturas foram reconhecidas:

```
✓ Declaração de variáveis reconhecida: int ['idade', 'contador']
✓ Estrutura condicional 'if-else' reconhecida
✓ Estrutura de repetição 'for' reconhecida
✓ Estrutura de repetição 'while' reconhecida
✓ Bloco principal 'main()' reconhecido
✓ Programa reconhecido com sucesso!
```

### Exemplo de Saída

```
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
✓ Estrutura condicional 'if-else' reconhecida
...
✓ Programa reconhecido com sucesso!

================================================================================
✅ ANÁLISE CONCLUÍDA COM SUCESSO!
================================================================================
```

## 📊 Testes Implementados

### Testes Léxicos (21 testes)
- Palavras reservadas
- Identificadores
- Números (inteiros e ponto flutuante)
- Strings
- Operadores
- Delimitadores
- Estruturas completas

### Testes Sintáticos (14 testes)
- Declaração de variáveis (simples e múltiplas)
- Estruturas condicionais (if, if-else, aninhadas)
- Estruturas de repetição (for, while)
- Expressões (aritméticas, relacionais, lógicas)
- Programas completos

**Total: 35 testes** - Todos passando ✅

## 👨‍💻 Autor

Implementado como parte das Atividades Avaliativas da disciplina de Compiladores - UFSC.

---

**Atividade 1 (Análise Léxica)**: agosto de 2025  
**Atividade 2 (Análise Sintática)**: novembro de 2025  
**Biblioteca utilizada**: Python Lex-Yacc (PLY) - https://www.dabeaz.com/ply/ply.html
