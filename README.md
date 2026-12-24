# Sistema de Gestão de Lanchonete — Comandas, Estoque e Financeiro

## 1. Sobre o projeto

O **Sistema de Gestão de Lanchonete** é uma aplicação Full Stack desenvolvida com o objetivo de automatizar e centralizar os processos operacionais e financeiros de uma lanchonete.

A ideia surgiu a partir da experiência com uma lanchonete familiar, na qual os pedidos são registrados manualmente em comandas de papel. Esse processo está sujeito a erros humanos, perda de pedidos, dificuldades de comunicação entre garçons e atendentes e falta de controle sobre as informações financeiras.

Diante disso, o projeto busca substituir os processos manuais por um sistema digital, proporcionando maior organização, agilidade e controle sobre as operações do estabelecimento.

O sistema contará com gerenciamento de pedidos, comandas, mesas, cardápio, funcionários, estoque, despesas e faturamento, além de um dashboard para acompanhamento dos indicadores do estabelecimento.

### Objetivos principais

- Digitalizar o registro e gerenciamento de comandas.
- Facilitar a comunicação entre garçons e atendentes.
- Centralizar os pedidos e acompanhar seu andamento.
- Gerenciar comidas, bebidas, combos e disponibilidade.
- Controlar o estoque e as movimentações de produtos.
- Registrar despesas e acompanhar receitas.
- Automatizar cálculos de faturamento.
- Disponibilizar indicadores financeiros e operacionais em um dashboard.
- Gerenciar funcionários e suas respectivas permissões.

---

## 2. Tecnologias utilizadas

### Backend
- Python
- Django
- Django Ninja (API REST)
- Pydantic / Ninja Schema
- MySQL
- PyJWT (autenticação e autorização)
- Bcrypt (criptografia de senhas)

### Frontend
- HTML5
- CSS3
- JavaScript
- Axios (requisições HTTP)

### Arquitetura e organização
- Clean Architecture (adaptada)
- Repository Pattern
- DTO (Data Transfer Object)
- Dependency Injection
- Separação por responsabilidades.

---

## 3. Arquitetura do sistema

O projeto será desenvolvido utilizando os princípios da Clean Architecture, mantendo a separação entre regras de negócio, acesso aos dados, validação e comunicação com a API.

A estrutura será organizada em módulos independentes, cada um responsável por uma funcionalidade específica do sistema.

### Organização de um módulo

Cada módulo poderá possuir:

- **Entities:** representação das entidades e regras fundamentais do domínio.
- **Schemas:** validação dos dados de entrada e saída da API.
- **DTOs:** transferência de dados entre as camadas.
- **Repositories:** interfaces e contratos para operações de persistência.
- **Infrastructure:** implementações concretas dos repositórios utilizando Django ORM.
- **Use Cases:** execução das regras de negócio.
- **Dependencies:** injeção de dependências necessárias para os casos de uso.
- **Routes:** endpoints responsáveis pela comunicação com o frontend.

A organização deverá priorizar a simplicidade, evitando abstrações que não agreguem valor ao projeto.

---

# 4. Módulos e responsabilidades

## 4.1. Autenticação e usuários (Auth)

Responsável pelo cadastro, autenticação e gerenciamento das contas de acesso ao sistema.

### Funcionalidades
- Cadastro de usuários.
- Login e logout.
- Geração e validação de tokens JWT.
- Criptografia e verificação de senhas.
- Recuperação de senha (futura).
- Controle de acesso às funcionalidades.

### Entidades

**User**
- id: UUID
- name: String
- email: String
- password: String (hash)
- role: UserRole
- is_active: Boolean
- date_created: DateTime

### Tipos de usuários
- ADMIN: administrador do estabelecimento.
- ATTENDANT: atendente responsável pelo gerenciamento principal.
- WAITER: garçom responsável pelo registro de pedidos e gerenciamento das mesas.

---

## 4.2. Gerenciamento de integrantes (Staff)

Responsável pelo gerenciamento dos trabalhadores da lanchonete.

### Funcionalidades
- Cadastrar funcionários.
- Atualizar informações.
- Ativar e desativar funcionários.
- Associar funcionários a contas de usuário.
- Definir cargos e permissões.
- Consultar funcionários cadastrados.
- Visualizar histórico de atividades.

