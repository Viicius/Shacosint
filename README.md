# 🔍 Ferramenta de Reconhecimento OSINT

<div align="center">

![Versão](https://img.shields.io/badge/versão-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/Python-3.8+-green.svg)
![Licença](https://img.shields.io/badge/Licença-MIT-yellow.svg)
![Plataforma](https://img.shields.io/badge/Plataforma-Linux-red.svg)
![Status](https://img.shields.io/badge/Status-Educacional-orange.svg)

**Uma ferramenta educacional de Inteligência de Fontes Abertas (OSINT) para busca de informações publicamente disponíveis.**

[Instalação](#-instalação) • [Uso](#-uso) • [Funcionalidades](#-funcionalidades) 

</div>

---

## 📋 Sobre o Projeto

Esta ferramenta foi desenvolvida para fins educacionais, permitindo que estudantes e pesquisadores entendam como funcionam as técnicas de OSINT (Open Source Intelligence). A ferramenta busca informações em fontes públicas e abertas.

### 🎯 Objetivos

- Ensinar conceitos de OSINT
- Demonstrar técnicas de busca em fontes públicas
- Conscientizar sobre privacidade digital
- Auxiliar em pesquisas acadêmicas

### ⚠️ Aviso Legal

> **Esta ferramenta é apenas para fins educacionais.**
> - Use apenas para buscar informações que você tem autorização
> - Respeite as leis de privacidade e proteção de dados
> - Não use para fins maliciosos ou ilegais
> - Sempre obtenha consentimento adequado

---

## ✨ Funcionalidades

| Funcionalidade           | Descrição                                  | Status |
| ------------------------ | ------------------------------------------ | ------ |
| 🔍 Busca no GitHub       | Busca usuários e repositórios públicos     | ✅      |
| 📧 Análise de Email      | Valida formato e identifica provedor       | ✅      |
| 📱 Validação de Telefone | Verifica formato de números internacionais | ✅      |
| 🎯 Google Dorks          | Gera consultas de busca avançada           | ✅      |
| 📊 Exportação JSON       | Salva resultados em formato estruturado    | ✅      |
| 🎨 Saída Colorida        | Interface amigável no terminal             | ✅      |

---

## 🚀 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Git (opcional)

### Passo a Passo

#### 1. Clone o Repositório

```bash
git clone https://github.com/Viicius/osint-recon-tool.git
cd osint-recon-tool
```

#### 2. Instale as Dependências

```bash
# Opção 1: Instalação direta
pip install -r requirements.txt

# Opção 2: Usando ambiente virtual (recomendado)
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
```

#### 3. Execute a Ferramenta

```bash
python3 shacosint.py "termo_de_busca"
```

---

## 💻 Uso

### Comandos Básicos

```bash
# Buscar por nome de usuário
python3 shacosint.py "joao_silva"

# Buscar por email
python3 shacosint.py "joao.silva@email.com"

# Buscar por telefone
python3 shacosint.py "+5511999999999"
```

### Opções Avançadas

```bash
# Especificar tipo de busca
python3 shacosint.py -t email "joao@email.com"
python3 shacosint.py -t telefone "+5511999999999"
python3 shacosint.py -t apelido "joao_silva"

# Ver versão
python3 shacosint.py --version

# Ver ajuda
python3 shacosint.py --help
```

### Exemplos de Saída

```text
╔══════════════════════════════════════════════════════════════╗
║ FERRAMENTA DE RECONHECIMENTO OSINT v1.0                      ║
║ Feito por Viicius                                            ║
║ Apenas para Fins Educacionais                                ║
╚══════════════════════════════════════════════════════════════╝

[*] Tipo de Busca: APELIDO
[*] Consulta: joao_silva
[*] Iniciando busca...

[+] Realizando buscas baseadas em apelido/nome...

[1] GitHub - Perfil de Usuário
────────────────────────────────────────
Nome de usuário: joao_silva
URL: https://github.com/joao_silva
Avatar: https://avatars.githubusercontent.com/joao_silva
────────────────────────────────────────
```

---

## 📁 Estrutura do Projeto

```text
osint-recon-tool/
│
├── shacosint.py      # Script principal
├── requirements.txt         # Dependências
├── README.md                # Documentação
├── LICENSE                  # Licença MIT
│
├── resultados/              # Resultados exportados
│   └── resultados_osint_*.json
│
└── docs/                    # Documentação adicional
    └── guia_uso.md
```

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+** — Linguagem principal
- **Requests** — Requisições HTTP
- **Colorama** — Cores no terminal
- **JSON** — Exportação de dados
- **Regex** — Validação de padrões

---

## 🤝 Contribuição

Contribuições são bem-vindas! Siga estes passos:

1. Fork o projeto
2. Crie sua branch (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

---

## 👤 Autor

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/Viicius">
        <img src="https://avatars.githubusercontent.com/Viicius" width="100px;" alt="Viicius"/>
        <br />
        <sub><b>Viicius</b></sub>
      </a>
      <br />
      <a href="https://github.com/Viicius" title="GitHub">🐙</a>
      <a href="https://twitter.com/Viicius" title="Twitter">🐦</a>
    </td>
  </tr>
</table>

---

<div align="center">

**Feito para fins educacionais**

[⬆ Voltar ao topo](#-ferramenta-de-reconhecimento-osint)

</div>
