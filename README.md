# 📝 Sistema de Gestão de Tarefas

Uma aplicação web simples para gerenciar tarefas pessoais, desenvolvida com Flask e Python.

## 🚀 Funcionalidades

- ✅ **Adicionar tarefas**: Crie novas tarefas facilmente
- ✅ **Marcar como concluída**: Complete suas tarefas com um clique
- ✅ **Interface intuitiva**: Design limpo e responsivo
- ✅ **Visualização clara**: Tarefas pendentes e concluídas são facilmente distinguíveis

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.x + Flask
- **Frontend**: HTML5 + CSS3 + Jinja2 Templates
- **Estilo**: CSS puro com design responsivo

## 📋 Pré-requisitos

- Python 3.6 ou superior
- pip (gerenciador de pacotes do Python)

## 🔧 Instalação

1. **Clone ou baixe o projeto**:
   ```bash
   git clone <url-do-repositorio>
   cd gestao_tarefas
   ```

2. **Crie um ambiente virtual** (recomendado):
   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual**:
   
   **Windows**:
   ```bash
   venv\Scripts\activate
   ```
   
   **Linux/Mac**:
   ```bash
   source venv/bin/activate
   ```

4. **Instale as dependências**:
   ```bash
   pip install flask
   ```

## 🚀 Como Executar

1. **Certifique-se de que o ambiente virtual está ativado**

2. **Execute a aplicação**:
   ```bash
   python app.py
   ```

3. **Acesse no navegador**:
   ```
   http://localhost:5000
   ```

## 📁 Estrutura do Projeto

```
gestao_tarefas/
├── app.py                 # Aplicação principal Flask
├── templates/
│   ├── base.html         # Template base com estilos CSS
│   └── index.html        # Página principal da aplicação
├── venv/                 # Ambiente virtual Python
└── README.md            # Este arquivo
```

## 🎯 Como Usar

1. **Adicionar uma tarefa**:
   - Digite o texto da tarefa no campo de entrada
   - Clique em "➕ Adicionar"

2. **Marcar tarefa como concluída**:
   - Clique no botão "✓ Completar" ao lado da tarefa
   - A tarefa será marcada como concluída visualmente

3. **Visualizar tarefas**:
   - Tarefas pendentes aparecem com borda azul
   - Tarefas concluídas aparecem com borda verde e texto riscado

## 🔧 Configuração

A aplicação está configurada para rodar em modo de desenvolvimento (`debug=True`). Para produção, altere esta configuração no arquivo `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=False)  # Para produção
```

## 📝 Notas Importantes

- **Armazenamento**: As tarefas são armazenadas em memória (lista Python). Ao reiniciar a aplicação, todas as tarefas serão perdidas.
- **Produção**: Para uso em produção, considere implementar um banco de dados (SQLite, PostgreSQL, etc.).
- **Segurança**: Esta é uma aplicação de demonstração. Para uso em produção, implemente autenticação e validação adequada.

## 🚀 Melhorias Futuras

- [ ] Persistência de dados com banco de dados
- [ ] Sistema de autenticação de usuários
- [ ] Categorização de tarefas
- [ ] Prazos e datas de vencimento
- [ ] Prioridades das tarefas
- [ ] Busca e filtros
- [ ] API REST para integração

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer um fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abrir um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👨‍💻 Autor

Desenvolvido como projeto de aprendizado em Flask e Python.

---

**Desenvolvido com ❤️ usando Flask e Python**