### Entidades

**Staff**
- id: UUID
- user_id: UUID
- phone: String
- position: String
- admission_date: Date
- is_active: Boolean

O funcionário estará associado a um usuário do módulo Auth.

---

## 4.3. Categorias e cardápio (Menu)

Responsável pelo gerenciamento dos produtos comercializados pela lanchonete.

### Funcionalidades
- Cadastrar categorias.
- Atualizar categorias.
- Cadastrar comidas e bebidas.
- Atualizar produtos.
- Definir preços de venda.
- Definir disponibilidade.
- Ativar e desativar produtos.
- Consultar produtos por categoria.
- Cadastrar combos promocionais.
- Gerenciar composição dos combos.

### Entidades

**Category**
- id: UUID
- name: String
- description: String
- is_active: Boolean

**Product**
- id: UUID
- category_id: UUID
- name: String
- description: String
- image: String
- price: Decimal
- type: ProductType
- is_available: Boolean
- is_active: Boolean
- date_created: DateTime

**Combo**
- id: UUID
- name: String
- description: String
- price: Decimal
- is_available: Boolean
- is_active: Boolean

**ComboItem**
- id: UUID
- combo_id: UUID
- product_id: UUID
- quantity: Integer

### Observações

Os produtos poderão ser classificados como comida ou bebida.

Os combos permitirão agrupar diferentes produtos em uma única oferta, com um preço próprio.

É importante diferenciar disponibilidade de ativação: um produto pode continuar cadastrado e ativo, mas temporariamente indisponível para venda.

---

## 4.4. Gerenciamento de mesas (Tables)

Responsável pelo controle das mesas físicas da lanchonete.

### Funcionalidades
- Cadastrar mesas.
- Atualizar informações.
- Ativar e desativar mesas.
- Consultar mesas disponíveis.
- Consultar mesas ocupadas.
- Consultar mesas reservadas.
- Visualizar a comanda associada a cada mesa.
- Consultar pedidos de cada mesa.

### Entidades

**Table**
- id: UUID
- number: Integer
- capacity: Integer
- status: TableStatus
- is_active: Boolean

### Status das mesas

- AVAILABLE: disponível.
- OCCUPIED: ocupada.
- RESERVED: reservada.
- DISABLED: desativada.

### Observação

A entidade Table representa exclusivamente a mesa física.

O gerenciamento das comandas será realizado pelo módulo Orders, por meio da entidade Tab.

Uma mesa poderá possuir várias comandas ao longo do tempo, mas somente uma comanda aberta por vez.

---

## 4.5. Pedidos e comandas (Orders)

Responsável pelo gerenciamento dos atendimentos, comandas e pedidos realizados pelos clientes.

Este será um dos principais módulos do sistema, pois centralizará as solicitações feitas pelos garçons e permitirá acompanhar o andamento da preparação.

### Diferença entre comanda e pedido

**Comanda (Tab):** representa o atendimento e a conta aberta de uma mesa.

**Pedido (Order):** representa uma solicitação específica de produtos realizada pelo cliente durante aquele atendimento.

Uma comanda poderá possuir vários pedidos, permitindo que o cliente solicite novos produtos sem precisar abrir outra comanda.

### Funcionalidades
- Abrir comandas.
- Associar comandas às mesas.
- Consultar comandas abertas.
- Registrar novos pedidos.
- Adicionar produtos e combos.
- Atualizar quantidades.
- Adicionar observações.
- Consultar pedidos por mesa.
- Consultar pedidos por status.
- Atualizar andamento dos pedidos.
- Consultar histórico de comandas.
- Encerrar comandas após o pagamento.

### Entidades

**Tab (Comanda)**

Representa a conta aberta de um atendimento.

- id: UUID
- table_id: UUID (nullable)
- opened_by: UUID
- status: TabStatus
- opened_at: DateTime
- closed_at: DateTime (nullable)

O campo table_id poderá ser nulo para permitir comandas de pedidos para viagem ou retirada no balcão.

**Order (Pedido)**

Representa uma solicitação de produtos feita pelo cliente.

- id: UUID
- tab_id: UUID
- waiter_id: UUID
- status: OrderStatus
- observation: Text
- date_created: DateTime
- date_updated: DateTime

**OrderItem (Item do pedido)**

Representa cada produto ou combo solicitado.

