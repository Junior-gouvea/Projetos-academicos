# Projetos Acadêmicos

Repositório com projetos desenvolvidos durante meus estudos em Análise e Desenvolvimento de Sistemas (FATEC Ribeirão Preto).

## 📂 Projetos

### 1. Conversor de Bases (`Conversor-de-bases/`)

Programa em **Python** que converte números entre diferentes bases numéricas: Decimal, Binário, Base 5, Octal e Hexadecimal.

**Como funciona:**
- O usuário escolhe a base de origem e o valor a converter
- Em seguida, escolhe a base de destino
- O programa converte o valor de origem para decimal (quando necessário) e depois para a base de destino

**Bases suportadas:**
- Decimal
- Binário
- Base 5
- Octal
- Hexadecimal

**Como executar:**
```bash
python conversor.py
```

---

### 2. Criptografador Cifra de César (`cifra-de-césar/`)

Programa em **C** que criptografa e descriptografa o conteúdo de um arquivo de texto usando a Cifra de César (deslocamento de caracteres).

**Como funciona:**
- Lê o conteúdo do arquivo `TEXTO.TXT` (criado automaticamente se não existir)
- Aplica um deslocamento fixo de 3 posições no código ASCII de cada caractere para criptografar, ou o inverso para descriptografar
- Salva o resultado de volta no arquivo

**Funcionalidades do menu:**
1. Criptografar texto
2. Descriptografar texto
3. Mostrar conteúdo do arquivo
9. Sair

**Como executar:**
```bash
gcc Projeto_cifra.cpp -o cifra
./cifra
```
> O executável (`.exe`) não é versionado neste repositório (ver `.gitignore`); é necessário compilar o código-fonte antes de rodar.

---

## 🛠️ Tecnologias utilizadas

- Python
- C

## 👤 Autor

Junior Gouvea
