# Sistema de Gestão de Lanchonete — Comandas, Estoque e Financeiro

## 1. Sobre o projeto

O **Sistema de Gestão de Lanchonete** é uma aplicação Full Stack desenvolvida com o objetivo de automatizar e centralizar os processos operacionais e financeiros de uma lanchonete.

A ideia surgiu a partir da experiência com uma lanchonete familiar, na qual os pedidos são registrados manualmente em comandas de papel. Esse processo está sujeito a erros humanos, perda de pedidos, dificuldades de comunicação entre garçons e atendentes e falta de controle sobre as informações financeiras.

Diante disso, o projeto busca substituir os processos manuais por um sistema digital, proporcionando maior organização, agilidade e controle sobre as operações do estabelecimento.

O sistema contará com gerenciamento de pedidos, mesas, cardápio, funcionários, estoque, despesas e faturamento, além de um dashboard para acompanhamento dos indicadores do estabelecimento.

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

## 4.1. Módulo de autenticação e usuários (Auth)

Responsável pelo cadastro, autenticação e gerenciamento das contas de acesso ao sistema.

### Funcionalidades
- Cadastro de usuários.
- Login e logout.
- Geração e validação de tokens JWT.
- Criptografia e verificação de senhas.
- Recuperação de senha (implementação futura).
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

- ADMIN: administrador responsável pelo estabelecimento.
- ATTENDANT: atendente responsável pelo gerenciamento principal.
- WAITER: garçom responsável pelo registro de pedidos e gerenciamento das mesas.

O administrador poderá gerenciar as permissões e os funcionários cadastrados.

---

## 4.2. Módulo de gerenciamento de integrantes (Staff)

Responsável pelo gerenciamento dos trabalhadores da lanchonete.

Esse módulo permitirá que o administrador cadastre os integrantes da equipe e determine quais funcionalidades cada trabalhador poderá acessar.

### Funcionalidades
- Cadastrar funcionários.
- Atualizar informações dos funcionários.
- Ativar e desativar funcionários.
- Associar funcionários a contas de usuário.
- Definir cargos e permissões.
- Consultar funcionários cadastrados.
- Visualizar histórico de atividades dos funcionários.

### Entidades

**Staff**
- id: UUID
- user_id: UUID
- phone: String
- position: String
- admission_date: Date
- is_active: Boolean

O funcionário estará associado a um usuário do módulo Auth.

A separação permite manter os dados de autenticação independentes das informações profissionais.

---

## 4.3. Módulo de categorias e cardápio (Menu)

Responsável pelo gerenciamento dos produtos comercializados pela lanchonete.

Esse será um dos módulos centrais do sistema, pois os produtos cadastrados serão utilizados na criação dos pedidos e no controle do estoque.

### Funcionalidades
- Cadastrar categorias de produtos.
- Atualizar categorias.
- Cadastrar comidas e bebidas.
- Atualizar informações dos produtos.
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

## 4.4. Módulo de gerenciamento de mesas (Tables)

Responsável pelo controle das mesas e sua ocupação dentro da lanchonete.

### Funcionalidades
- Cadastrar mesas.
- Atualizar informações das mesas.
- Ativar e desativar mesas.
- Consultar mesas disponíveis.
- Consultar mesas ocupadas.
- Associar comandas às mesas.
- Visualizar pedidos de cada mesa.
- Encerrar a utilização de uma mesa após o fechamento da conta.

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

Cada mesa poderá possuir uma comanda aberta, permitindo que vários pedidos sejam adicionados durante o atendimento.

O sistema deverá impedir que uma mesa seja liberada enquanto sua conta não tiver sido devidamente encerrada.

---

## 4.5. Módulo de pedidos e comandas (Orders)

Responsável pelo registro, gerenciamento e acompanhamento dos pedidos realizados pelos clientes.

Esse será o principal módulo utilizado pelos garçons.

### Funcionalidades
- Criar uma comanda.
- Associar uma comanda a uma mesa.
- Registrar pedidos.
- Adicionar produtos e combos.
- Atualizar quantidades.
- Remover itens antes de serem preparados.
- Adicionar observações aos pedidos.
- Consultar pedidos por mesa.
- Consultar pedidos por status.
- Acompanhar o andamento dos pedidos.
- Consultar histórico de comandas.
- Encerrar comandas após o pagamento.

