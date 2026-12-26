# MUEGEST 2.0 — Sistema Profissional de Gestão Escolar

O MUEGEST é uma aplicação de gestão escolar concebida para instituições de ensino
angolanas. Funciona integralmente no computador da instituição, sem dependência de
serviços externos, e cobre o ciclo completo de gestão académica, pedagógica e
financeira: matrículas, corpo docente, turmas, plano curricular, avaliações,
assiduidade, tesouraria em Kwanza, comunicação interna e produção de documentos
oficiais.

Esta versão constitui uma evolução profunda da anterior. A aplicação foi
reconstruída sobre **Django 5.2 LTS**, passando a utilizar um modelo de dados
relacional com integridade referencial, autenticação com perfis de acesso,
registo de auditoria e painel de administração avançado. A camada visual foi
inteiramente refeita com **ícones vectoriais profissionais servidos localmente**,
substituindo os símbolos tipográficos utilizados anteriormente.

---

## 1. Requisitos

| Elemento | Requisito |
| --- | --- |
| Sistema operativo | Windows 10 ou superior (também funciona em Linux e macOS) |
| Python | Versão 3.10 ou superior |
| Espaço em disco | Aproximadamente 120 MB |
| Ligação à Internet | Necessária apenas na primeira instalação |
| Navegador | Microsoft Edge, Google Chrome ou Firefox |

