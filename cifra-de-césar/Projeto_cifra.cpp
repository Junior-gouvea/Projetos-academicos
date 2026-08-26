#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

#define NOME_ARQUIVO "TEXTO.TXT"
#define CHAVE_CESAR 3
#define TAMANHO_BUFFER 1024

void exibirMenu();
char* lerConteudoArquivo();
void escreverConteudoArquivo(const char* conteudo);
char* criptografar(char* texto);
char* descriptografar(char* texto);

char* lerConteudoArquivo() {
    FILE *fp;
    long tamanho_arquivo;
    char *buffer = NULL;

    fp = fopen(NOME_ARQUIVO, "r");
    if (fp == NULL) {
        fp = fopen(NOME_ARQUIVO, "w+");
        if (fp == NULL) {
             printf("ERRO: Nao foi possivel abrir/criar o arquivo %s.\n", NOME_ARQUIVO);
             return NULL;
        }
    }

    fseek(fp, 0, SEEK_END);
    tamanho_arquivo = ftell(fp);
    rewind(fp);

    buffer = (char*)malloc(tamanho_arquivo + 1);
    if (buffer == NULL) {
        printf("ERRO: Falha na alocacao de memoria.\n");
        fclose(fp);
        return NULL;
    }

    if (fread(buffer, 1, (size_t)tamanho_arquivo, fp) != (size_t)tamanho_arquivo) {
        free(buffer);
        buffer = NULL;
    } else {
        buffer[tamanho_arquivo] = '\0';
    }

    fclose(fp);
    return buffer;
}

void escreverConteudoArquivo(const char* conteudo) {
    FILE *fp = fopen(NOME_ARQUIVO, "w"); 

    if (fp == NULL) {
        printf("ERRO: Nao foi possivel abrir o arquivo %s para escrita.\n", NOME_ARQUIVO);
        return;
    }

    fprintf(fp, "%s", conteudo);
    printf("SUCESSO: O arquivo foi salvo.\n");

    fclose(fp);
}

char* criptografar(char* texto) {
    if (texto == NULL) return NULL;
    
    int i;
    for (i = 0; texto[i] != '\0'; i++) {
        texto[i] = texto[i] + CHAVE_CESAR;
    }
    printf("Texto criptografado na memoria.\n");
    return texto;
}

char* descriptografar(char* texto) {
    if (texto == NULL) return NULL;
    
    int i;
    for (i = 0; texto[i] != '\0'; i++) {
        texto[i] = texto[i] - CHAVE_CESAR;
    }
    printf("Texto descriptografado na memoria.\n");
    return texto;
}

void exibirMenu() {
    int opcao;
    char *conteudo_arquivo = NULL;

    do {
        printf("\n--- Menu ---\n");
        printf("1 - Criptografar texto\n");
        printf("2 - Descriptografar texto\n");
        printf("3 - Mostrar texto\n");
        printf("9 - Sair\n");
        printf("Escolha uma opcao: ");
        
        if (scanf("%d", &opcao) != 1) {
            printf("Entrada invalida. Digite um numero.\n");
            int c;
            while ((c = getchar()) != '\n' && c != EOF) {}
            continue;
        }

        if (conteudo_arquivo != NULL && opcao != 1 && opcao != 2 && opcao != 3) {
             free(conteudo_arquivo);
             conteudo_arquivo = NULL;
        }

        switch (opcao) {
            case 1:
                conteudo_arquivo = lerConteudoArquivo();
                if (conteudo_arquivo != NULL && strlen(conteudo_arquivo) > 0) {
                    conteudo_arquivo = criptografar(conteudo_arquivo);
                    escreverConteudoArquivo(conteudo_arquivo);
                } else {
                    printf("ATENCAO: Arquivo vazio ou erro de leitura. Nada criptografado.\n");
                }
                if (conteudo_arquivo != NULL) { free(conteudo_arquivo); conteudo_arquivo = NULL; }
                break;

            case 2:
                conteudo_arquivo = lerConteudoArquivo();
                if (conteudo_arquivo != NULL && strlen(conteudo_arquivo) > 0) {
                    conteudo_arquivo = descriptografar(conteudo_arquivo);
                    escreverConteudoArquivo(conteudo_arquivo);
                } else {
                    printf("ATENCAO: Arquivo vazio ou erro de leitura. Nada descriptografado.\n");
                }
                if (conteudo_arquivo != NULL) { free(conteudo_arquivo); conteudo_arquivo = NULL; }
                break;

            case 3:
                conteudo_arquivo = lerConteudoArquivo();
                if (conteudo_arquivo != NULL && strlen(conteudo_arquivo) > 0) {
                    printf("\n--- Conteudo Atual de %s ---\n", NOME_ARQUIVO);
                    printf("%s\n", conteudo_arquivo);
                    printf("-------------------------------------------\n");
                } else {
                    printf("O arquivo esta vazio ou nao foi encontrado.\n");
                }
                if (conteudo_arquivo != NULL) { free(conteudo_arquivo); conteudo_arquivo = NULL; }
                break;

            case 9:
                printf("Saindo do programa. Ate mais!\n");
                break;

            default:
                printf("Opcao invalida. Tente novamente.\n");
                break;
        }

    } while (opcao != 9);
}

int main() {
    exibirMenu();
    return 0;
}