- id: UUID
- order_id: UUID
- product_id: UUID (nullable)
- combo_id: UUID (nullable)
- quantity: Integer
- unit_price: Decimal
- subtotal: Decimal
- observation: Text

Cada OrderItem deverá referenciar exatamente um produto ou um combo, nunca os dois simultaneamente.

### Status dos pedidos

- PENDING: aguardando preparação.
- PREPARING: em preparação.
- READY: pronto para entrega.
- DELIVERED: entregue ao cliente.
- CANCELED: cancelado.

### Status das comandas

- OPEN: comanda aberta.
- CLOSED: comanda encerrada.
- CANCELED: comanda cancelada.

### Regras de negócio

- Uma comanda poderá possuir vários pedidos.
- Um pedido deverá possuir pelo menos um item.
- Uma comanda encerrada não poderá receber novos pedidos.
- O garçom responsável deverá ser identificado.
- Os preços deverão ser preservados no momento da venda.
- Pedidos cancelados deverão possuir registro de auditoria.
- O fechamento da comanda será realizado somente pelo módulo de pagamentos.

---

## 4.6. Pagamentos e fechamento de contas (Payments)

Responsável pelo registro dos pagamentos e pelo encerramento financeiro das comandas.

### Funcionalidades
- Consultar valor total da comanda.
- Registrar pagamentos.
- Definir métodos de pagamento.
- Permitir pagamentos parciais.
- Permitir pagamentos divididos.
- Aplicar descontos autorizados.
- Calcular valor final.
- Encerrar comandas.
- Consultar histórico de pagamentos.

### Entidades

**Payment**
- id: UUID
- tab_id: UUID
- amount: Decimal
- payment_method: PaymentMethod
- status: PaymentStatus
- date_created: DateTime

**TabClosure**
- id: UUID
- tab_id: UUID
- total_value: Decimal
- discount: Decimal
- final_value: Decimal
- closed_by: UUID
- date_closed: DateTime

### Regras de negócio

- Uma comanda poderá possuir vários pagamentos.
- O sistema deverá permitir pagamentos parciais.
- A comanda somente poderá ser encerrada quando estiver quitada, salvo regras específicas autorizadas.
- O valor efetivamente recebido deverá ser utilizado nos relatórios financeiros.
- Uma comanda encerrada não poderá receber novos pedidos.

---

## 4.7. Estoque (Inventory)

Responsável pelo controle das quantidades disponíveis de produtos e ingredientes utilizados pela lanchonete.

### Funcionalidades
- Cadastrar ingredientes e insumos.
- Atualizar informações.
- Registrar entradas.
- Registrar saídas.
- Controlar quantidades disponíveis.
- Definir estoque mínimo.
- Identificar estoque baixo.
- Consultar histórico de movimentações.
- Associar ingredientes aos produtos.

### Entidades

**Ingredient**
- id: UUID
- name: String
- unit: String
- current_quantity: Decimal
- minimum_quantity: Decimal
- is_active: Boolean

**ProductIngredient**
- id: UUID
- product_id: UUID
- ingredient_id: UUID
- quantity_required: Decimal

**StockMovement**
- id: UUID
- ingredient_id: UUID
- movement_type: MovementType
- quantity: Decimal
- description: Text
- responsible_id: UUID
- date_created: DateTime

### Tipos de movimentação
- ENTRY: entrada.
- EXIT: saída.
- ADJUSTMENT: ajuste.

### Regras de negócio

A baixa de estoque poderá acontecer automaticamente quando o pedido for confirmado para preparação.

A operação deverá ser realizada uma única vez por item, evitando duplicidade na atualização dos status.

---

## 4.8. Despesas e custos (Expenses)

Responsável pelo registro e gerenciamento das despesas da lanchonete.

### Funcionalidades
- Registrar despesas.
- Atualizar despesas.
- Categorizar despesas.
- Consultar despesas por período.
- Consultar despesas por categoria.
- Visualizar histórico financeiro.

### Entidades

**ExpenseCategory**
- id: UUID
- name: String
- description: String

**Expense**
- id: UUID
- category_id: UUID
- description: String
- amount: Decimal
- payment_date: Date
- payment_method: PaymentMethod
- status: ExpenseStatus
- registered_by: UUID
- date_created: DateTime