### Entidades

**Order**
- id: UUID
- table_id: UUID
- waiter_id: UUID
- status: OrderStatus
- total_value: Decimal
- observation: Text
- date_created: DateTime
- date_updated: DateTime

**OrderItem**
- id: UUID
- order_id: UUID
- product_id: UUID (nullable)
- combo_id: UUID (nullable)
- quantity: Integer
- unit_price: Decimal
- subtotal: Decimal
- observation: Text

### Status dos pedidos

- PENDING: aguardando preparação.
- PREPARING: em preparação.
- READY: pronto para entrega.
- DELIVERED: entregue ao cliente.
- CANCELED: cancelado.

### Fluxo de funcionamento

1. O garçom seleciona uma mesa.
2. O sistema cria ou recupera a comanda aberta daquela mesa.
3. O garçom adiciona os produtos e suas respectivas quantidades.
4. O pedido é enviado para o sistema.
5. O atendente visualiza o novo pedido.
6. O pedido passa para preparação.
7. Após ficar pronto, seu status é atualizado para READY.
8. O garçom identifica que o pedido está pronto e realiza a entrega.
9. O pedido passa para DELIVERED.

**Importante:** os preços dos produtos deverão ser registrados também nos itens do pedido. Dessa forma, alterações futuras no cardápio não modificarão o histórico de vendas anteriores.

---

## 4.6. Módulo de pagamentos e fechamento de contas (Payments)

Responsável pelo registro dos pagamentos e pelo encerramento financeiro das comandas.

Esse módulo permitirá acompanhar quanto cada mesa consumiu e quanto efetivamente foi recebido pela lanchonete.

### Funcionalidades
- Consultar o valor total da comanda.
- Registrar pagamentos.
- Definir métodos de pagamento.
- Permitir pagamento em dinheiro, PIX, cartão de crédito e débito.
- Permitir pagamentos divididos.
- Aplicar descontos autorizados.
- Calcular o valor final.
- Encerrar a comanda.
- Liberar a mesa após o fechamento.
- Consultar histórico de pagamentos.

### Entidades

**Payment**
- id: UUID
- order_id: UUID
- amount: Decimal
- payment_method: PaymentMethod
- status: PaymentStatus
- date_created: DateTime

**OrderClosure**
- id: UUID
- order_id: UUID
- total_value: Decimal
- discount: Decimal
- final_value: Decimal
- closed_by: UUID
- date_closed: DateTime

### Regras de negócio

- Uma comanda poderá possuir vários pagamentos.
- O sistema deverá permitir pagamentos parciais.
- O fechamento deverá ocorrer somente quando o valor devido estiver quitado, salvo regras específicas autorizadas pelo administrador.
- O valor efetivamente recebido deverá ser utilizado nos relatórios financeiros.
- Uma comanda encerrada não poderá receber novos itens.

---

## 4.7. Módulo de estoque (Inventory)

Responsável pelo controle das quantidades disponíveis de produtos e ingredientes utilizados pela lanchonete.

Esse módulo será importante para evitar a venda de produtos indisponíveis e facilitar o acompanhamento das compras e do consumo de materiais.

### Funcionalidades
- Cadastrar ingredientes e insumos.
- Atualizar informações dos ingredientes.
- Registrar entradas de estoque.
- Registrar saídas de estoque.
- Controlar quantidades disponíveis.
- Definir estoque mínimo.
- Identificar produtos com estoque baixo.
- Consultar histórico de movimentações.
- Associar ingredientes aos produtos comercializados.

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

- ENTRY: entrada de estoque.
- EXIT: saída de estoque.
- ADJUSTMENT: ajuste de estoque.

### Regras de negócio

Quando um pedido for confirmado para preparação, o sistema poderá realizar a baixa automática dos ingredientes correspondentes.

Exemplo:

Um hambúrguer utiliza:
- 1 pão.
- 1 carne.
- 1 fatia de queijo.

