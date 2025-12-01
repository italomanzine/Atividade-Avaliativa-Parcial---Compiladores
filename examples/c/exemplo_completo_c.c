// Exemplo de programa C completo
// Demonstra todas as estruturas solicitadas na atividade

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

int main() {
    // Declaração de variáveis de diferentes tipos
    int idade, contador, limite, opcao;
    float altura, peso, imc;
    double resultado;
    char nome[100];
    bool aprovado, ativo;
    
    // Inicialização de variáveis
    printf("=== PROGRAMA DE ANÁLISE DE DADOS ===\n");
    
    idade = 25;
    altura = 1.75f;
    peso = 70.0f;
    ativo = true;
    aprovado = false;
    limite = 10;
    
    // Cálculo do IMC
    imc = peso / (altura * altura);
    resultado = imc;
    
    printf("Dados iniciais:\n");
    printf("Idade: %d anos\n", idade);
    printf("Altura: %.2f m\n", altura);
    printf("Peso: %.1f kg\n", peso);
    printf("IMC: %.2f\n", imc);
    
    // Estrutura condicional IF-ELSE para classificação do IMC
    if (imc < 18.5) {
        printf("Classificação: Abaixo do peso\n");
        aprovado = false;
    } else if (imc <= 24.9) {
        printf("Classificação: Peso normal\n");
        aprovado = true;
    } else if (imc <= 29.9) {
        printf("Classificação: Sobrepeso\n");
        aprovado = false;
    } else {
        printf("Classificação: Obesidade\n");
        aprovado = false;
    }
    
    // Estrutura de repetição FOR para simulação de anos
    printf("\n=== SIMULAÇÃO DE ENVELHECIMENTO ===\n");
    for (contador = 1; contador <= limite; contador++) {
        idade++;
        
        if (contador % 2 == 0) {
            peso += 0.5f;  // Ganho de peso a cada 2 anos
        }
        
        // Recalcular IMC
        imc = peso / (altura * altura);
        
        printf("Ano %d: Idade %d, Peso %.1f, IMC %.2f\n", 
               contador, idade, peso, imc);
        
        // Condição de parada antecipada
        if (imc > 35.0) {
            printf("IMC crítico atingido! Parando simulação.\n");
            break;
        }
    }
    
    // Estrutura de repetição WHILE
    printf("\n=== CONTAGEM REGRESSIVA ===\n");
    contador = 5;
    while (contador > 0 && ativo == true) {
        printf("Contador: %d\n", contador);
        contador--;
        
        if (contador == 2) {
            printf("Dois segundos restantes!\n");
        }
        
        if (contador <= 0) {
            ativo = false;
            printf("Tempo esgotado!\n");
        }
    }
    
    // Estrutura DO-WHILE
    printf("\n=== MENU DE OPÇÕES ===\n");
    do {
        printf("\nEscolha uma opção:\n");
        printf("1 - Ver dados atuais\n");
        printf("2 - Calcular IMC\n");
        printf("3 - Status de aprovação\n");
        printf("0 - Sair\n");
        printf("Opção: ");
        
        // Simulação de entrada do usuário
        static int opcoes[] = {1, 2, 3, 0};
        static int indice = 0;
        opcao = opcoes[indice++];
        printf("%d\n", opcao);
        
        switch (opcao) {
            case 1:
                printf("Idade atual: %d anos\n", idade);
                printf("IMC atual: %.2f\n", imc);
                break;
                
            case 2:
                resultado = peso / (altura * altura);
                printf("IMC calculado: %.2f\n", resultado);
                break;
                
            case 3:
                if (aprovado == true) {
                    printf("Status: APROVADO\n");
                } else {
                    printf("Status: NÃO APROVADO\n");
                }
                break;
                
            case 0:
                printf("Saindo do programa...\n");
                break;
                
            default:
                printf("Opção inválida!\n");
                break;
        }
        
    } while (opcao != 0);
    
    // Verificação final com estruturas condicionais aninhadas
    printf("\n=== AVALIAÇÃO FINAL ===\n");
    if (aprovado == true) {
        if (idade >= 18 && idade <= 65) {
            printf("Resultado: APROVADO - Faixa etária adequada\n");
        } else {
            printf("Resultado: APROVADO - Porém fora da faixa etária ideal\n");
        }
    } else {
        if (imc < 18.5 || imc > 30.0) {
            printf("Resultado: NÃO APROVADO - IMC fora dos padrões\n");
        } else {
            printf("Resultado: NÃO APROVADO - Outros critérios\n");
        }
    }
    
    // Operações matemáticas adicionais
    altura += 0.01f;
    peso -= 2.0f;
    idade--;
    contador++;
    
    // Operações bitwise
    int flags = 0xFF;
    flags &= 0x0F;
    flags |= 0x10;
    flags ^= 0x05;
    flags <<= 2;
    flags >>= 1;
    
    printf("\nFlags finais: 0x%X\n", flags);
    
    return 0;
}