### Exemplos de despesas
- Compra de ingredientes.
- Fornecedores.
- Energia elétrica.
- Água.
- Internet.
- Salários.
- Manutenção.
- Outros gastos operacionais.

---

## 4.9. Financeiro e faturamento (Finance)

Responsável pela consolidação das informações financeiras.

### Funcionalidades
- Consultar faturamento diário.
- Consultar faturamento mensal.
- Consultar faturamento anual.
- Calcular despesas por período.
- Calcular resultado financeiro.
- Consultar quantidade de vendas.
- Identificar métodos de pagamento mais utilizados.
- Consultar produtos mais vendidos.
- Comparar períodos.

### Indicadores principais

**Receita bruta:** soma dos valores das vendas realizadas antes dos descontos.

**Descontos:** total concedido nas vendas.

**Receita líquida de vendas:** receita bruta menos descontos.

**Despesas:** soma das despesas registradas no período.

**Resultado operacional simplificado:** receita líquida menos despesas registradas.

**Ticket médio:** receita de vendas dividida pela quantidade de vendas.

Os indicadores financeiros serão calculados utilizando os registros de pagamentos, fechamentos e despesas, evitando armazenar informações redundantes.

---

## 4.10. Dashboard e relatórios (Dashboard)

Responsável por apresentar uma visão geral da situação operacional e financeira.

### Indicadores financeiros
- Faturamento diário.
- Faturamento mensal.
- Total de despesas.
- Resultado operacional simplificado.
- Ticket médio.
- Comparativo com períodos anteriores.
- Métodos de pagamento mais utilizados.

### Indicadores operacionais
- Quantidade de pedidos.
- Pedidos pendentes.
- Pedidos em preparação.
- Pedidos prontos.
- Pedidos entregues.
- Mesas ocupadas.
- Mesas disponíveis.
- Tempo médio de preparo.
- Produtos mais vendidos.

### Visualização dos pedidos

Cada pedido poderá apresentar:
- Número do pedido.
- Número da comanda.
- Número da mesa.
- Garçom responsável.
- Horário do pedido.
- Itens solicitados.
- Status atual.
- Tempo decorrido.

### Relatórios
- Relatório diário.
- Relatório semanal.
- Relatório mensal.
- Relatório anual.
- Relatório de despesas.
- Relatório de produtos vendidos.
- Relatório de desempenho dos funcionários.

---

## 4.11. Histórico e auditoria (Audit)

Responsável por registrar operações importantes realizadas pelos funcionários.

### Funcionalidades
- Registrar cancelamentos.
- Registrar alterações nas comandas.
- Registrar descontos concedidos.
- Registrar movimentações de estoque.
- Registrar alterações financeiras.
- Identificar o responsável pelas operações.
- Consultar histórico por usuário e período.

### Entidade

**AuditLog**
- id: UUID
- user_id: UUID
- action: String
- entity_type: String
- entity_id: UUID
- description: Text
- date_created: DateTime

---

# 5. Relacionamentos entre as entidades

Esta seção apresenta como os módulos se relacionam dentro do banco de dados.

## 5.1. Diagrama geral do banco de dados

```mermaid
erDiagram
    USER ||--o| STAFF : possui
    USER ||--o{ TAB : abre
    USER ||--o{ AUDIT_LOG : realiza

    STAFF ||--o{ ORDER : registra
    STAFF ||--o{ EXPENSE : registra

    CATEGORY ||--o{ PRODUCT : possui

    COMBO ||--|{ COMBO_ITEM : possui
    PRODUCT ||--o{ COMBO_ITEM : compoe

    TABLE ||--o{ TAB : recebe

    TAB ||--o{ ORDER : contem
    ORDER ||--|{ ORDER_ITEM : possui

    PRODUCT ||--o{ ORDER_ITEM : solicitado
    COMBO ||--o{ ORDER_ITEM : solicitado

    TAB ||--o{ PAYMENT : recebe
    TAB ||--o| TAB_CLOSURE : possui

    INGREDIENT ||--o{ PRODUCT_INGREDIENT : utilizado
    PRODUCT ||--o{ PRODUCT_INGREDIENT : utiliza

    INGREDIENT ||--o{ STOCK_MOVEMENT : movimenta

    EXPENSE_CATEGORY ||--o{ EXPENSE : categoriza
```