Ao registrar a venda de duas unidades, o sistema deverá descontar os respectivos ingredientes do estoque.

A baixa deverá ocorrer uma única vez por item, evitando duplicidade quando o status do pedido for atualizado.

A composição dos produtos deverá ser configurável, pois nem todos os itens comercializados precisam controlar ingredientes individualmente.

---

## 4.8. Módulo de despesas e custos (Expenses)

Responsável pelo registro e gerenciamento das despesas da lanchonete.

Permitirá acompanhar os gastos do estabelecimento e comparar as despesas com as receitas obtidas.

### Funcionalidades
- Registrar despesas.
- Atualizar despesas.
- Excluir ou cancelar registros conforme permissões.
- Categorizar despesas.
- Definir valores e datas.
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
- Pagamento de fornecedores.
- Energia elétrica.
- Água.
- Internet.
- Salários.
- Manutenção.
- Outros gastos operacionais.

O sistema deverá permitir identificar quanto foi gasto diariamente, semanalmente e mensalmente.

---

## 4.9. Módulo financeiro e faturamento (Finance)

Responsável pela consolidação das informações financeiras do estabelecimento.

Esse módulo utilizará informações provenientes dos pedidos, pagamentos e despesas para calcular os indicadores financeiros.

### Funcionalidades
- Consultar faturamento diário.
- Consultar faturamento mensal.
- Consultar faturamento anual.
- Calcular despesas por período.
- Calcular resultado financeiro.
- Consultar quantidade de vendas.
- Identificar métodos de pagamento mais utilizados.
- Consultar produtos mais vendidos.
- Comparar resultados entre períodos.
- Gerar relatórios financeiros.

### Indicadores principais

**Receita bruta:** soma dos valores das vendas realizadas no período, antes dos descontos.

**Descontos:** total concedido nas vendas.

**Receita líquida de vendas:** receita bruta menos descontos.

**Despesas:** soma das despesas registradas no período.

**Resultado operacional simplificado:** receita líquida menos despesas registradas.

**Ticket médio:** valor médio das vendas realizadas.

Fórmula:

Ticket médio = Receita de vendas / Quantidade de vendas.

### Observação importante

Faturamento e lucro não são a mesma coisa. O sistema deverá apresentar os valores separadamente e evitar classificar o resultado simplificado como lucro líquido contábil.

As informações financeiras deverão ser calculadas a partir dos registros reais, sem armazenar totais redundantes que possam ficar inconsistentes.

---

## 4.10. Módulo de dashboard e relatórios (Dashboard)

Responsável por apresentar uma visão geral da situação operacional e financeira da lanchonete.

Será a principal tela de acompanhamento do atendente e do administrador.

### Indicadores financeiros

- Faturamento do dia.
- Faturamento do mês.
- Total de despesas.
- Resultado operacional simplificado.
- Ticket médio.
- Comparativo com o período anterior.
- Métodos de pagamento mais utilizados.

### Indicadores operacionais

- Quantidade de pedidos realizados.
- Pedidos pendentes.
- Pedidos em preparação.
- Pedidos prontos.
- Pedidos entregues.
- Mesas ocupadas.
- Mesas disponíveis.
- Tempo médio de preparo.
- Produtos mais vendidos.

### Visualização dos pedidos

Abaixo dos indicadores, o dashboard apresentará uma listagem dos pedidos em andamento.

Cada pedido poderá apresentar:

- Número da comanda.
- Número da mesa.
- Nome do garçom responsável.
- Horário do pedido.
- Itens solicitados.
- Status atual.
- Tempo decorrido desde o registro.

### Relatórios

O sistema também permitirá consultar relatórios por período:

- Relatório diário.
- Relatório semanal.
- Relatório mensal.
- Relatório anual.
- Relatório de despesas.
- Relatório de produtos vendidos.
- Relatório de desempenho dos funcionários.

---

## 4.11. Módulo de histórico e auditoria (Audit)

Responsável por registrar operações importantes realizadas pelos funcionários.

Esse módulo ajudará a identificar alterações e acompanhar a utilização do sistema.

