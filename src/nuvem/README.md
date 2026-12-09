# Serviços de nuvem

## Como executar?

O script `iniciar-servidores.py` inicia todos os serviços de nuvem necessários
para o funcionamento. Se estiver executando pela primeira vez:

```bash
$ python3 iniciar-servidores.py reset
...
```

A opção "reset" inicializa/reinicializa o banco de dados, eliminando todos
os dados presentes. Para executar preservando os dados das sessões anteriores:

```bash
$ python3 iniciar-servidores.py
...
```

Com esse script em execução no terminal, use `Control-C` para encerrar todos
os serviços.