## 5.2. Relacionamento do módulo Menu

```mermaid
erDiagram
    CATEGORY ||--o{ PRODUCT : possui

    COMBO ||--|{ COMBO_ITEM : possui
    PRODUCT ||--o{ COMBO_ITEM : compoe
```

**Explicação:**

- Uma categoria pode possuir vários produtos.
- Um combo possui um ou mais itens.
- Um produto pode participar de vários combos.
- ComboItem representa a associação entre combos e produtos.

## 5.3. Relacionamento entre Tables e Orders

```mermaid
erDiagram
    TABLE ||--o{ TAB : recebe
    USER ||--o{ TAB : abre

    TAB ||--o{ ORDER : contem
    STAFF ||--o{ ORDER : registra

    ORDER ||--|{ ORDER_ITEM : possui

    PRODUCT ||--o{ ORDER_ITEM : solicitado
    COMBO ||--o{ ORDER_ITEM : solicitado
```

**Explicação:**

- Uma mesa pode possuir várias comandas ao longo do tempo.
- Uma comanda pertence a uma mesa, exceto quando for uma comanda para viagem.
- Uma comanda pode possuir vários pedidos.
- Um pedido pode possuir vários itens.
- Cada item referencia um produto ou combo.
- Um funcionário pode registrar vários pedidos.

## 5.4. Relacionamento do módulo Inventory

```mermaid
erDiagram
    PRODUCT ||--o{ PRODUCT_INGREDIENT : utiliza
    INGREDIENT ||--o{ PRODUCT_INGREDIENT : compoe

    INGREDIENT ||--o{ STOCK_MOVEMENT : possui
```

**Explicação:**

- Um produto pode utilizar vários ingredientes.
- Um ingrediente pode fazer parte de vários produtos.
- ProductIngredient define a quantidade necessária de cada ingrediente.
- StockMovement registra todas as movimentações do estoque.

## 5.5. Relacionamento financeiro

```mermaid
erDiagram
    TAB ||--o{ PAYMENT : recebe
    TAB ||--o| TAB_CLOSURE : encerra

    EXPENSE_CATEGORY ||--o{ EXPENSE : categoriza
    USER ||--o{ EXPENSE : registra
```

**Explicação:**

- Uma comanda pode receber vários pagamentos.
- Uma comanda possui no máximo um registro de fechamento.
- Uma categoria pode possuir várias despesas.
- Um usuário pode registrar várias despesas.

O módulo Finance utiliza esses registros para gerar os indicadores financeiros.

---

# 6. Fluxos principais do sistema

## 6.1. Fluxo de atendimento

1. O garçom realiza login.
2. Consulta as mesas disponíveis.
3. Seleciona uma mesa.
4. O sistema cria uma comanda (Tab).
5. O garçom consulta o cardápio.
6. Seleciona os produtos.
7. Adiciona os itens ao pedido.
8. Confirma o pedido (Order).
9. O pedido fica disponível para preparação.

## 6.2. Fluxo de preparação

1. O atendente visualiza os pedidos pendentes.
2. Seleciona um pedido.
3. Atualiza o status para PREPARING.
4. Após a preparação, atualiza para READY.
5. O garçom identifica que o pedido está pronto.
6. Realiza a entrega.
7. Atualiza para DELIVERED.

## 6.3. Fluxo de fechamento

1. O cliente solicita o fechamento da conta.
2. O atendente consulta a comanda.
3. O sistema calcula o valor total.
4. O atendente registra o pagamento.
5. O sistema verifica se o valor foi quitado.
6. A comanda é encerrada.
7. A mesa retorna para AVAILABLE.
8. As informações ficam disponíveis para os relatórios financeiros.

---

# 7. Organização de pastas do backend

```text
backend/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── api.py
│
├── modules/
│   ├── auth/
│   ├── staff/
│   ├── menu/
│   ├── tables/
│   ├── orders/
│   ├── payments/
│   ├── inventory/
│   ├── expenses/
│   ├── finance/
│   ├── dashboard/
│   └── audit/
│
├── shared/
│   ├── enums/
│   ├── exceptions/
│   ├── security/
│   └── utils/
│
├── manage.py
└── requirements.txt
```

Cada módulo poderá possuir:

```text
module/
│
├── entities/
├── schemas/
├── dtos/
├── repositories/
├── infrastructure/
├── use_cases/
├── dependencies/
├── routes/
└── models.py
```

A estrutura interna poderá ser simplificada quando o módulo não necessitar de todas essas camadas.

---

# 8. Organização dos endpoints da API

| Método | Endpoint | Responsabilidade |
|---|---|---|
| POST | /auth/register | Cadastrar usuário |
| POST | /auth/login | Autenticar usuário |
| GET | /staff/ | Listar funcionários |
| POST | /staff/ | Cadastrar funcionário |
| PATCH | /staff/{id} | Atualizar funcionário |
| GET | /categories/ | Listar categorias |
| POST | /categories/ | Cadastrar categoria |
| GET | /products/ | Listar produtos |
| POST | /products/ | Cadastrar produto |
| PATCH | /products/{id} | Atualizar produto |
| GET | /combos/ | Listar combos |
| POST | /combos/ | Cadastrar combo |
| GET | /tables/ | Listar mesas |
| POST | /tables/ | Cadastrar mesa |
| GET | /tabs/ | Listar comandas |
| POST | /tabs/ | Abrir comanda |
| GET | /tabs/{id} | Consultar comanda |
| POST | /tabs/{id}/orders | Registrar pedido na comanda |
| GET | /orders/ | Listar pedidos |
| GET | /orders/{id} | Consultar pedido |
| PATCH | /orders/{id}/status | Atualizar status |
| POST | /payments/ | Registrar pagamento |
| POST | /tabs/{id}/close | Encerrar comanda |
| GET | /inventory/ | Consultar estoque |
| POST | /inventory/movements | Registrar movimentação |
| GET | /expenses/ | Listar despesas |
| POST | /expenses/ | Registrar despesa |
| GET | /finance/summary | Resumo financeiro |
| GET | /dashboard/ | Indicadores gerais |
| GET | /dashboard/orders | Pedidos em andamento |
| GET | /audit/ | Consultar histórico |

---

# 9. Regras de negócio importantes

1. Somente usuários autorizados poderão acessar funcionalidades administrativas.
2. Garçons poderão registrar pedidos, mas não terão acesso ao gerenciamento financeiro.
3. Uma comanda poderá possuir vários pedidos.
4. Um pedido deverá possuir pelo menos um item.
5. Uma mesa não poderá possuir mais de uma comanda aberta simultaneamente.
6. Uma comanda encerrada não poderá receber novos pedidos.
7. Os preços dos produtos deverão ser preservados no momento da venda.
8. O pagamento deverá estar associado a uma comanda.
9. A mesa somente poderá ser liberada após o fechamento da conta.
10. Cancelamentos deverão ser registrados no histórico.
11. A baixa de estoque não poderá ocorrer duplicadamente.
12. Descontos deverão respeitar as permissões dos usuários.
13. Operações financeiras e de estoque deverão utilizar transações no banco de dados quando necessário.

---

# 10. Ordem de desenvolvimento (Backend First)

## Fase 1 — Estrutura e autenticação
- [ ] Configurar Django.
- [ ] Configurar Django Ninja.
- [ ] Configurar MySQL.
- [ ] Organizar arquitetura.
- [ ] Criar módulo Auth.
- [ ] Implementar cadastro e login.
- [ ] Implementar JWT.
- [ ] Implementar permissões.

## Fase 2 — Funcionários
- [ ] Criar Staff.
- [ ] Implementar cadastro.
- [ ] Implementar atualização.
- [ ] Implementar listagem.
- [ ] Implementar ativação e desativação.
- [ ] Integrar Staff com Auth.

## Fase 3 — Cardápio
- [ ] Criar Category.
- [ ] Implementar CRUD de categorias.
- [ ] Criar Product.
- [ ] Implementar CRUD de produtos.
- [ ] Implementar disponibilidade.
- [ ] Criar Combo.
- [ ] Criar ComboItem.
- [ ] Implementar composição dos combos.

## Fase 4 — Mesas
- [ ] Criar Table.
- [ ] Implementar cadastro de mesas.
- [ ] Implementar atualização.
- [ ] Implementar listagem.
- [ ] Implementar controle de disponibilidade.