### Funcionalidades
- Registrar cancelamentos de pedidos.
- Registrar alterações importantes nas comandas.
- Registrar descontos concedidos.
- Registrar movimentações de estoque.
- Registrar alterações financeiras.
- Identificar o funcionário responsável pela operação.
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

# 5. Fluxo geral do sistema

## Fluxo de atendimento

1. O garçom realiza login.
2. Consulta as mesas disponíveis.
3. Seleciona uma mesa.
4. Abre uma comanda.
5. Seleciona os produtos no cardápio.
6. Define as quantidades e observações.
7. Confirma o pedido.
8. O pedido fica disponível para o atendente.

## Fluxo de preparação

1. O atendente visualiza os pedidos pendentes.
2. Seleciona um pedido para preparação.
3. O sistema atualiza o status para PREPARING.
4. Após a preparação, o atendente atualiza para READY.
5. O garçom visualiza que o pedido está pronto.
6. Realiza a entrega e atualiza para DELIVERED.

## Fluxo de fechamento

1. O cliente solicita o fechamento da conta.
2. O atendente consulta a comanda.
3. O sistema calcula o valor total.
4. O atendente registra o pagamento.
5. O sistema confirma a quitação.
6. A comanda é encerrada.
7. A mesa retorna ao status AVAILABLE.
8. As informações financeiras ficam disponíveis para o dashboard.

---

# 6. Relacionamento entre as entidades

Principais relacionamentos do banco de dados:

- User possui um Staff.
- Staff pode registrar vários pedidos como garçom.
- Category possui vários Products.
- Combo possui vários ComboItems.
- Product pode estar presente em vários ComboItems.
- Table pode possuir várias comandas ao longo do tempo.
- Order pertence a uma Table.
- Order pertence a um Waiter (Staff).
- Order possui vários OrderItems.
- OrderItem referencia um Product ou Combo.
- Order possui vários Payments.
- Order possui um fechamento financeiro.
- Product possui vários ProductIngredients.
- Ingredient possui várias movimentações de estoque.
- ProductIngredient relaciona Product e Ingredient.
- Expense pertence a uma ExpenseCategory.
- AuditLog pertence a um User.

---

# 7. Organização de pastas do backend

Sugestão de estrutura inicial:

```text
backend/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── api.py
│
├── modules/
│   │
│   ├── auth/
│   │   ├── entities/
│   │   ├── schemas/
│   │   ├── dtos/
│   │   ├── repositories/
│   │   ├── infrastructure/
│   │   ├── use_cases/
│   │   ├── dependencies/
│   │   ├── routes/
│   │   └── models.py
│   │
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

Cada módulo deverá possuir sua própria estrutura interna conforme sua complexidade.

Módulos mais simples não precisam necessariamente implementar todas as camadas.

---

# 8. Organização dos endpoints da API

Os endpoints serão organizados por módulos e responsabilidades.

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
| GET | /orders/ | Listar pedidos |
| POST | /orders/ | Criar pedido |
| GET | /orders/{id} | Consultar pedido |
| PATCH | /orders/{id}/status | Atualizar status |
| POST | /payments/ | Registrar pagamento |
| POST | /orders/{id}/close | Encerrar comanda |
| GET | /inventory/ | Consultar estoque |
| POST | /inventory/movements | Registrar movimentação |
| GET | /expenses/ | Listar despesas |
| POST | /expenses/ | Registrar despesa |
| GET | /finance/summary | Resumo financeiro |
| GET | /dashboard/ | Indicadores gerais |
| GET | /dashboard/orders | Pedidos em andamento |
| GET | /audit/ | Consultar histórico |

Os endpoints são uma proposta inicial e poderão ser ajustados durante a implementação dos casos de uso.

---

# 9. Regras de negócio importantes

Para manter a integridade das informações, algumas regras deverão ser respeitadas:

1. Somente usuários autorizados poderão acessar funcionalidades administrativas.
2. Garçons poderão registrar pedidos, mas não terão acesso ao gerenciamento financeiro.
3. Um pedido deverá possuir pelo menos um item.
4. Uma comanda encerrada não poderá receber novos itens.
5. Uma mesa não poderá possuir mais de uma comanda aberta simultaneamente.
6. O valor dos produtos deverá ser preservado no momento da venda.
7. O pagamento deverá estar associado a uma comanda.
8. A mesa somente poderá ser liberada após o fechamento da conta.
9. Cancelamentos deverão ser registrados no histórico.
10. A baixa de estoque não poderá ocorrer duplicadamente.
11. Descontos deverão respeitar as permissões dos usuários.
12. Operações financeiras e de estoque deverão utilizar transações no banco de dados quando necessário.

---

# 10. Ordem de desenvolvimento (Backend First)

O desenvolvimento será realizado por etapas, priorizando inicialmente a construção do backend e suas regras de negócio.

## Fase 1 — Estrutura e autenticação

- [ ] Configurar projeto Django.
- [ ] Configurar Django Ninja.
- [ ] Configurar conexão com MySQL.
- [ ] Organizar a arquitetura e estrutura de pastas.
- [ ] Criar módulo Auth.
- [ ] Implementar cadastro e login.
- [ ] Implementar JWT.
- [ ] Implementar controle de permissões.

## Fase 2 — Gerenciamento de funcionários

- [ ] Criar entidade Staff.
- [ ] Implementar cadastro de funcionários.
- [ ] Implementar atualização de funcionários.
- [ ] Implementar listagem.
- [ ] Implementar ativação e desativação.
- [ ] Integrar Staff com Auth.

## Fase 3 — Cardápio

- [ ] Criar módulo de categorias.
- [ ] Implementar CRUD de categorias.
- [ ] Criar módulo de produtos.
- [ ] Implementar CRUD de produtos.
- [ ] Implementar disponibilidade.
- [ ] Criar módulo de combos.
- [ ] Implementar composição dos combos.

## Fase 4 — Mesas

- [ ] Criar entidade Table.
- [ ] Implementar cadastro de mesas.
- [ ] Implementar atualização.
- [ ] Implementar listagem.
- [ ] Implementar controle de disponibilidade.

## Fase 5 — Pedidos e comandas

- [ ] Criar entidade Order.
- [ ] Criar entidade OrderItem.
- [ ] Implementar criação de comandas.
- [ ] Implementar adição e remoção de itens.
- [ ] Implementar cálculo de valores.
- [ ] Implementar atualização de status.
- [ ] Integrar pedidos com mesas.
- [ ] Integrar pedidos com funcionários.
- [ ] Implementar consultas por mesa e status.

## Fase 6 — Pagamentos

- [ ] Criar entidade Payment.
- [ ] Implementar registro de pagamentos.
- [ ] Implementar pagamentos parciais.
- [ ] Implementar cálculo de descontos.
- [ ] Implementar fechamento de comandas.
- [ ] Integrar fechamento com liberação de mesas.

## Fase 7 — Estoque

- [ ] Criar entidade Ingredient.
- [ ] Implementar cadastro de ingredientes.
- [ ] Implementar movimentações de estoque.
- [ ] Implementar associação entre produtos e ingredientes.
- [ ] Implementar baixa automática de estoque.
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

- [ ] Criar módulo Audit.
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

Funcionalidades:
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

Funcionalidades:
- Dashboard.
- Gerenciamento de funcionários.
- Gerenciamento de mesas.
- Gerenciamento do cardápio.
- Gerenciamento de combos.
- Controle de pedidos.
- Controle de estoque.
- Gerenciamento de despesas.
- Pagamentos e fechamento de comandas.
- Relatórios financeiros.

---

# 12. Melhorias e funcionalidades futuras

Após a implementação da primeira versão, poderão ser adicionadas funcionalidades complementares:

- Atualização de pedidos em tempo real utilizando WebSockets.
- Impressão automática de comandas na cozinha.
- Geração de relatórios em PDF e Excel.
- Exportação de informações financeiras.
- Controle de fornecedores.
- Histórico de compras.
- Controle de contas a pagar.
- Cadastro de clientes.
- Programa de fidelidade.
- Aplicação de cupons de desconto.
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