Se o Python ainda não estiver instalado, descarregue-o em
[python.org/downloads](https://www.python.org/downloads/) e, durante a instalação,
active obrigatoriamente a opção **Add Python to PATH**.

---

## 2. Como iniciar a aplicação

### Windows

Faça duplo clique no ficheiro **`MUEGEST.bat`**.

Na primeira execução, o programa cria automaticamente um ambiente isolado na pasta
`ambiente`, instala as dependências, prepara a base de dados e carrega dados de
exemplo. Nas execuções seguintes o arranque é praticamente imediato. O navegador
abre sozinho em `http://127.0.0.1:8765/`.

Para encerrar, feche a janela de comandos ou prima `Ctrl+C`.

### Linux e macOS

```bash
chmod +x muegest.sh
./muegest.sh
```

### Opções de arranque

| Comando | Efeito |
| --- | --- |
| `MUEGEST.bat` | Arranque normal |
| `MUEGEST.bat --porta 9000` | Utilizar outra porta |
| `MUEGEST.bat --sem-browser` | Não abrir o navegador automaticamente |
| `MUEGEST.bat --demo` | Reinstalar os dados de demonstração |

---

## 3. Contas de acesso

O sistema é distribuído com quatro contas de demonstração, uma por cada perfil de
utilização:

| Perfil | Utilizador | Senha | Permissões |
| --- | --- | --- | --- |
| Administrador | `admin` | `admin123` | Acesso total, incluindo configurações e contas |
| Secretaria | `secretaria` | `sec123` | Gestão académica e financeira completa |
| Professor | `professor` | `prof123` | Lançamento de notas, frequência e comunicados |
| Estudante | `estudante` | `est123` | Consulta de informação, sem permissões de escrita |

> **Recomendação de segurança:** antes de utilizar o sistema com dados reais,
> altere a senha do administrador em *A minha conta* e elimine as contas de
> demonstração que não forem necessárias em *Configurações → Utilizadores*.

---

## 4. Módulos disponíveis

### Painel de controlo
Apresenta a situação global da instituição num único ecrã: número de estudantes
activos, corpo docente, média global, receita liquidada, valores em dívida e taxa
de assiduidade. Inclui gráficos de média por disciplina, distribuição de notas e
evolução financeira dos últimos seis meses, além de listas de últimas avaliações,
melhores desempenhos, estudantes em risco, propinas em atraso e comunicados.

### Estudantes
Registo completo com número de matrícula, dados pessoais, encarregado de educação,
turma e estado da matrícula. Permite pesquisa por nome, número, correio electrónico
ou encarregado, filtragem por turma e estado, exportação para CSV e acesso à ficha
individual, onde se consolidam desempenho por disciplina, histórico de avaliações,
registos de frequência e movimentos financeiros.

### Professores
Quadro docente com código interno, especialidade, habilitações académicas, data de
admissão, contactos e disciplinas atribuídas. Cada professor pode ser associado a
uma conta de acesso, passando a poder lançar notas e frequência.

### Turmas
Organização por classe, turno e sala, com director de turma, capacidade máxima e
indicador visual de ocupação. A vista detalhada gera a pauta da turma, com médias
individuais, situação de cada estudante e plano curricular associado.

### Disciplinas
Plano curricular com código, carga horária, docente responsável e turmas em que a
disciplina é ministrada. O sistema assinala automaticamente disciplinas sem docente
atribuído.

### Avaliações
Lançamento de notas na escala de 0 a 20 valores, com tipo de avaliação, período
lectivo e classificação qualitativa atribuída automaticamente. Existe um modo de
**lançamento em lote**, que apresenta a folha completa de uma turma para registo de
todas as notas numa única operação. Os filtros permitem isolar apenas avaliações
negativas, um período específico ou uma disciplina.

### Frequência
Controlo diário de assiduidade por estudante e disciplina, com quatro situações
possíveis: presente, ausente, falta justificada e atraso. A marcação por turma
permite registar a assiduidade de toda a turma numa data, com um botão para marcar
todos como presentes.

### Relatórios
Quadro consolidado de desempenho individual, médias por turma e por disciplina,
taxa de aproveitamento e situação de cada estudante face à média mínima definida.
Inclui exportação para CSV e formatação optimizada para impressão.

### Análise assistida
Motor local de avaliação de risco académico. Combina quatro dimensões — média
geral, número de avaliações negativas, assiduidade e situação financeira — numa
pontuação de 0 a 100 pontos, classificando cada estudante em risco baixo, médio ou
alto. Para cada caso são apresentados os factores detectados e uma recomendação
pedagógica concreta. Todo o processamento é feito no computador da instituição.

### Propinas
Tesouraria em Kwanza com referência automática por movimento, tipo de receita,
período, valor, data de vencimento e método de pagamento. Apresenta totais
liquidados, pendentes e vencidos, permite liquidar um pagamento com um único clique
e emite recibos prontos a imprimir.

### Comunicados
Publicação de avisos dirigidos a todos, professores, estudantes ou encarregados de
educação, com três níveis de prioridade e data de validade opcional.

### Configurações
Dados institucionais utilizados nos documentos oficiais, gestão de anos lectivos,
contas de acesso, estatísticas da base de dados, instruções de cópia de segurança e
registo de auditoria das operações realizadas.

---

## 5. Documentos oficiais

O sistema produz dois documentos formatados para papel A4, acessíveis a partir das
respectivas listagens:

**Boletim de notas** — cabeçalho institucional, identificação do estudante, notas
organizadas por período lectivo com situação por disciplina, média geral do ano,
assiduidade, número de avaliações negativas e espaços para assinatura do director
de turma, do encarregado de educação e da direcção.

**Recibo de pagamento** — identificação da instituição e do estudante, descrição
do movimento, período, vencimento, valor total, estado de liquidação e método de
pagamento, com espaços para assinatura da tesouraria e da direcção.

Em ambos os casos, o botão *Imprimir / Guardar PDF* abre a janela de impressão do
navegador. Ao escolher **Guardar como PDF** no destino de impressão, obtém-se um
ficheiro PDF sem necessidade de qualquer programa adicional.

---

## 6. Cópias de segurança

Toda a informação do MUEGEST reside num único ficheiro:

```
muegest.sqlite3
```

Para criar uma cópia de segurança, encerre a aplicação e copie este ficheiro para
um dispositivo externo ou pasta de arquivo. Para restaurar, basta substituir o
ficheiro pela cópia guardada. Recomenda-se uma cópia semanal.

---

## 7. Estrutura do projecto

```
Muegest/
├── MUEGEST.bat              Lançador para Windows
├── muegest.sh               Lançador para Linux e macOS
├── iniciar.py               Preparação da base de dados e arranque do servidor
├── manage.py                Utilitário de gestão do Django
├── requirements.txt         Dependências da aplicação
├── LEIA-ME.md               Este manual
├── muegest/                 Configuração do projecto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── escola/                  Aplicação principal
│   ├── models.py            Modelo de dados (12 entidades)
│   ├── views.py             Lógica de apresentação
│   ├── forms.py             Formulários e validações
│   ├── permissoes.py        Controlo de acesso por perfil
│   ├── exportacao.py        Exportação para CSV
│   ├── admin.py             Painel de administração
│   ├── templatetags/        Etiqueta de ícones e formatação
│   ├── management/commands/ Comando de dados de demonstração
│   ├── migrations/          Migrações da base de dados
│   └── templates/escola/    Ecrãs da aplicação
├── static/
│   ├── css/muegest.css      Folha de estilos
│   ├── js/graficos.js       Motor de gráficos próprio
│   ├── js/muegest.js        Comportamentos da interface
│   ├── icons/               Ícones vectoriais locais
│   └── img/favicon.svg
└── tools/                   Utilitários de manutenção e testes
```

---

## 8. Notas técnicas

**Ícones.** A aplicação utiliza 92 ícones vectoriais da biblioteca
[Lucide](https://lucide.dev) (licença ISC), agregados num único ficheiro SVG
(`static/icons/muegest-icons.svg`, cerca de 28 KB) e referenciados através da
etiqueta de template `{% icone "nome" 18 %}`. Os ficheiros individuais permanecem
disponíveis em `static/icons/`. Não existe qualquer dependência de CDN: a
aplicação apresenta-se integralmente sem ligação à Internet.

**Gráficos.** Os gráficos de barras, barras agrupadas e anel são desenhados por um
motor próprio em Canvas (`static/js/graficos.js`), escrito especificamente para
este projecto. Não é utilizada qualquer biblioteca externa de visualização.

**Base de dados.** SQLite através do ORM do Django, com migrações versionadas.
O modelo abrange ano lectivo, turma, professor, estudante, disciplina, nota,
presença, pagamento, aviso, configuração, perfil de utilizador e registo de
actividade.

**Segurança.** Autenticação nativa do Django com senhas cifradas, protecção CSRF
em todos os formulários, sessões com expiração de oito horas, controlo de acesso
por perfil aplicado no servidor e registo de auditoria das operações sensíveis.

**Administração avançada.** Em *Configurações* existe um atalho para o painel de
administração do Django (`/gestao/`), que permite operações em massa, pesquisa
avançada e correcções pontuais nos dados.

**Testes.** O projecto inclui dois utilitários de verificação:

```bash
python tools/smoke_test.py      # verifica todas as rotas da aplicação
python tools/teste_escrita.py   # verifica operações de escrita e permissões
```

---

*MUEGEST 2.0 — desenvolvido para instituições de ensino angolanas.
Valores monetários em Kwanza (Kz), escala de avaliação de 0 a 20 valores.*