## Fase 5 — Comandas e pedidos
- [ ] Criar Tab.
- [ ] Implementar abertura de comandas.
- [ ] Implementar consulta de comandas abertas.
- [ ] Criar Order.
- [ ] Criar OrderItem.
- [ ] Implementar criação de pedidos.
- [ ] Implementar adição e remoção de itens.
- [ ] Implementar cálculo de valores.
- [ ] Implementar atualização de status.
- [ ] Integrar pedidos com mesas e funcionários.

## Fase 6 — Pagamentos
- [ ] Criar Payment.
- [ ] Implementar registro de pagamentos.
- [ ] Implementar pagamentos parciais.
- [ ] Implementar descontos.
- [ ] Criar TabClosure.
- [ ] Implementar fechamento de comandas.
- [ ] Integrar fechamento com liberação de mesas.

## Fase 7 — Estoque
- [ ] Criar Ingredient.
- [ ] Implementar cadastro de ingredientes.
- [ ] Implementar movimentações.
- [ ] Criar ProductIngredient.
- [ ] Implementar baixa automática.
- [ ] Implementar alertas de estoque mínimo.

## Fase 8 — Despesas e financeiro
- [ ] Criar categorias de despesas.
- [ ] Implementar registro de despesas.
- [ ] Implementar consultas por período.
- [ ] Implementar cálculo de faturamento.
- [ ] Implementar cálculo de despesas.
- [ ] Implementar indicadores financeiros.
- [ ] Implementar relatórios.

## Fase 9 — Dashboard
- [ ] Criar endpoints de indicadores.
- [ ] Implementar faturamento diário.
- [ ] Implementar faturamento mensal.
- [ ] Implementar quantidade de pedidos.
- [ ] Implementar tempo médio de preparo.
- [ ] Implementar produtos mais vendidos.
- [ ] Implementar despesas e resultados.
- [ ] Implementar pedidos em andamento.

## Fase 10 — Histórico e auditoria
- [ ] Criar Audit.
- [ ] Registrar operações importantes.
- [ ] Registrar cancelamentos.
- [ ] Registrar alterações financeiras.
- [ ] Implementar consultas de histórico.

---

# 11. Desenvolvimento do frontend

Após a conclusão das principais funcionalidades do backend, será iniciada a construção do frontend.

O frontend será dividido em duas interfaces principais.

### Interface do garçom

Focada na agilidade do atendimento.

- Login.
- Visualização das mesas.
- Seleção de mesa.
- Abertura de comanda.
- Visualização do cardápio.
- Registro de pedidos.
- Adição de observações.
- Acompanhamento dos pedidos.
- Notificação de pedidos prontos.

### Interface administrativa / atendente

Focada no gerenciamento e acompanhamento da lanchonete.

- Dashboard.
- Gerenciamento de funcionários.
- Gerenciamento de mesas.
- Gerenciamento do cardápio.
- Gerenciamento de combos.
- Gerenciamento de pedidos.
- Controle de estoque.
- Gerenciamento de despesas.
- Pagamentos e fechamento de comandas.
- Relatórios financeiros.

---

# 12. Melhorias e funcionalidades futuras

- Atualização de pedidos em tempo real utilizando WebSockets.
- Impressão automática de comandas na cozinha.
- Geração de relatórios em PDF e Excel.
- Exportação de informações financeiras.
- Controle de fornecedores.
- Histórico de compras.
- Controle de contas a pagar.
- Cadastro de clientes.
- Programa de fidelidade.
- Cupons de desconto.
- Metas de faturamento.
- Comparação de desempenho entre funcionários.
- Controle de desperdícios.
- Interface otimizada para tablets e celulares.

---

# 13. Considerações finais

O Sistema de Gestão de Lanchonete será desenvolvido como um projeto Full Stack, priorizando a organização do código, a separação de responsabilidades e a aplicação de boas práticas de desenvolvimento.

Além de seu propósito educacional e de portfólio, o projeto possui uma aplicação prática, podendo ser utilizado em uma lanchonete real.

O desenvolvimento começará pelo backend, construindo gradualmente os módulos e suas respectivas regras de negócio. Posteriormente, será realizada a integração com o frontend.

**Objetivo final:** desenvolver um sistema completo, funcional e escalável, capaz de centralizar a operação de uma lanchonete, desde o registro do pedido até o controle financeiro do estabelecimento.